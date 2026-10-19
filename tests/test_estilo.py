import json
from types import SimpleNamespace

import pytest

from evals.estilo import interpretar_juicio, juez_estilo_prompt, juzgar_estilo, textos_a_juzgar


def _guion():
    paso = {
        "pista_narrada": "PISTA",
        "opciones": ["OPCION"],
        "indice_correcto": 0,
        "mensaje_acierto": "ACIERTO",
        "mensaje_error": "ERROR",
    }
    return {
        "tarjeta_mision": "TARJETA",
        "pasos": [paso, dict(paso)],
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


def test_textos_incluye_campos_narrados_y_no_bitacora():
    campos = [c for c, _ in textos_a_juzgar(_guion())]
    assert campos[0] == "tarjeta_mision" and campos[-1] == "resolucion"
    assert "paso 2 · mensaje_error" in campos
    assert len(campos) == 2 + 2 * 3

    prompt = juez_estilo_prompt(_guion())
    for texto in ("TARJETA", "PISTA", "ACIERTO", "ERROR", "RESOLUCION"):
        assert texto in prompt
    assert "BITACORA" not in prompt and "OPCION" not in prompt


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
