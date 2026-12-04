"""Modelos de entrada y salida de la entrega del Bloque 36."""
from pydantic import BaseModel, ConfigDict, Field


class Consulta(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    pregunta: str = Field(
        min_length=3,
        max_length=500,
        description="Pregunta en lenguaje natural sobre creación y crecimiento en YouTube.",
        examples=["¿Qué caracteriza a un buen título para YouTube?"],
    )


class Respuesta(BaseModel):
    respuesta: str
    fuentes: list[str]


class SaludRespuesta(BaseModel):
    estado: str


class CampoError(BaseModel):
    campo: str
    problema: str


class ErrorAPI(BaseModel):
    codigo: str
    mensaje: str
    campos: list[CampoError] | None = None
