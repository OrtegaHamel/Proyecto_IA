"""Ejecuta los casos de contrato contra una API HTTP en marcha."""
import sys

import httpx2

from casos import CASOS, ejecutar_caso


def ejecutar_pruebas(base_url: str):
    with httpx2.Client(base_url=base_url, timeout=10) as cliente:
        return [
            (caso, *ejecutar_caso(cliente, caso))
            for caso in CASOS
        ]


def main():
    base_url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
    try:
        resultados = ejecutar_pruebas(base_url)
    except httpx2.RequestError as exc:
        sys.exit(f"No se pudo completar la petición a {base_url}: {exc}")

    for caso, correcto, estado, cuerpo in resultados:
        resultado = "PASA" if correcto else "FALLA"
        print(
            f"{caso['id']} {resultado}: esperado {caso['estado']}, "
            f"obtenido {estado} — {cuerpo[:120]}"
        )
    aprobados = sum(correcto for _, correcto, _, _ in resultados)
    print(f"Resultado: {aprobados} de {len(resultados)} casos")
    sys.exit(0 if aprobados == len(resultados) else 1)


if __name__ == "__main__":
    main()
