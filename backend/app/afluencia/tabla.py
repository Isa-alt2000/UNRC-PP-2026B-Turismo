"""Afluencia por recinto y mes, a partir del CSV que publica data_science en backend/artifacts.

El CSV sale de `data_science/pipeline/inah/afluencia_promedio.py` y se copia con
`python3 copiar_al_backend.py afluencia`. Solo trae los recintos que registra el INAH; los demás
quedan como sin_datos.
"""

import csv
import logging
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path
from typing import Annotated, Literal, get_args

from fastapi import Depends

from app.ml.artefactos import CARPETA, ArtefactoInvalido

log = logging.getLogger(__name__)

ARCHIVO = "afluencia_promedio.csv"

Afluencia = Literal["baja", "media", "alta", "sin_datos"]
NIVELES: tuple[Afluencia, ...] = get_args(Afluencia)

# Orden para mostrar primero lo menos concurrido. Sin datos va antes que alta: no se sabe si está
# lleno, mientras que alta sí se sabe.
ORDEN: dict[Afluencia, int] = {"baja": 0, "media": 1, "sin_datos": 2, "alta": 3}


@dataclass(frozen=True)
class DatoMes:
    nombre: str
    visitas: int
    nivel: Afluencia
    anio_inicio: int
    anio_fin: int


@dataclass(frozen=True)
class TablaAfluencia:
    datos: dict[tuple[str, int], DatoMes] = field(default_factory=dict)

    def dato(self, clave: str, mes: int) -> DatoMes | None:
        return self.datos.get((clave, mes))

    def nivel(self, clave: str, mes: int) -> Afluencia:
        dato = self.dato(clave, mes)
        return dato.nivel if dato else "sin_datos"


def leer_tabla(carpeta: Path | None = None) -> TablaAfluencia:
    """Lee y valida el CSV; falla con un mensaje claro si no se puede usar."""
    ruta = (carpeta or CARPETA) / ARCHIVO
    if not ruta.is_file():
        raise ArtefactoInvalido(
            f"Falta {ARCHIVO} en {ruta.parent}: ejecuta python3 copiar_al_backend.py afluencia"
        )

    datos: dict[tuple[str, int], DatoMes] = {}
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        for numero, fila in enumerate(csv.DictReader(archivo), start=2):
            try:
                mes = int(fila["mes"])
                nivel = fila["nivel"]
                if not 1 <= mes <= 12 or nivel not in NIVELES or nivel == "sin_datos":
                    raise ValueError
                datos[(fila["recinto_id"], mes)] = DatoMes(
                    nombre=fila["nombre"],
                    visitas=int(fila["visitas_promedio"]),
                    nivel=nivel,  # type: ignore[arg-type]  # validado arriba
                    anio_inicio=int(fila["anio_inicio"]),
                    anio_fin=int(fila["anio_fin"]),
                )
            except (KeyError, TypeError, ValueError) as error:
                raise ArtefactoInvalido(f"{ARCHIVO}, fila {numero}: datos inválidos") from error
    return TablaAfluencia(datos)


@cache
def tabla_afluencia() -> TablaAfluencia:
    """Se lee una sola vez. Si falta, las recomendaciones siguen funcionando con sin_datos."""
    try:
        tabla = leer_tabla()
    except ArtefactoInvalido as error:
        log.error(f"No se pudo cargar la afluencia: {error}")
        return TablaAfluencia()
    recintos = len({clave for clave, _ in tabla.datos})
    log.info(f"Afluencia cargada: {recintos} recintos")
    return tabla


TablaAfluenciaDep = Annotated[TablaAfluencia, Depends(tabla_afluencia)]
