import pytest
from fastapi.testclient import TestClient

from api.bloque36_main import (
    ModeloSimulado,
    VectorStoreSimulado,
    app,
    obtener_modelo,
    obtener_vectorstore,
)
from casos import CASOS, ejecutar_caso


@pytest.fixture
def cliente_api():
    app.dependency_overrides[obtener_vectorstore] = VectorStoreSimulado
    app.dependency_overrides[obtener_modelo] = ModeloSimulado
    with TestClient(app, raise_server_exceptions=False) as cliente:
        yield cliente
    app.dependency_overrides.clear()


@pytest.mark.parametrize("caso", CASOS, ids=[caso["id"] for caso in CASOS])
def test_caso_http(cliente_api, caso):
    correcto, estado, cuerpo = ejecutar_caso(cliente_api, caso)
    assert correcto, (
        f"{caso['id']}: esperado {caso['estado']} con "
        f"{caso['contiene']!r}, obtenido {estado}: {cuerpo[:120]}"
    )


def test_errores_de_validacion_tienen_formato_comun(cliente_api):
    respuesta = cliente_api.post("/consultas", json={})
    cuerpo = respuesta.json()

    assert respuesta.status_code == 422
    assert cuerpo["codigo"] == "entrada_invalida"
    assert cuerpo["mensaje"]
    assert cuerpo["campos"][0]["campo"] == "pregunta"
