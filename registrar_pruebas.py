"""Comprueba la cobertura y genera el registro de pruebas HTTP."""
import json
import sys
from datetime import date
from pathlib import Path

import httpx2

from casos import CASOS
from cliente_externo import ejecutar_pruebas


RAIZ = Path(__file__).resolve().parent
RUTA_REGISTRO = RAIZ / "docs" / "registro_pruebas.md"
ESTADOS_OBLIGATORIOS = {404, 405, 422}


def verificar_cobertura(casos):
    errores = []
    identificadores = [caso["id"] for caso in casos]
    if len(identificadores) != len(set(identificadores)):
        errores.append("hay identificadores de caso duplicados")

    validos = [caso for caso in casos if caso["id"].startswith("V-")]
    invalidos = [caso for caso in casos if caso["id"].startswith("I-")]
    if len(validos) < 3:
        errores.append(f"hay {len(validos)} casos válidos; se requieren al menos 3")
    if len(invalidos) < 5:
        errores.append(f"hay {len(invalidos)} casos inválidos; se requieren al menos 5")

    estados = {caso["estado"] for caso in invalidos}
    for estado in sorted(ESTADOS_OBLIGATORIOS - estados):
        errores.append(f"ningún caso inválido espera el estado {estado}")
    return errores


def describir_peticion(caso):
    cuerpo = caso.get("contenido")
    if cuerpo is None and "json" in caso:
        cuerpo = json.dumps(caso["json"], ensure_ascii=False)
    peticion = f"{caso['metodo']} {caso['ruta']}"
    if cuerpo:
        corto = cuerpo if len(cuerpo) <= 60 else cuerpo[:57] + "..."
        peticion += f" `{corto}`"
    return peticion.replace("|", "/").replace("\n", " ")


def registrar(base_url):
    resultados = ejecutar_pruebas(base_url)
    aprobados = sum(correcto for _, correcto, _, _ in resultados)
    lineas = [
        "# Registro de pruebas de la API",
        f"Fecha: {date.today().isoformat()}",
        f"Servicio probado: {base_url} (cliente HTTP: httpx2)",
        f"Resultado: {aprobados} de {len(resultados)} casos cumplidos",
        "",
        "| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |",
        "| --- | --- | --- | ---: | ---: | --- |",
    ]
    for caso, correcto, estado, _ in resultados:
        veredicto = "PASA" if correcto else "FALLA"
        descripcion = caso["descripcion"].replace("|", "/")
        lineas.append(
            f"| {caso['id']} | {descripcion} | {describir_peticion(caso)} "
            f"| {caso['estado']} | {estado} | {veredicto} |"
        )

    RUTA_REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    RUTA_REGISTRO.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return aprobados, len(resultados)


def main():
    base_url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
    errores = verificar_cobertura(CASOS)
    if errores:
        for error in errores:
            print(f"ERROR: {error}")
        sys.exit(1)

    try:
        aprobados, total = registrar(base_url)
    except httpx2.RequestError as exc:
        sys.exit(f"No se pudo completar la petición a {base_url}: {exc}")

    print(
        f"Registro escrito en {RUTA_REGISTRO.relative_to(RAIZ)}: "
        f"{aprobados} de {total} casos"
    )
    sys.exit(0 if aprobados == total else 1)


if __name__ == "__main__":
    main()
