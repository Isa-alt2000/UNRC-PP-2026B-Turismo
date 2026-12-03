from typing import Annotated

from fastapi import APIRouter, Query

from app.afluencia.schemas import ComparacionVisitas, RecintoVisitas
from app.afluencia.tabla import TablaAfluencia, TablaAfluenciaDep
from app.core.exceptions import ServicioNoDisponible

router = APIRouter(prefix="/afluencia", tags=["afluencia"])

MESES = (
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
)

# Dos zonas arqueológicas igual de valiosas, a orillas del mismo lago, con afluencias muy distintas.
COMPARADOS = (("R0002", "Tzintzuntzan"), ("R0015", "Ihuatzio"))
DESCRIPCION = "Dos zonas arqueológicas purépechas a orillas del lago de Pátzcuaro."


def comparar(tabla: TablaAfluencia, mes: int) -> ComparacionVisitas:
    datos = [(nombre, tabla.dato(clave, mes)) for clave, nombre in COMPARADOS]
    if any(dato is None for _, dato in datos):
        raise ServicioNoDisponible("La afluencia no está disponible")

    recintos = [
        RecintoVisitas(nombre=nombre, visitas=dato.visitas, nivel=dato.nivel)
        for nombre, dato in datos
        if dato is not None
    ]
    inicio = min(dato.anio_inicio for _, dato in datos if dato is not None)
    fin = max(dato.anio_fin for _, dato in datos if dato is not None)
    return ComparacionVisitas(
        mes=MESES[mes - 1],
        descripcion=DESCRIPCION,
        recintos=recintos,
        fuente=f"Fuente: INAH, promedio de visitas registradas de {inicio} a {fin}.",
    )


@router.get(
    "/comparacion",
    response_model=ComparacionVisitas,
    responses={503: {"description": "La afluencia no está disponible"}},
)
def comparacion(
    tabla: TablaAfluenciaDep,
    mes: Annotated[int, Query(ge=1, le=12, description="Mes a comparar")],
) -> ComparacionVisitas:
    """Visitas promedio del mes en dos recintos parecidos, para la portada."""
    return comparar(tabla, mes)
