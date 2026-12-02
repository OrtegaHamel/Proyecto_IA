import sys
import re

from ficha_datos import RUTA, cargar


def lista(elementos):
    return ", ".join(elementos) if elementos else "ninguno"


def resumen(ficha):
    rf, rnf, cajones = ficha["rf"], ficha["rnf"], ficha["cajones"]
    con_criterio = {rid for criterio in ficha["criterios"] for rid in criterio["cubre"]}
    probados = {cid for hito in ficha["hitos"] for cid in hito["criterios"]}
    ids_criterios = {criterio["id"] for criterio in ficha["criterios"]}
    exigidos = cajones["Imprescindible"] + list(rnf)
    total = sum(hito["horas"] for hito in ficha["hitos"])
    tope = (
        ficha["disponibles"] - ficha["margen"]
        if ficha["disponibles"] is not None and ficha["margen"] is not None
        else None
    )
    with open(RUTA, encoding="utf-8") as archivo:
        texto = archivo.read()
    from verificar_ficha import leer_secciones
    req = leer_secciones(texto)[2][1]
    fuera_match = re.search(r"(?m)^- Fuera de alcance:\s*(.*)$", req)
    fuera = re.findall(r"RF-\d{2}", fuera_match.group(1)) if fuera_match else []
    deseables_match = re.search(r"(?m)^- Deseable:\s*(.*)$", req)
    deseables = re.findall(r"RF-\d{2}", deseables_match.group(1)) if deseables_match else []
    print(f"RF: {len(rf)} | RNF: {len(rnf)}")
    print(
        f"Alcance: imprescindibles {len(cajones['Imprescindible'])}, "
        f"deseables {len(deseables)}, "
        f"fuera de alcance {len(fuera)}"
    )
    print(f"Criterios de aceptacion: {len(ids_criterios)}")
    print("Imprescindibles y RNF sin criterio:", lista(sorted(set(exigidos) - con_criterio)))
    print(f"Hitos: {len(ficha['hitos'])}")
    if tope is not None:
        print(f"Horas planificadas: {total:.1f} h de {tope:.1f} h posibles")
    print("Criterios que ningun hito comprueba:", lista(sorted(ids_criterios - probados)))
    hitos_sin_criterio = [
        hito["id"] for hito in ficha["hitos"] if not hito["criterios"]
    ]
    print("Hitos sin criterio:", lista(hitos_sin_criterio))


if __name__ == "__main__":
    ficha = cargar()
    resumen(ficha)
