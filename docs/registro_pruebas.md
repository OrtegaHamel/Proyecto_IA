# Registro de pruebas de la API
Fecha: 2026-12-04
Servicio probado: http://127.0.0.1:8000 (cliente HTTP: httpx2)
Resultado: 12 de 12 casos cumplidos

| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |
| --- | --- | --- | ---: | ---: | --- |
| V-01 | Consulta cubierta sobre títulos de YouTube | POST /consultas `{"pregunta": "¿Qué caracteriza a un buen título para YouT...` | 200 | 200 | PASA |
| V-02 | Consulta fuera del conocimiento disponible | POST /consultas `{"pregunta": "¿Cuál es la capital de Islandia?"}` | 200 | 200 | PASA |
| V-03 | Comprobación de disponibilidad de la API | GET /salud | 200 | 200 | PASA |
| I-01 | Falta el campo obligatorio pregunta | POST /consultas `{}` | 422 | 422 | PASA |
| I-02 | Pregunta demasiado corta | POST /consultas `{"pregunta": "a"}` | 422 | 422 | PASA |
| I-03 | Pregunta compuesta solo por espacios | POST /consultas `{"pregunta": "   "}` | 422 | 422 | PASA |
| I-04 | Pregunta supera el máximo de 500 caracteres | POST /consultas `{"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa...` | 422 | 422 | PASA |
| I-05 | Pregunta con tipo de dato incorrecto | POST /consultas `{"pregunta": 123}` | 422 | 422 | PASA |
| I-06 | Cuerpo que no contiene JSON válido | POST /consultas `{"pregunta":` | 422 | 422 | PASA |
| I-07 | Cantidad de fragmentos inferior al mínimo permitido | POST /consultas `{"pregunta": "¿Qué caracteriza a un buen título para YouT...` | 422 | 422 | PASA |
| I-08 | Método HTTP no permitido para consultas | GET /consultas | 405 | 405 | PASA |
| I-09 | Ruta que no existe | GET /ruta-inexistente | 404 | 404 | PASA |
