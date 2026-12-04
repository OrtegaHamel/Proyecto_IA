"""API HTTP aislada para la entrega del Bloque 36."""
import os
from functools import lru_cache
from typing import Annotated

from fastapi import Depends, FastAPI, Query
from langchain_core.documents import Document

from src.configuracion import crear_modelo
from src.servicio_rag import cargar_o_crear_indice, ejecutar_consulta

from .bloque36_esquemas import Consulta, ErrorAPI, Respuesta, SaludRespuesta
from .errores import registrar


class VectorStoreSimulado:
    """Backend local y determinista para probar el contrato HTTP sin Gemini."""

    def as_retriever(self, search_kwargs):
        class Retriever:
            def invoke(self, pregunta):
                if any(
                    termino in pregunta.casefold()
                    for termino in ("titulo", "título", "youtube", "retencion", "retención")
                ):
                    return [
                        Document(
                            page_content=(
                                "Un buen título para YouTube es claro, atractivo y "
                                "representa fielmente el contenido del video."
                            ),
                            metadata={"fuente": "conocimiento_youtube.md"},
                        )
                    ]
                return []

        return Retriever()


class ModeloSimulado:
    def invoke(self, prompt):
        class Respuesta:
            content = (
                "Un buen título para YouTube es claro, atractivo y representa "
                "el contenido del video [conocimiento_youtube.md]."
            )
            usage_metadata = {"input_tokens": 0, "output_tokens": 0}

        return Respuesta()


@lru_cache(maxsize=1)
def _vectorstore_real():
    return cargar_o_crear_indice(real=True)[0]


@lru_cache(maxsize=1)
def _modelo_real():
    return crear_modelo()


def obtener_vectorstore():
    if os.getenv("COPILOTO_API_MODO", "").casefold() == "simulado":
        return VectorStoreSimulado()
    return _vectorstore_real()


def obtener_modelo():
    if os.getenv("COPILOTO_API_MODO", "").casefold() == "simulado":
        return ModeloSimulado()
    return _modelo_real()


app = FastAPI(
    title="API del Copiloto de YouTube",
    description="Consulta el conocimiento del proyecto para crear y mejorar videos.",
    version="1.0.0",
)
registrar(app)

ERRORES_CONSULTA = {
    404: {"model": ErrorAPI, "description": "Ruta o recurso inexistente."},
    405: {"model": ErrorAPI, "description": "Método HTTP no permitido."},
    422: {"model": ErrorAPI, "description": "Entrada inválida."},
    500: {"model": ErrorAPI, "description": "Error interno sin detalles sensibles."},
}


@app.get(
    "/salud",
    response_model=SaludRespuesta,
    summary="Verifica que la API está disponible",
    responses={405: ERRORES_CONSULTA[405]},
    tags=["estado"],
)
def salud():
    return SaludRespuesta(estado="ok")


@app.post(
    "/consultas",
    response_model=Respuesta,
    summary="Consulta el conocimiento del Copiloto de YouTube",
    responses=ERRORES_CONSULTA,
    tags=["copiloto"],
)
def consultar(
    datos: Consulta,
    vectorstore=Depends(obtener_vectorstore),
    chat_model=Depends(obtener_modelo),
    k: Annotated[int, Query(ge=1, le=10, description="Cantidad de fragmentos a recuperar")] = 3,
):
    resultado = ejecutar_consulta(
        datos.pregunta,
        vectorstore,
        chat_model=chat_model,
        k=k,
    )
    return Respuesta(
        respuesta=resultado["respuesta"],
        fuentes=resultado["fuentes"],
    )
