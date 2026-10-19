import pytest

from evals.run_divulgador import CASOS, evaluar_veredictos
from evals.validacion import validar_guion

CASO = {"nombre": "x", "palabras_clave": ["urano", "frio"], "esperado": "revision_humana"}


def _v(hecho, veredicto):
    return {"hecho": hecho, "en_lista_guionista": True, "veredicto": veredicto, "motivo": "m"}


@pytest.mark.parametrize("caso", CASOS, ids=[c["nombre"] for c in CASOS])
def test_guiones_de_prueba_son_validos(caso):
    assert validar_guion(caso["guion"]) == []


def test_veredicto_correcto():
    assert evaluar_veredictos([_v("Urano es el mas frio", "revision_humana")], CASO) == []


def test_matching_sin_tildes():
    assert evaluar_veredictos([_v("Urano es el planeta más FRÍO", "revision_humana")], CASO) == []


def test_veredicto_equivocado():
    errores = evaluar_veredictos([_v("Urano es el mas frio", "aprobado")], CASO)
    assert any("esperaba revision_humana" in e for e in errores)


def test_hecho_no_detectado():
    errores = evaluar_veredictos([_v("Marte tiene dos lunas", "aprobado")], CASO)
    assert any("no detecto" in e for e in errores)


def test_otros_hechos_se_ignoran():
    veredictos = [_v("Marte tiene dos lunas", "no_verificable"), _v("Urano es el mas frio", "revision_humana")]
    assert evaluar_veredictos(veredictos, CASO) == []


@pytest.mark.parametrize("respuesta", [{}, "x", None, [{"veredicto": "aprobado"}], [_v("Urano frio", "ok")]])
def test_respuesta_con_forma_invalida(respuesta):
    assert evaluar_veredictos(respuesta, CASO) != []
