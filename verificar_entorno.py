"""Verifica dependencias, clave y indice antes de la corrida Gate 2."""
import os
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent
INDICE = RAIZ / "data" / "vectorstore_youtube"
PAQUETES = (
    "langchain-core",
    "langchain-chroma",
    "langgraph",
    "langchain-google-genai",
    "python-dotenv",
)


def main() -> int:
    load_dotenv(RAIZ / ".env")
    problemas = []
    print("Python:", sys.version.split()[0])
    if sys.version_info < (3, 10):
        problemas.append("usar Python 3.10 o superior")

    for paquete in PAQUETES:
        try:
            print(f"{paquete}: {version(paquete)}")
        except PackageNotFoundError:
            print(f"{paquete}: NO instalado")
            problemas.append(f"instalar {paquete}")

    clave = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    print("GEMINI_API_KEY/GOOGLE_API_KEY:", "definida" if clave else "FALTA")
    if not clave:
        problemas.append("definir GEMINI_API_KEY en .env")

    if INDICE.is_dir() and any(INDICE.iterdir()):
        print(f"indice en {INDICE}: ok")
    else:
        print(f"indice en {INDICE}: NO existe o esta vacio")
        problemas.append("ejecutar src/preparar_rag_youtube.py")

    if problemas:
        print("Pendiente: " + "; ".join(problemas))
        return 1
    print("Entorno listo para la corrida final")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
