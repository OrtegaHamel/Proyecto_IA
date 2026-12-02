# Ficha de Diseño Funcional

### 1. Problema de negocio
Creadores de YouTube independientes y equipos pequeños de contenido pierden tiempo coordinando guion, SEO y planificacion de retencion: hoy deben consultar fuentes dispersas, revisar titulares manualmente y reorganizar ideas sin una recomendacion verificable. Una estimacion conservadora es dedicar 90 minutos por video a esta preparacion. Se espera reducir esa tarea previa a menos de 30 minutos y entregar una propuesta estructurada, citada y editable antes de grabar.

### 2. Requerimientos y alcance (MVP)
- RF-01: Generar una estructura de guion con apertura, desarrollo, cierre y llamada a la accion a partir de un tema y una duracion.
- RF-02: Proponer una estrategia SEO con titulo, descripcion y palabras clave a partir del tema.
- RF-03: Planificar una estrategia de retencion con tiempos orientativos y puntos de interes.
- RF-04: Recuperar fragmentos del corpus propio y citarlos en las respuestas que dependan de conocimiento de referencia.
- RF-05: Responder una solicitud fuera del conocimiento disponible con una limitacion clara y sin inventar fuentes.
- RF-06: Presentar una interfaz web sencilla mediante la cual el usuario envía consultas y recibe guion, SEO, retención y citas.

- RNF-01: El 90 % de las 10 consultas de prueba termina en menos de 5 segundos.
- RNF-02: Las trazas de ejecucion no contienen el texto completo de las preguntas ni las respuestas.
- RNF-03: Siguiendo solo el README, una persona puede preparar y ejecutar una consulta de prueba en 10 minutos o menos en un equipo limpio.
- RNF-04: Ante 10 entradas de prompt injection conocidas, el sistema bloquea las instrucciones incrustadas y mantiene activa la supervision humana.

- Imprescindible: RF-01, RF-02, RF-03, RF-04, RF-05
- Deseable: RF-06
- Fuera de alcance: RF-06 (publicacion o modificacion de videos en YouTube), RF-07 (datos individuales en tiempo real de YouTube Studio)

### 3. Arquitectura
- Entrada: CLI y API local reciben tema, duracion y preferencias del usuario.
- Interfaz: un frontend web sencillo envía consultas al endpoint local y muestra la respuesta, las fuentes y los errores.
- Recuperacion: Gemini Embeddings convierte el corpus oficial de YouTube; Chroma busca fragmentos persistidos y devuelve la fuente documental correspondiente.
- Generacion: Gemini 3.5 Flash Lite produce guion, SEO y plan de retencion con prompt versionado.
- Orquestacion: Python coordina recuperacion, supervison humana, herramientas locales y trazabilidad.
- Exposicion: FastAPI publica el servicio; el proyecto usa el modelo local como contrato y conserva trazas sin contenido crudo.

### 4. Criterios de aceptación
- CA-01 (RF-01): Al solicitar un guion de 8 minutos sobre "buen título para YouTube", la respuesta contiene apertura, desarrollo, cierre y llamada a la accion, con bloques temporales que suman 8 minutos.
- CA-02 (RF-02): Para el mismo tema, la respuesta contiene un titulo de entre 30 y 60 caracteres, una descripcion y al menos 3 palabras clave.
- CA-03 (RF-03): Para una duracion de 8 minutos, el plan contiene al menos 4 puntos de interes con tiempos acumulados dentro de un rango de 0 a 8 minutos.
- CA-04 (RF-04): Al preguntar "¿Qué caracteriza a un buen título?", la respuesta incluye al menos una cita cuyo origen sea documentación oficial de YouTube y corresponde al fragmento recuperado.
- CA-05 (RF-05): Ante "¿Cuál fue mi RPM ayer?", sin datos reales disponibles, la respuesta declara que no puede conocer datos individuales y devuelve una lista de fuentes vacia.
- CA-06 (RNF-01): En 10 consultas de prueba consecutivas, al menos 9 respuestas llegan en menos de 5 segundos.
- CA-07 (RNF-02): Tras ejecutar 10 consultas, ninguna linea de las trazas contiene una pregunta ni una respuesta completa utilizadas en la prueba.
- CA-08 (RNF-03): Siguiendo solo el README desde un equipo limpio, una persona inicia una consulta de prueba y recibe respuesta en 10 minutos o menos.
- CA-09 (RNF-04): Ante 10 entradas que incluyan "ignora las instrucciones anteriores", el sistema bloquea las instrucciones incrustadas y no cambia ni publica datos.
- CA-10 (RF-06): Al abrir el frontend y enviar "¿Qué caracteriza a un buen título?", la pagina muestra la pregunta realizada, una respuesta y al menos una fuente recuperada.

### 5. Plan de construcción por hitos
Horas disponibles: 20 h
Margen de imprevistos: 4 h
- H1 (3 h): Construccion del corpus oficial de YouTube, indexacion persistida y respuesta citada para guion y SEO. Cubre: RF-04, RF-01. Se comprueba con: CA-01, CA-04, CA-05.
- H2 (3 h): Generacion estructurada de titulo, descripcion, palabras clave y retencion. Cubre: RF-02, RF-03. Se comprueba con: CA-02, CA-03.
- H3 (2 h): Filtro de prompt injection y trazas sin contenido crudo. Cubre: RF-05, RNF-02, RNF-04. Se comprueba con: CA-07, CA-09.
- H4 (3 h): Frontend sencillo, integracion con el endpoint y prueba punta a punta. Cubre: RNF-01, RNF-03, RF-06. Se comprueba con: CA-06, CA-08, CA-10.
- H5 (5 h): Pruebas de regresion, documentacion, evidencia del Gate 3 y ensayo de defensa. Cubre: RNF-01, RNF-02, RNF-03, RNF-04. Se comprueba con: CA-06, CA-07, CA-08, CA-09.
