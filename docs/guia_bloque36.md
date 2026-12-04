# Entrega Bloque 36: API y pruebas HTTP

Esta entrega vive en archivos nuevos para no modificar los del proyecto que ya existían:

- `api/bloque36_main.py`: API FastAPI con `POST /consultas` y `GET /salud`.
- `api/bloque36_esquemas.py`: esquemas y límites de validación.
- `casos.py`: casos válidos e inválidos compartidos por ambas suites.
- `tests/test_api.py`: ejecución de los casos desde dentro con `TestClient`.
- `cliente_externo.py`: ejecución desde un cliente HTTP real.
- `registrar_pruebas.py`: comprobación de cobertura y generación del registro.
- `docs/registro_pruebas.md`: evidencia de la ejecución externa.

## Preparación

Desde la raíz del repositorio instala las dependencias de esta entrega:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

La API reutiliza la lógica RAG de `src/servicio_rag.py`. Para una prueba reproducible sin credenciales ni llamadas a Gemini, inicia el modo simulado:

```powershell
$env:COPILOTO_API_MODO = "simulado"
.\venv\Scripts\python.exe -m uvicorn api.bloque36_main:app --reload
```

En otra terminal, desde la raíz:

```powershell
.\venv\Scripts\python.exe -m pytest -q tests\test_api.py
.\venv\Scripts\python.exe cliente_externo.py
.\venv\Scripts\python.exe registrar_pruebas.py
```

La documentación interactiva queda disponible en `http://127.0.0.1:8000/docs`. Para consultar con el índice y el modelo reales, no definas `COPILOTO_API_MODO`; configura `.env` y el índice RAG conforme al README del proyecto.

## Evidencia

El registro generado en esta entrega se ejecutó contra el servidor local en modo simulado, sin consumir solicitudes de Gemini. Incluye doce casos: tres válidos y nueve inválidos, con respuestas esperadas 404, 405 y 422.
