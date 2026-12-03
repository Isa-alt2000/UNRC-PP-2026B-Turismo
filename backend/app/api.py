from fastapi import APIRouter

from app.afluencia.router import router as afluencia_router
from app.core.config import settings
from app.gustos.router import router as gustos_router
from app.itinerarios.router import router as itinerarios_router
from app.puntos_partida.router import router as puntos_partida_router
from app.recintos.router import router as recintos_router
from app.recomendaciones.router import router as recomendaciones_router

api_router = APIRouter(prefix=settings.api_prefix)
api_router.include_router(afluencia_router)
api_router.include_router(gustos_router)
api_router.include_router(itinerarios_router)
api_router.include_router(puntos_partida_router)
api_router.include_router(recintos_router)
api_router.include_router(recomendaciones_router)
