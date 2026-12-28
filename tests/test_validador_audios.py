"""Tests de los audios de una misión. Sin red."""

import json
import shutil
from pathlib import Path

import pytest

from agents.fuentes import ids_del_catalogo
from validador.audios import FRASE_DESPEGAR, advertencias_audios, frases_de_mision
from validador.paquete import advertencias_paquete, validar_paquete

RAIZ = Path(__file__).resolve().parent.parent
MOTOR = (RAIZ / "juego" / "motor.js").read_text(encoding="utf-8")


@pytest.fixture
def carpeta(tmp_path):
    destino = tmp_path / "foto-satelite"
    shutil.copytree(RAIZ / "misiones" / "foto-satelite", destino)
    (destino / "assets" / "voz").mkdir(exist_ok=True)
    (destino / "assets" / "voz" / "prueba.mp3").write_bytes(b"audio")
    return destino


def _con_audios(carpeta, audios):
    ruta = carpeta / "mision.json"
    mision = json.loads(ruta.read_text(encoding="utf-8"))
    mision["audios"] = audios(mision) if callable(audios) else audios
    ruta.write_text(json.dumps(mision, ensure_ascii=False), encoding="utf-8")
    return mision


def _audio(**cambios):
    return {"personaje": "bip", "texto": "Una frase.", "archivo": "assets/voz/prueba.mp3", **cambios}


def _todos(mision):
    return [_audio(personaje=p, texto=t) for p, t in frases_de_mision(mision)]


def test_mision_con_todos_sus_audios_no_tiene_advertencias(carpeta):
    mision = _con_audios(carpeta, _todos)
    assert validar_paquete(carpeta, ids_del_catalogo()) == []
    assert advertencias_audios(mision) == []
    assert not any("prueba.mp3" in a for a in advertencias_paquete(carpeta))


def test_si_cambia_un_texto_avisa_que_el_audio_quedo_viejo(carpeta):
    mision = _con_audios(carpeta, _todos)
    mision["llegada"]["cierre"] = "Otro cierre."
    avisos = advertencias_audios(mision)
    assert len(avisos) == 2
    assert avisos[0].startswith("audio viejo")
    assert avisos[1] == "frase sin audio (bip): Otro cierre."


def test_una_mision_sin_audios_no_avisa_nada(carpeta):
    assert advertencias_audios(_con_audios(carpeta, [])) == []


@pytest.mark.parametrize("audios, error", [
    ({}, "tiene que ser una lista"),
    (["x"], "no es un objeto"),
    ([_audio(personaje="otro")], "'personaje' tiene que ser uno de"),
    ([_audio(texto=" ")], "'texto' falta"),
    ([_audio(archivo="assets/voz/no-existe.mp3")], "no existe el archivo"),
    ([_audio(archivo="../afuera.mp3")], "ruta relativa dentro del paquete"),
    ([_audio(archivo="https://otro.sitio/a.mp3")], "ruta relativa dentro del paquete"),
    ([_audio(archivo="assets/vista-satelite.svg")], "no es un audio"),
    ([_audio(), _audio()], "repite una frase"),
])
def test_audios_invalidos(carpeta, audios, error):
    _con_audios(carpeta, audios)
    assert any(error in e for e in validar_paquete(carpeta, ids_del_catalogo()))


def test_las_frases_son_las_que_arma_el_motor():
    # Si el motor cambia cómo arma una frase, los audios dejarían de coincidir.
    assert f"${{actual.mision.inicio.nave}} {FRASE_DESPEGAR}`" in MOTOR
    assert "`${figurita.palabra}. ${figurita.dato}`" in MOTOR


def test_las_frases_dicen_astronauta_en_lugar_del_nombre():
    mision = json.loads((RAIZ / "misiones" / "foto-satelite" / "mision.json").read_text(encoding="utf-8"))
    textos = [t for _, t in frases_de_mision(mision)]
    assert not any("[nombre]" in t for t in textos)
    assert any("astronauta" in t for t in textos)
