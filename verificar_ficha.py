import re
import sys
from pathlib import Path

RUTA = "docs/ficha_diseno_funcional.md"

SECCIONES = {
    1: "1. Problema de negocio",
    2: "2. Requerimientos y alcance (MVP)",
    3: "3. Arquitectura",
    4: "4. Criterios de aceptación",
    5: "5. Plan de construcción por hitos",
}


def leer_secciones(texto):
    patron = re.compile(r"(?m)^### (\d)\. ([^\n]+)\n")
    coincidencias = list(patron.finditer(texto))
    secciones = {}
    for i, coincidencia in enumerate(coincidencias):
        numero = int(coincidencia.group(1))
        inicio = coincidencia.end()
        fin = coincidencias[i + 1].start() if i + 1 < len(coincidencias) else len(texto)
        secciones[numero] = (coincidencia.group(2), texto[inicio:fin].strip())
    return secciones


def verificar(texto):
    errores = []
    avisos = []
    secciones = leer_secciones(texto)
    for numero, titulo in SECCIONES.items():
        if numero not in secciones:
            errores.append(f"falta la seccion {numero}: {titulo}")
            continue
        if "[COMPLETAR" in secciones[numero][1] or "[PENDIENTE" in secciones[numero][1]:
            errores.append(f"la seccion {numero} tiene una marca pendiente")
    if not errores:
        req = secciones.get(2, ("", ""))[1]
        for etiqueta in ("Imprescindible:", "Deseable:", "Fuera de alcance:"):
            if etiqueta not in req:
                errores.append(f"falta el cajon '{etiqueta}'")
        if not re.search(r"(?m)^- RNF-\d{2}: ", req):
            errores.append("no hay requerimientos no funcionales RNF")
    return errores, avisos


if __name__ == "__main__":
    ruta = Path(RUTA)
    if not ruta.exists():
        sys.exit(f"No existe {RUTA}.")
    errores, avisos = verificar(ruta.read_text(encoding="utf-8"))
    for aviso in avisos:
        print("AVISO:", aviso)
    for error in errores:
        print("ERROR:", error)
    if errores:
        sys.exit(1)
