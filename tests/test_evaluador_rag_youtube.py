import pytest

from src.evaluador_rag_youtube import (
    calcular_metricas,
    resolver_fragmentos_relevantes,
)


def test_metricas_precision_exhaustividad_y_f1():
    resultado = calcular_metricas(
        ["relevante-1", "irrelevante", "relevante-2"],
        {"relevante-1", "relevante-2", "no-recuperado"},
    )
    assert resultado == {
        "precision": pytest.approx(2 / 3),
        "exhaustividad": pytest.approx(2 / 3),
        "f1": pytest.approx(2 / 3),
    }


def test_resuelve_anclas_a_ids_del_indice_persistido():
    relevantes = resolver_fragmentos_relevantes(
        ["id-1", "id-2", "id-3"],
        ["fragmento sobre titulos", "fragmento de retencion", "otro texto"],
        ["fragmento sobre titulos", "fragmento de retencion"],
    )
    assert relevantes == {"id-1", "id-2"}


def test_falla_con_ancla_que_no_existe_en_el_indice():
    with pytest.raises(ValueError, match="No se encontro"):
        resolver_fragmentos_relevantes(
            ["id-1"],
            ["fragmento disponible"],
            ["referencia inventada"],
        )


def test_falla_si_no_hay_fragmentos_relevantes():
    with pytest.raises(ValueError, match="al menos un fragmento"):
        calcular_metricas(["id-1"], set())
