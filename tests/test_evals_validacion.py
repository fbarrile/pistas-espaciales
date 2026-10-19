import copy

import pytest

from evals.validacion import validar_guion


def _opciones(cantidad=3):
    return [{"texto": f"opcion {i}", "devolucion": f"dato real {i}"} for i in range(cantidad)]


def _paso(**cambios):
    paso = {
        "pista_narrada": "Bip ve algo brillante.",
        "opciones": _opciones(),
        "indice_correcto": 1,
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


@pytest.mark.parametrize("cantidad", [2, 4])
def test_opciones_distinto_de_3(cantidad):
    paso = _paso(opciones=_opciones(cantidad), indice_correcto=0)
    errores = validar_guion(_guion(pasos=[paso, _paso()]))
    assert any("paso 1" in e and "exactamente 3" in e for e in errores)


def test_opcion_sin_devolucion():
    opciones = _opciones()
    opciones[1]["devolucion"] = "  "
    errores = validar_guion(_guion(pasos=[_paso(opciones=opciones), _paso()]))
    assert any("paso 1" in e and "opcion 2" in e and "devolucion" in e for e in errores)


def test_opcion_sin_texto():
    opciones = _opciones()
    del opciones[0]["texto"]
    errores = validar_guion(_guion(pasos=[_paso(opciones=opciones), _paso()]))
    assert any("paso 1" in e and "opcion 1" in e and "texto" in e for e in errores)


def test_opcion_que_no_es_objeto():
    opciones = _opciones()
    opciones[2] = "opcion vieja como texto suelto"
    errores = validar_guion(_guion(pasos=[_paso(opciones=opciones), _paso()]))
    assert any("paso 1" in e and "opcion 3" in e for e in errores)


@pytest.mark.parametrize("campo_viejo", ["mensaje_acierto", "mensaje_error"])
def test_formato_viejo_es_rechazado(campo_viejo):
    paso = _paso()
    paso[campo_viejo] = "texto del formato viejo"
    errores = validar_guion(_guion(pasos=[paso, _paso()]))
    assert any("paso 1" in e and campo_viejo in e for e in errores)


def test_paso_entero_en_formato_viejo_es_rechazado():
    viejo = {
        "pista_narrada": "Bip ve algo brillante.",
        "opciones": ["A", "B", "C"],
        "indice_correcto": 1,
        "mensaje_acierto": "¡Muy bien!",
        "mensaje_error": "Mirá de nuevo con calma.",
    }
    assert validar_guion(_guion(pasos=[viejo, _paso()])) != []


@pytest.mark.parametrize("indice", ["1", 1.0, None, True])
def test_indice_correcto_de_tipo_invalido(indice):
    errores = validar_guion(_guion(pasos=[_paso(indice_correcto=indice), _paso()]))
    assert any("paso 1" in e and "indice_correcto" in e for e in errores)


def test_falta_indice_correcto():
    paso = _paso()
    del paso["indice_correcto"]
    assert validar_guion(_guion(pasos=[paso, _paso()])) != []


def test_no_muta_el_guion():
    guion = _guion()
    copia = copy.deepcopy(guion)
    validar_guion(guion)
    assert guion == copia
