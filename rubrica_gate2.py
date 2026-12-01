"""Calculo ponderado de la rubric del Gate 2."""
PESOS = {
    "pipeline_funcional": 0.25,
    "recuperacion_citacion": 0.15,
    "costo_latencia": 0.10,
    "personalizacion": 0.15,
    "observabilidad": 0.15,
    "seguridad_gobernanza": 0.20,
}


def promedio_ponderado(puntajes, pesos=PESOS):
    return sum(puntajes[d] * pesos[d] for d in pesos)


def evaluar_gate(puntajes, no_compensables_ok, umbral=80):
    promedio = promedio_ponderado(puntajes)
    return promedio, promedio >= umbral and no_compensables_ok
