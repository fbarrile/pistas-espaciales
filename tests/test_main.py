import pytest

import main


def _opciones():
    return [{"texto": f"opcion {i}", "devolucion": f"dato real {i}"} for i in range(3)]


def _paso(**cambios):
    paso = {
        "pista_narrada": "Bip ve algo brillante.",
        "opciones": _opciones(),
        "indice_correcto": 1,
    }
    paso.update(cambios)
    return paso


def _guion(primer_paso):
    return {
        "tarjeta_mision": "Hoy buscamos un satelite.",
        "pasos": [primer_paso, _paso()],
        "resolucion": "Lo encontramos.",
        "bitacora": "Un dato curioso.",
        "hechos_categoricos": ["Un satelite da vueltas alrededor de un planeta"],
    }


def _no_deberia_llamarse(*args, **kwargs):
    raise AssertionError("no deberia llamarse con un guion invalido")


def _correr_main(monkeypatch, guion):
    monkeypatch.setenv("GEMINI_API_KEY", "key-de-prueba")
    monkeypatch.setattr(main, "crear_cliente", lambda api_key: object())
    monkeypatch.setattr(main, "generar_guion", lambda client, idea: guion)
    monkeypatch.setattr(main, "jugar_pasos", _no_deberia_llamarse)
    monkeypatch.setattr(main, "generar_veredictos", _no_deberia_llamarse)
    monkeypatch.setattr("builtins.input", lambda prompt="": "satelite")
    with pytest.raises(SystemExit):
        main.main()


PASO_VIEJO = {
    "pista_narrada": "Bip ve algo brillante.",
    "opciones": ["A", "B", "C"],
    "indice_correcto": 1,
    "mensaje_acierto": "¡Muy bien!",
    "mensaje_error": "Mirá de nuevo con calma.",
}


@pytest.mark.parametrize(
    "primer_paso",
    [
        pytest.param(PASO_VIEJO, id="formato_viejo"),
        pytest.param(_paso(indice_correcto="1"), id="indice_correcto_invalido"),
        pytest.param(_paso(opciones=[]), id="opciones_vacias"),
    ],
)
def test_guion_invalido_muestra_errores_y_no_se_recorre(monkeypatch, capsys, primer_paso):
    _correr_main(monkeypatch, _guion(primer_paso))
    salida = capsys.readouterr().out
    assert "El guion no tiene la forma esperada" in salida
    assert "paso 1" in salida
