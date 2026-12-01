# Evaluación de recuperación RAG — Copiloto de YouTube

- Fecha UTC: 2026-11-30T23:20:56.407818+00:00
- Corpus: `data/conocimiento_youtube.md`
- Índice persistido: `D:\Bootcamp_IA\ProyectoIA\data\vectorstore_youtube`
- Fragmentos en el índice: 12
- Casos de evaluación: 8
- Configuración: `k=3`; embedding: `models/gemini-embedding-001`
- Relevancia de referencia: etiquetada manualmente con fragmentos del corpus; el script resuelve sus IDs en el índice persistido.

## Resultados por pregunta

| Caso | Pregunta | Relevantes recuperados | Recuperados | Precisión@k | Exhaustividad@k | F1@k |
|---|---|---:|---:|---:|---:|---:|
| preproduccion | ¿Qué decisiones conviene definir antes de redactar un video? | 1/1 | 3/3 | 0.333 | 1.000 | 0.500 |
| limites_preproduccion | ¿La preproducción garantiza visualizaciones o buenos resultados? | 2/2 | 3/3 | 0.667 | 1.000 | 0.800 |
| estructura_guion | ¿Qué partes puede incluir una estructura útil para el guion? | 1/1 | 3/3 | 0.333 | 1.000 | 0.500 |
| estimacion_retencion | ¿Una estimación de palabras por minuto mide la retención real? | 1/1 | 3/3 | 0.333 | 1.000 | 0.500 |
| titulos_seo | ¿Cómo se recomienda redactar títulos e integrar palabras clave? | 1/1 | 3/3 | 0.333 | 1.000 | 0.500 |
| descripcion_etiquetas | ¿La descripción y las etiquetas garantizan un CTR o crecimiento? | 2/2 | 3/3 | 0.667 | 1.000 | 0.800 |
| medir_retencion | ¿Cuándo se conoce la retención real de un video? | 1/1 | 3/3 | 0.333 | 1.000 | 0.500 |
| no_inventar_metricas | ¿Qué debe evitar inventar el copiloto sobre el rendimiento? | 1/1 | 3/3 | 0.333 | 1.000 | 0.500 |

## Promedio macro

- Precisión@3: **0.417**
- Exhaustividad@3: **1.000**
- F1@3: **0.575**

## Método y límites

La precisión@3 es el número de fragmentos relevantes recuperados dividido por el número de fragmentos devueltos. La exhaustividad@k es el número de fragmentos relevantes recuperados dividido por el total de fragmentos relevantes etiquetados para esa pregunta. El promedio macro da el mismo peso a cada pregunta.

Los fragmentos relevantes se etiquetaron manualmente leyendo el corpus. Las métricas dependen de este conjunto pequeño de ocho preguntas y de sus etiquetas; no representan una garantía de calidad para todas las consultas. Las distancias del vector store se guardan en la salida JSON de la corrida, no se interpretan como probabilidades.

### Fragmentos comparados

#### preproduccion

- IDs relevantes: `b084d6b6-3c0a-425a-abcd-bff1e8ebc38e`
- IDs recuperados, por orden: `b084d6b6-3c0a-425a-abcd-bff1e8ebc38e, 92f378c1-69a2-4f0d-943c-6d2ddb98fd76, 789cb84b-ba93-4fa8-83e6-d93d0c440a98`

#### limites_preproduccion

- IDs relevantes: `66b8b591-6527-489d-92f3-56675e6fbb92, b084d6b6-3c0a-425a-abcd-bff1e8ebc38e`
- IDs recuperados, por orden: `b084d6b6-3c0a-425a-abcd-bff1e8ebc38e, 66b8b591-6527-489d-92f3-56675e6fbb92, bcecfc7d-8fba-4e52-ba24-b0aced31c475`

#### estructura_guion

- IDs relevantes: `92f378c1-69a2-4f0d-943c-6d2ddb98fd76`
- IDs recuperados, por orden: `351eb26e-8bc2-4bc2-b8f6-3d0d01a09307, 92f378c1-69a2-4f0d-943c-6d2ddb98fd76, d021fc98-2185-4056-97fc-a7a2443761bd`

#### estimacion_retencion

- IDs relevantes: `9786d40b-9862-47f7-837d-3b1ad604da48`
- IDs recuperados, por orden: `9786d40b-9862-47f7-837d-3b1ad604da48, d021fc98-2185-4056-97fc-a7a2443761bd, 8747da31-c9a3-443a-a141-041913c55b23`

#### titulos_seo

- IDs relevantes: `789cb84b-ba93-4fa8-83e6-d93d0c440a98`
- IDs recuperados, por orden: `789cb84b-ba93-4fa8-83e6-d93d0c440a98, de3423d2-840e-4fdf-9756-77185ed9b573, bcecfc7d-8fba-4e52-ba24-b0aced31c475`

#### descripcion_etiquetas

- IDs relevantes: `789cb84b-ba93-4fa8-83e6-d93d0c440a98, bcecfc7d-8fba-4e52-ba24-b0aced31c475`
- IDs recuperados, por orden: `bcecfc7d-8fba-4e52-ba24-b0aced31c475, 789cb84b-ba93-4fa8-83e6-d93d0c440a98, de3423d2-840e-4fdf-9756-77185ed9b573`

#### medir_retencion

- IDs relevantes: `d021fc98-2185-4056-97fc-a7a2443761bd`
- IDs recuperados, por orden: `d021fc98-2185-4056-97fc-a7a2443761bd, 9786d40b-9862-47f7-837d-3b1ad604da48, 8747da31-c9a3-443a-a141-041913c55b23`

#### no_inventar_metricas

- IDs relevantes: `0c5cbf7e-aa00-4e24-8799-7eba8e92382b`
- IDs recuperados, por orden: `d021fc98-2185-4056-97fc-a7a2443761bd, a93a43fe-4e38-457a-8b51-7b69fd94bd7f, 0c5cbf7e-aa00-4e24-8799-7eba8e92382b`

