import copy
import json
from types import SimpleNamespace

import pytest

from evals.estilo import interpretar_juicio, juez_estilo_prompt, juzgar_estilo, textos_a_juzgar


def _guion():
    paso = {
        "pista_narrada": "PISTA",
        "opciones": [
            {"texto": "OPTEXT1", "devolucion": "DEVO1"},
            {"texto": "OPTEXT2", "devolucion": "DEVO2"},
            {"texto": "OPTEXT3", "devolucion": "DEVO3"},
        ],
        "indice_correcto": 0,
    }
    return {
        "tarjeta_mision": "TARJETA",
        "pasos": [paso, copy.deepcopy(paso)],
        "resolucion": "RESOLUCION",
        "bitacora": "BITACORA",
    }


class ClienteFalso:
    def __init__(self, respuesta):
        self.llamados = 0
        self.models = SimpleNamespace(generate_content=self._generar)
        self._respuesta = respuesta

    def _generar(self, **kwargs):
        self.llamados += 1
        return SimpleNamespace(text=json.dumps(self._respuesta))


def test_textos_incluye_pistas_y_devoluciones_y_no_bitacora():
    campos = [c for c, _ in textos_a_juzgar(_guion())]
    assert campos[0] == "tarjeta_mision" and campos[-1] == "resolucion"
    assert "paso 2 · opcion 3 · devolucion" in campos
    # tarjeta + resolucion, y por cada paso: 1 pista + 3 devoluciones.
    assert len(campos) == 2 + 2 * (1 + 3)

    prompt = juez_estilo_prompt(_guion())
    for texto in ("TARJETA", "PISTA", "DEVO1", "DEVO3", "RESOLUCION"):
        assert texto in prompt
    # No se narran: la bitacora ni el texto de las opciones.
    assert "BITACORA" not in prompt and "OPTEXT1" not in prompt


def test_textos_saltea_campos_faltantes():
    assert textos_a_juzgar({"pasos": "no es lista"}) == []


def test_interpretar_juicio_vacio_es_aprobado():
    assert interpretar_juicio({"problemas": []}) == []


@pytest.mark.parametrize("respuesta", [[], {}, {"problemas": "x"}, {"problemas": [{"frase": "x"}]}])
def test_interpretar_juicio_forma_invalida(respuesta):
    with pytest.raises(ValueError):
        interpretar_juicio(respuesta)


def test_juzgar_estilo_hace_un_solo_llamado():
    problema = {"campo": "resolucion", "frase": "está perdido", "tipo": "palabra_prohibida", "motivo": "m"}
    cliente = ClienteFalso({"problemas": [problema]})
    assert juzgar_estilo(cliente, _guion()) == [problema]
    assert cliente.llamados == 1
