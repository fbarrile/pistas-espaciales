import copy

import pytest

from evals.validacion import validar_guion


def _paso(**cambios):
    paso = {
        "pista_narrada": "Bip ve algo brillante.",
        "opciones": ["A", "B", "C"],
        "indice_correcto": 1,
        "mensaje_acierto": "¡Muy bien!",
        "mensaje_error": "Mirá de nuevo con calma.",
    }
    paso.update(cambios)
    return paso


def _guion(**cambios):
    guion = {
        "tarjeta_mision": "Hoy buscamos un satelite.",
        "pasos": [_paso(), _paso()],
        "resolucion": "Lo encontramos.",
        "bitacora": "Un dato curioso.",
        "hechos_categoricos": ["Un satelite da vueltas alrededor de un planeta"],
    }
    guion.update(cambios)
    return guion


def test_guion_valido_no_tiene_errores():
    assert validar_guion(_guion()) == []


def test_no_es_un_dict():
    assert validar_guion([]) != []


@pytest.mark.parametrize(
    "campo", ["tarjeta_mision", "pasos", "resolucion", "bitacora", "hechos_categoricos"]
)
def test_falta_clave_de_primer_nivel(campo):
    guion = _guion()
    del guion[campo]
    assert validar_guion(guion) != []


@pytest.mark.parametrize("cantidad", [0, 1, 4])
def test_cantidad_de_pasos_fuera_de_2_a_3(cantidad):
    errores = validar_guion(_guion(pasos=[_paso() for _ in range(cantidad)]))
    assert any("entre 2 y 3" in e for e in errores)


def test_tres_pasos_es_valido():
    assert validar_guion(_guion(pasos=[_paso(), _paso(), _paso()])) == []


@pytest.mark.parametrize("indice", [-1, 3, 99])
def test_indice_correcto_fuera_de_rango(indice):
    guion = _guion(pasos=[_paso(), _paso(indice_correcto=indice)])
    errores = validar_guion(guion)
    assert any("paso 2" in e and "fuera de rango" in e for e in errores)


@pytest.mark.parametrize("indice", ["1", 1.0, None, True])
def test_indice_correcto_de_tipo_invalido(indice):
    errores = validar_guion(_guion(pasos=[_paso(indice_correcto=indice), _paso()]))
    assert any("paso 1" in e and "indice_correcto" in e for e in errores)


def test_falta_indice_correcto():
    paso = _paso()
    del paso["indice_correcto"]
    assert validar_guion(_guion(pasos=[paso, _paso()])) != []


def test_opciones_vacias_o_insuficientes():
    assert validar_guion(_guion(pasos=[_paso(opciones=[], indice_correcto=0), _paso()])) != []
    assert validar_guion(_guion(pasos=[_paso(opciones=["A"], indice_correcto=0), _paso()])) != []


def test_opcion_que_no_es_texto():
    assert validar_guion(_guion(pasos=[_paso(opciones=["A", ""]), _paso()])) != []


def test_mensaje_vacio():
    assert validar_guion(_guion(pasos=[_paso(mensaje_error=" "), _paso()])) != []


def test_no_muta_el_guion():
    guion = _guion()
    copia = copy.deepcopy(guion)
    validar_guion(guion)
    assert guion == copia
