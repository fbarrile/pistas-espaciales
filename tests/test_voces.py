"""Tests del generador de audios. Sin red: ElevenLabs se reemplaza."""

import json
import shutil
import sys
from pathlib import Path

import pytest

from agents.fuentes import ids_del_catalogo
from validador.paquete import advertencias_paquete, validar_paquete
from voces import __main__ as programa
from voces import frases

RAIZ = Path(__file__).resolve().parent.parent
MOTOR = (RAIZ / "juego" / "motor.js").read_text(encoding="utf-8")


@pytest.fixture
def mision(tmp_path, monkeypatch):
    destino = tmp_path / "foto-satelite"
    shutil.copytree(RAIZ / "misiones" / "foto-satelite", destino)
    monkeypatch.setattr(frases, "VOCES", {"lumi": "voz-l", "bip": "voz-b"})
    monkeypatch.setenv("ELEVENLABS_API_KEY", "clave-de-prueba")
    return destino


def _correr(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["voces", *map(str, args)])
    return programa.main()


def test_genera_una_mision_valida_y_no_paga_dos_veces(mision, monkeypatch):
    pedidos = []
    monkeypatch.setattr(programa, "pedir_audio", lambda c, p, t: pedidos.append(t) or b"ID3")
    assert _correr(monkeypatch, mision, "--generar") == 0
    assert validar_paquete(mision, ids_del_catalogo()) == []
    assert not [a for a in advertencias_paquete(mision) if "audio" in a or "voz" in a]
    cuantos = len(pedidos)
    assert cuantos > 10
    assert _correr(monkeypatch, mision, "--generar") == 0
    assert len(pedidos) == cuantos

    # Cambia un texto: se pide solo ese y se borra el audio viejo.
    ruta = mision / "mision.json"
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    datos["llegada"]["cierre"] = "Otro cierre."
    ruta.write_text(json.dumps(datos, ensure_ascii=False), encoding="utf-8")
    assert _correr(monkeypatch, mision, "--generar") == 0
    assert pedidos[cuantos:] == ["Otro cierre."]
    assert len(list((mision / "assets" / "voz").glob("*.mp3"))) == cuantos


def test_sin_generar_no_pide_nada(mision, monkeypatch):
    monkeypatch.setattr(programa, "pedir_audio", lambda *a: pytest.fail("pidió un audio"))
    assert _correr(monkeypatch, mision) == 0


def test_si_el_primero_falla_no_insiste_ni_muestra_la_clave(mision, monkeypatch, capsys):
    pedidos = []

    def falla(clave, personaje, texto):
        pedidos.append(texto)
        raise RuntimeError("ElevenLabs respondió 401: sin permiso")

    monkeypatch.setattr(programa, "pedir_audio", falla)
    assert _correr(monkeypatch, mision, "--generar") == 1
    assert len(pedidos) == 1
    assert "clave-de-prueba" not in capsys.readouterr().out


@pytest.mark.parametrize("texto, dicho", [
    ("Tocá el botón DESPEGAR cuando quieras.", "Tocá el botón despegar cuando quieras."),
    ("El cohete se llama SLS.", "El cohete se llama ese, ele, ese."),
    ("LUNA. Es de noche.", "Luna. Es de noche."),
    ("CRÁTER. La NASA.", "Cráter. La NASA."),
    ("astronauta, ¡vamos!", "Astronauta, ¡vamos!"),
    ("3", "3"),
])
def test_para_la_voz(texto, dicho):
    assert frases.para_la_voz(texto) == dicho


def test_las_frases_del_motor_estan_en_el_motor():
    # Las que llevan un número se arman en el momento: se compara el resto.
    fijas = [t for _, t in frases.frases_del_motor(1) if t not in "321"]
    motor = MOTOR.replace("[nombre]", "astronauta").replace("${orden}", "Tocá un dibujo para empezar.").replace("${pendiente + 1}", "1")
    assert [t for t in fijas if t not in motor] == []
    assert "` Ahora podés hacer la Misión ${i + 2}.`" in MOTOR
