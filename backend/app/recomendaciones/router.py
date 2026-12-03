from fastapi import APIRouter

from app.afluencia.tabla import TablaAfluenciaDep
from app.core.db import SessionDep
from app.ml.modelo_interes import ModeloInteresDep
from app.recomendaciones import service
from app.recomendaciones.schemas import RespuestaRecomendaciones, SolicitudRecomendaciones

router = APIRouter(prefix="/recomendaciones", tags=["recomendaciones"])


@router.post(
    "",
    response_model=RespuestaRecomendaciones,
    responses={503: {"description": "El modelo de recomendaciones no está disponible"}},
)
def recomendar(
    solicitud: SolicitudRecomendaciones,
    session: SessionDep,
    modelo: ModeloInteresDep,
    afluencia: TablaAfluenciaDep,
) -> RespuestaRecomendaciones:
    """Recibe los gustos del turista y devuelve hasta 10 recintos afines, primero los de menor
    afluencia en el mes del viaje.

    Si hay 3 afines o menos, agrega 3 sugerencias de menor afluencia en recintos_por_afluencia.
    """
    return service.recomendar(session, modelo, afluencia, solicitud)
