FACTOR_NOVEDAD = 1.5
HORAS_DISPONIBLES = 20
RESERVA_PRUEBAS_DOCS = 0.30
MARGEN_IMPREVISTOS = 0.20
CAPAS_OBLIGATORIAS = {"api", "rag", "agente", "observabilidad"}

funcionalidades = [
    {"id": "RF-01", "horas": 2, "capa": "api", "nombre": "Estructura de guion", "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RF-02", "horas": 2, "capa": "api", "nombre": "Estrategia SEO", "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RF-03", "horas": 2, "capa": "agente", "nombre": "Plan de retencion", "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RF-04", "horas": 3, "capa": "rag", "nombre": "Recuperacion citada", "tipo": "imprescindible", "novedad": True, "sistema_real": False},
    {"id": "RF-05", "horas": 2, "capa": "observabilidad", "nombre": "Respuesta segura fuera de alcance", "tipo": "imprescindible", "novedad": True, "sistema_real": False},
    {"id": "RF-06", "horas": 3, "capa": "api", "nombre": "Frontend sencillo para consultas", "tipo": "deseable", "novedad": True, "sistema_real": False},
]


def horas_reales(funcionalidad):
    return (
        funcionalidad["horas"] * FACTOR_NOVEDAD
        if funcionalidad["novedad"]
        else funcionalidad["horas"]
    )


def presupuesto(lista):
    bruto = sum(horas_reales(f) for f in lista)
    return round(bruto / (1 - RESERVA_PRUEBAS_DOCS - MARGEN_IMPREVISTOS), 1)


def recortar(lista):
    margen_horas = HORAS_DISPONIBLES * MARGEN_IMPREVISTOS
    disponible_construccion = round(HORAS_DISPONIBLES - margen_horas, 1)
    dentro = []
    fuera = []
    usado = 0.0
    for funcionalidad in sorted(lista, key=lambda f: (f["tipo"] != "imprescindible", f["id"])):
        reales = horas_reales(funcionalidad)
        if usado + reales <= disponible_construccion:
            dentro.append(funcionalidad)
            usado += reales
        else:
            fuera.append(funcionalidad)
    return dentro, fuera, round(usado, 1)


def informe(lista):
    pedido = sum(horas_reales(f) for f in lista)
    dentro, fuera, usado = recortar(lista)
    margen_horas = HORAS_DISPONIBLES * MARGEN_IMPREVISTOS
    print(f"Horas disponibles: {HORAS_DISPONIBLES:.1f} h")
    print(f"Pedido ajustado: {pedido:.1f} h")
    print(f"Presupuesto: {presupuesto(lista):.1f} h")
    print(f"Margen de imprevistos: {margen_horas:.1f} h")
    print("Dentro del MVP:", ", ".join(f["id"] for f in dentro) or "ninguno")
    print("Fuera del MVP:", ", ".join(f["id"] for f in fuera) or "ninguno")
    print(f"Horas de construccion utilizadas: {usado:.1f} h")
    cubiertas = {f["capa"] for f in dentro}
    faltantes = CAPAS_OBLIGATORIAS - cubiertas
    if faltantes:
        print("Capas obligatorias sin cubrir:", ", ".join(sorted(faltantes)))
    else:
        print("Las cuatro capas obligatorias estan cubiertas.")


if __name__ == "__main__":
    informe(funcionalidades)
