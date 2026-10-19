import json
from unittest.mock import MagicMock

import pytest

from agents.client import pedir_json


def _cliente_falso(texto_respuesta: str) -> MagicMock:
    cliente = MagicMock()
    cliente.models.generate_content.return_value = MagicMock(text=texto_respuesta)
    return cliente


def test_pedir_json_parsea_la_respuesta():
    cliente = _cliente_falso(json.dumps({"tarjeta_mision": "hola"}))
    resultado = pedir_json(cliente, "cualquier prompt")
    assert resultado == {"tarjeta_mision": "hola"}


def test_pedir_json_json_invalido_propaga_error():
    cliente = _cliente_falso("esto no es json")
    with pytest.raises(json.JSONDecodeError):
        pedir_json(cliente, "cualquier prompt")
