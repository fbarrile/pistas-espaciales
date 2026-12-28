"""Tests de la carpeta que se publica en la web. Sin red."""

import json
import shutil
from pathlib import Path

import pytest

from agents.fuentes import ids_del_catalogo
from publicar.sitio import SitioInvalido, armar_sitio

RAIZ = Path(__file__).resolve().parent.parent
MISION = "foto-satelite"


@pytest.fixture
def repo(tmp_path):
    """Copia de lo que se publica, rodeada de archivos que no deben salir."""
    raiz = tmp_path / "repo"
    shutil.copytree(RAIZ / "juego", raiz / "juego")
    shutil.copytree(RAIZ / "misiones", raiz / "misiones")
    (raiz / ".env").write_text("CLAVE=secreta")
    (raiz / "juego" / ".env").write_text("CLAVE=secreta")
    (raiz / "misiones" / MISION / "assets" / ".DS_Store").write_text("x")
    for carpeta in ("agents", "evals", "Doc"):
        (raiz / carpeta).mkdir()
        (raiz / carpeta / "privado.md").write_text("privado")
    return raiz


def _publicar_mision(raiz):
    ruta = raiz / "misiones" / MISION
    mision = json.loads((ruta / "mision.json").read_text(encoding="utf-8"))
    mision["estado"] = "publicada"
    (ruta / "mision.json").write_text(json.dumps(mision), encoding="utf-8")
    (ruta / "hechos.json").write_text("[]")


def _armar(raiz, **opciones):
    salida = raiz.parent / "sitio"
    return salida, armar_sitio(raiz, salida, ids_del_catalogo(), **opciones)


def _archivos(salida):
    return {a.relative_to(salida).as_posix() for a in salida.rglob("*") if a.is_file()}


def test_un_borrador_no_se_publica_y_figura_como_no_listo(repo):
    salida, incluidas = _armar(repo)
    assert incluidas == []
    assert not (salida / "misiones" / MISION).exists()
    indice = json.loads((salida / "misiones" / "indice.json").read_text(encoding="utf-8"))
    assert len(indice["misiones"]) == 5
    assert all(m["id"] is None for m in indice["misiones"])


@pytest.mark.parametrize("con_borradores", [False, True])
def test_solo_sale_lo_permitido(repo, con_borradores):
    if not con_borradores:
        _publicar_mision(repo)
    salida, incluidas = _armar(repo, con_borradores=con_borradores)
    assert incluidas == [MISION]
    motor = {f"juego/{a.name}" for a in (RAIZ / "juego").iterdir() if not a.name.startswith(".")}
    assets = {
        f"misiones/{MISION}/assets/{a.name}"
        for a in (RAIZ / "misiones" / MISION / "assets").iterdir() if not a.name.startswith(".")
    }
    assert _archivos(salida) == motor | assets | {
        "index.html", "misiones/indice.json", f"misiones/{MISION}/mision.json",
    }


def test_no_pisa_una_carpeta_con_archivos(repo):
    salida = repo.parent / "sitio"
    salida.mkdir()
    (salida / "algo.txt").write_text("x")
    with pytest.raises(SitioInvalido, match="no está vacía"):
        _armar(repo)
    assert (salida / "algo.txt").read_text() == "x"


def test_un_paquete_invalido_frena_todo(repo):
    (repo / "misiones" / MISION / "hechos.json").unlink()
    with pytest.raises(SitioInvalido, match="hechos.json"):
        salida, _ = _armar(repo)
    assert not (repo.parent / "sitio").exists()


def test_un_enlace_simbolico_frena_todo(repo):
    (repo / "juego" / "trampa.js").symlink_to(repo / ".env")
    with pytest.raises(SitioInvalido, match="enlace"):
        _armar(repo)


def test_una_mision_despues_de_una_no_lista_frena_todo(repo):
    ruta = repo / "misiones" / "indice.json"
    indice = json.loads(ruta.read_text(encoding="utf-8"))
    indice["misiones"].reverse()
    ruta.write_text(json.dumps(indice), encoding="utf-8")
    with pytest.raises(SitioInvalido, match="destrabar"):
        _armar(repo, con_borradores=True)
