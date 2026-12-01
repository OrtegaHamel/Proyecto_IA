"""Mide precision@k y exhaustividad@k sobre el corpus real de YouTube."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

if __package__:
    from .configuracion import RAIZ, ruta_indice
    from .rag_indexer import cargar_vectorstore
else:
    from configuracion import RAIZ, ruta_indice
    from rag_indexer import cargar_vectorstore


CASOS_DEFAULT = RAIZ / "data" / "evaluacion_recuperacion_youtube.json"
REPORTE_DEFAULT = RAIZ / "docs" / "evaluacion_recuperacion_youtube.md"


def calcular_metricas(ids_recuperados: list[str], ids_relevantes: set[str]) -> dict[str, float]:
    if not ids_relevantes:
        raise ValueError("Cada caso debe tener al menos un fragmento relevante.")
    aciertos = sum(identificador in ids_relevantes for identificador in ids_recuperados)
    precision = aciertos / len(ids_recuperados) if ids_recuperados else 0.0
    exhaustividad = aciertos / len(ids_relevantes)
    f1 = (
        2 * precision * exhaustividad / (precision + exhaustividad)
        if precision + exhaustividad
        else 0.0
    )
    return {
        "precision": precision,
        "exhaustividad": exhaustividad,
        "f1": f1,
    }


def resolver_fragmentos_relevantes(
    ids_documentos: list[str],
    textos_documentos: list[str],
    anclas_relevantes: list[str],
) -> set[str]:
    if len(ids_documentos) != len(textos_documentos):
        raise ValueError("El indice devolvio cantidades distintas de ids y documentos.")

    relevantes = set()
    for ancla in anclas_relevantes:
        coincidencias = {
            identificador
            for identificador, texto in zip(ids_documentos, textos_documentos)
            if ancla in texto
        }
        if not coincidencias:
            raise ValueError(
                f"No se encontro en el indice el fragmento relevante marcado: {ancla!r}"
            )
        relevantes.update(coincidencias)
    return relevantes


def evaluar_recuperacion(vectorstore, casos: list[dict], k: int = 3) -> list[dict]:
    if k < 1:
        raise ValueError("k debe ser un entero mayor que cero.")
    inventario = vectorstore.get(include=["documents"])
    ids_documentos = inventario["ids"]
    textos_documentos = inventario["documents"]
    resultados = []

    for caso in casos:
        ids_relevantes = resolver_fragmentos_relevantes(
            ids_documentos,
            textos_documentos,
            caso["fragmentos_relevantes"],
        )
        recuperados = vectorstore.similarity_search_with_score(caso["pregunta"], k=k)
        contenido_a_id = dict(zip(textos_documentos, ids_documentos))
        ids_recuperados = []
        distancias = []
        for documento, distancia in recuperados:
            identificador = contenido_a_id.get(documento.page_content)
            if identificador is None:
                raise ValueError(
                    "Un fragmento recuperado no coincide con el inventario del indice."
                )
            ids_recuperados.append(identificador)
            distancias.append(float(distancia))

        metricas = calcular_metricas(ids_recuperados, ids_relevantes)
        resultados.append({
            "id": caso["id"],
            "pregunta": caso["pregunta"],
            "k_solicitado": k,
            "ids_relevantes": sorted(ids_relevantes),
            "ids_recuperados": ids_recuperados,
            "aciertos": len(set(ids_recuperados) & ids_relevantes),
            "cantidad_recuperada": len(ids_recuperados),
            "distancias": distancias,
            **metricas,
        })
    return resultados


def crear_reporte(resultados: list[dict], k: int, total_documentos: int) -> str:
    if not resultados:
        raise ValueError("No hay resultados para incluir en el reporte.")
    promedios = {
        clave: sum(resultado[clave] for resultado in resultados) / len(resultados)
        for clave in ("precision", "exhaustividad", "f1")
    }
    lineas = [
        "# Evaluación de recuperación RAG — Copiloto de YouTube",
        "",
        f"- Fecha UTC: {datetime.now(timezone.utc).isoformat()}",
        "- Corpus: `data/conocimiento_youtube.md`",
        f"- Índice persistido: `{ruta_indice(real=True)}`",
        f"- Fragmentos en el índice: {total_documentos}",
        f"- Casos de evaluación: {len(resultados)}",
        f"- Configuración: `k={k}`; embedding: `{os.getenv('GEMINI_EMBEDDING_MODEL', 'models/gemini-embedding-001')}`",
        "- Relevancia de referencia: etiquetada manualmente con fragmentos del corpus; el script resuelve sus IDs en el índice persistido.",
        "",
        "## Resultados por pregunta",
        "",
        "| Caso | Pregunta | Relevantes recuperados | Recuperados | Precisión@k | Exhaustividad@k | F1@k |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for resultado in resultados:
        lineas.append(
            f"| {resultado['id']} | {resultado['pregunta']} | "
            f"{resultado['aciertos']}/{len(resultado['ids_relevantes'])} | "
            f"{resultado['cantidad_recuperada']}/{k} | "
            f"{resultado['precision']:.3f} | {resultado['exhaustividad']:.3f} | "
            f"{resultado['f1']:.3f} |"
        )

    lineas.extend([
        "",
        "## Promedio macro",
        "",
        f"- Precisión@{k}: **{promedios['precision']:.3f}**",
        f"- Exhaustividad@{k}: **{promedios['exhaustividad']:.3f}**",
        f"- F1@{k}: **{promedios['f1']:.3f}**",
        "",
        "## Método y límites",
        "",
        f"La precisión@{k} es el número de fragmentos relevantes recuperados dividido por el número de fragmentos devueltos. "
        "La exhaustividad@k es el número de fragmentos relevantes recuperados dividido por el total de fragmentos relevantes etiquetados para esa pregunta. "
        "El promedio macro da el mismo peso a cada pregunta.",
        "",
        "Los fragmentos relevantes se etiquetaron manualmente leyendo el corpus. Las métricas dependen de este conjunto pequeño de ocho preguntas y de sus etiquetas; no representan una garantía de calidad para todas las consultas. "
        "Las distancias del vector store se guardan en la salida JSON de la corrida, no se interpretan como probabilidades.",
        "",
        "### Fragmentos comparados",
        "",
    ])
    for resultado in resultados:
        lineas.extend([
            f"#### {resultado['id']}",
            "",
            f"- IDs relevantes: `{', '.join(resultado['ids_relevantes'])}`",
            f"- IDs recuperados, por orden: `{', '.join(resultado['ids_recuperados'])}`",
            "",
        ])
    return "\n".join(lineas) + "\n"


def main() -> None:
    load_dotenv(RAIZ / ".env")
    ruta_indice_actual = ruta_indice(real=True)
    if not ruta_indice_actual.is_dir():
        raise FileNotFoundError(
            f"No existe el índice persistido: {ruta_indice_actual}. "
            "Prepara primero el corpus con src\\preparar_rag_youtube.py."
        )

    casos = json.loads(CASOS_DEFAULT.read_text(encoding="utf-8"))
    vectorstore = cargar_vectorstore(str(ruta_indice_actual))
    k = 3
    resultados = evaluar_recuperacion(vectorstore, casos, k=k)
    cantidad_documentos = len(vectorstore.get()["ids"])
    REPORTE_DEFAULT.write_text(
        crear_reporte(resultados, k, cantidad_documentos),
        encoding="utf-8",
    )
    salida = {
        "reporte": str(REPORTE_DEFAULT),
        "casos": resultados,
    }
    print(json.dumps(salida, ensure_ascii=False, indent=2))
    print(f"\nReporte guardado en: {REPORTE_DEFAULT}")


if __name__ == "__main__":
    main()
