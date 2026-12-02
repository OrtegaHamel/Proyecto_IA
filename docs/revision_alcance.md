# Revisión del alcance
Revisor: Alvaro Ortega (autorrevisión)
Fecha: 2026-12-02

- Hallazgo 1 (criterio 2): El alcance necesita distinguir datos individuales disponibles de datos que el MVP no puede consultar, para evitar que RF-05 parezca una fuente real.
  Decisión: aceptado. Cambio: se añadio la limitacion fuera de alcance de YouTube Studio y CA-05 exige declarar que no puede conocer datos individuales.

- Hallazgo 2 (criterio 4): Las trazas deben ser medibles sin depender de una inspeccion subjetiva del contenido generado.
  Decisión: aceptado. Cambio: CA-07 exige que ninguna linea del registro contenga el texto completo usado en las consultas de prueba.

- Hallazgo 3 (criterio 5): El hito final debe separar las ejecuciones de prueba de documentacion y ensayo para que el plan conserve algo ejecutable en cada etapa.
  Decisión: rechazado. Motivo: el hito final se reserva expresamente a pruebas, documentacion y defensa y todas sus comprobaciones siguen asociadas a criterios medibles.

- Hallazgo 4 (criterio 3): La construcción del corpus RAG debe basarse en documentación oficial de YouTube y no quedar implícita en la recuperación.
  Decisión: aceptado. Cambio: H1 incorpora explícitamente la selección y construcción del corpus oficial, y CA-04 exige una cita con origen documental oficial.

- Hallazgo 5 (criterio 2): El frontend facilitaría probar el sistema, pero no es indispensable para que el núcleo RAG funcione.
  Decisión: aceptado. Cambio: RF-06 pasó a Deseable, con CA-10 y una implementación de 3 h dentro de H4.

- Acierto: El MVP mantiene cinco RF observables y separa los riesgos no funcionales con numeros y umbrales verificables.
