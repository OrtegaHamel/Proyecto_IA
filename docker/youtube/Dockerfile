FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY api/__init__.py api/bloque36_main.py api/bloque36_esquemas.py api/errores.py ./api/
COPY src/configuracion.py src/servicio_rag.py src/rag_indexer.py src/preparar_rag_youtube.py ./src/
COPY data/conocimiento_youtube.md ./data/

RUN useradd --create-home --uid 10001 app \
    && mkdir -p /app/data/vectorstore_youtube \
    && chown -R app:app /app/data
USER app

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/salud')"

CMD ["uvicorn", "api.bloque36_main:app", "--host", "0.0.0.0", "--port", "8000"]
