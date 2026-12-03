from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient

from app.afluencia.tabla import (
    ARCHIVO,
    ArtefactoInvalido,
    DatoMes,
    TablaAfluencia,
    leer_tabla,
    tabla_afluencia,
)
from app.core.config import settings
from app.main import app

URL = f"{settings.api_prefix}/afluencia/comparacion"
ENCABEZADO = "recinto_id,mes,nombre,visitas_promedio,anio_inicio,anio_fin,nivel\n"


def escribir(carpeta: Path, *filas: str) -> None:
    (carpeta / ARCHIVO).write_text(ENCABEZADO + "".join(f"{f}\n" for f in filas), encoding="utf-8")


# Lectura del CSV

def test_lee_el_csv(tmp_path: Path) -> None:
    escribir(tmp_path, "R0002,4,Tzintzuntzan,6283,2022,2026,alta")

    tabla = leer_tabla(tmp_path)

    assert tabla.dato("R0002", 4) == DatoMes("Tzintzuntzan", 6283, "alta", 2022, 2026)
    assert tabla.nivel("R0002", 4) == "alta"
    assert tabla.nivel("R0002", 5) == "sin_datos"
    assert tabla.nivel("R0001", 4) == "sin_datos"


def test_falta_el_csv(tmp_path: Path) -> None:
    with pytest.raises(ArtefactoInvalido, match="copiar_al_backend.py afluencia"):
        leer_tabla(tmp_path)


@pytest.mark.parametrize(
    "fila",
    [
        "R0002,13,X,10,2022,2026,alta",
        "R0002,4,X,10,2022,2026,llena",
        "R0002,4,X,diez,2022,2026,alta",
    ],
    ids=["mes-13", "nivel-desconocido", "visitas-no-numericas"],
)
def test_rechaza_filas_invalidas(tmp_path: Path, fila: str) -> None:
    escribir(tmp_path, fila)

    with pytest.raises(ArtefactoInvalido, match="fila 2"):
        leer_tabla(tmp_path)


def test_sin_csv_la_tabla_queda_vacia(tmp_path: Path, monkeypatch: Any) -> None:
    monkeypatch.setattr("app.afluencia.tabla.CARPETA", tmp_path)
    tabla_afluencia.cache_clear()

    assert tabla_afluencia().datos == {}
    tabla_afluencia.cache_clear()


def test_la_afluencia_publicada_es_valida() -> None:
    try:
        tabla = leer_tabla()
    except ArtefactoInvalido as error:
        pytest.skip(f"No hay afluencia publicada en backend/artifacts: {error}")

    assert all(tabla.dato(clave, mes) for clave in ("R0002", "R0015") for mes in range(1, 13))


# Comparación de la portada

@pytest.fixture
def usar_tabla() -> Iterator[Any]:
    def usar(tabla: TablaAfluencia) -> None:
        app.dependency_overrides[tabla_afluencia] = lambda: tabla

    yield usar
    app.dependency_overrides.pop(tabla_afluencia, None)


def test_compara_las_visitas_del_mes(client: TestClient, usar_tabla: Any) -> None:
    usar_tabla(
        TablaAfluencia(
            {
                ("R0002", 4): DatoMes("Zona de Tzintzuntzan", 6283, "alta", 2022, 2026),
                ("R0015", 4): DatoMes("Zona de Ihuatzio", 833, "media", 2021, 2025),
            }
        )
    )

    respuesta = client.get(URL, params={"mes": 4})

    assert respuesta.status_code == 200
    assert respuesta.json() == {
        "mes": "abril",
        "descripcion": "Dos zonas arqueológicas purépechas a orillas del lago de Pátzcuaro.",
        "recintos": [
            {"nombre": "Tzintzuntzan", "visitas": 6283, "nivel": "alta"},
            {"nombre": "Ihuatzio", "visitas": 833, "nivel": "media"},
        ],
        "fuente": "Fuente: INAH, promedio de visitas registradas de 2021 a 2026.",
    }


def test_sin_datos_responde_503(client: TestClient, usar_tabla: Any) -> None:
    usar_tabla(TablaAfluencia())

    respuesta = client.get(URL, params={"mes": 4})

    assert respuesta.status_code == 503
    assert respuesta.json() == {"detail": "La afluencia no está disponible"}


@pytest.mark.parametrize(
    "params", [{"mes": 0}, {"mes": 13}, {}], ids=["mes-0", "mes-13", "sin-mes"]
)
def test_rechaza_meses_invalidos(
    client: TestClient, usar_tabla: Any, params: dict[str, Any]
) -> None:
    usar_tabla(TablaAfluencia())

    assert client.get(URL, params=params).status_code == 422
