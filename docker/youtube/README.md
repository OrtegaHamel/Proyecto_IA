# Docker para el Copiloto de YouTube

Esta configuracion es independiente de los Dockerfiles y Compose de ejemplo que ya existen en `api/`. El build usa la raiz del repositorio como contexto y copia solo los modulos necesarios para el servicio RAG; no empaqueta `cadena.py` ni `contratos.py`.

## Requisitos

- Docker Desktop con Docker Compose.
- Un archivo `.env` en la raiz del repositorio con `GEMINI_API_KEY` valida. Se puede crear desde `.env.example`.

## Primer uso

Ejecuta estos comandos desde la raiz del repositorio en PowerShell. La preparacion del indice llama a Gemini Embeddings y puede consumir solicitudes:

```powershell
docker compose -f docker\youtube\compose.yml run --rm api python src/preparar_rag_youtube.py
docker compose -f docker\youtube\compose.yml up --build
```

La interfaz queda en `http://localhost:8080` y la documentacion de la API en `http://localhost:8000/docs`. Si esos puertos estan ocupados, se pueden cambiar con `COPILOTO_UI_PORT` y `COPILOTO_API_PORT`.

El indice Chroma se conserva en el volumen Docker `copiloto_youtube_index`. Para detener los servicios sin borrar el indice:

```powershell
docker compose -f docker\youtube\compose.yml down
```

La API usa `GEMINI_MODEL` (por defecto `gemini-3.5-flash-lite`) y `GEMINI_EMBEDDING_MODEL` (por defecto `models/gemini-embedding-001`). El archivo `.env` no se copia dentro de las imagenes.
