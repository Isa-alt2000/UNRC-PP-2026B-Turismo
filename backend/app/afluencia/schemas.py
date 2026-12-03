from pydantic import BaseModel, Field

from app.afluencia.tabla import Afluencia


class RecintoVisitas(BaseModel):
    nombre: str
    visitas: int = Field(ge=0, description="Visitas promedio del mes")
    nivel: Afluencia


class ComparacionVisitas(BaseModel):
    """Lo que muestra la tarjeta de la portada."""

    mes: str = Field(examples=["abril"])
    descripcion: str
    recintos: list[RecintoVisitas]
    fuente: str
