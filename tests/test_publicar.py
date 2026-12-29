"""Tests de la carpeta que se publica en la web. Sin red."""

import json
import re
import shutil
from pathlib import Path

import pytest

from agents.fuentes import ids_del_catalogo
from publicar.sitio import SitioInvalido, armar_sitio
from validador.svg import errores_svg

RAIZ = Path(__file__).resolve().parent.parent
MISION = "foto-satelite"


def _cambiar_estado(ruta, estado):
    mision = json.loads(ruta.read_text(encoding="utf-8"))
    mision["estado"] = estado
    ruta.write_text(json.dumps(mision), encoding="utf-8")


@pytest.fixture
def repo(tmp_path):
    """Copia de lo que se publica, rodeada de archivos que no deben salir."""
    raiz = tmp_path / "repo"
    shutil.copytree(RAIZ / "juego", raiz / "juego")
    shutil.copytree(RAIZ / "misiones", raiz / "misiones")
    # Todas arrancan en borrador, para no depender de cuáles ya se publicaron.
    for ruta in (raiz / "misiones").glob("*/mision.json"):
        _cambiar_estado(ruta, "borrador")
    (raiz / ".env").write_text("CLAVE=secreta")
    (raiz / "juego" / ".env").write_text("CLAVE=secreta")
    (raiz / "misiones" / MISION / "assets" / ".DS_Store").write_text("x")
    for carpeta in ("agents", "evals", "Doc"):
        (raiz / carpeta).mkdir()
        (raiz / carpeta / "privado.md").write_text("privado")
    return raiz


def _publicar_mision(raiz):
    ruta = raiz / "misiones" / MISION
    _cambiar_estado(ruta / "mision.json", "publicada")
    (ruta / "hechos.json").write_text("[]")


def _armar(raiz, **opciones):
    salida = raiz.parent / "sitio"
    return salida, armar_sitio(raiz, salida, ids_del_catalogo(), **opciones)


def _misiones_con_paquete():
    indice = json.loads((RAIZ / "misiones" / "indice.json").read_text(encoding="utf-8"))
    return [m for m in indice["misiones"] if m["id"] is not None]


def _archivos(salida):
    return {a.relative_to(salida).as_posix() for a in salida.rglob("*") if a.is_file()}


def _publicables(carpeta, prefijo):
    """Los archivos del repo que tienen que salir: todos menos los ocultos."""
    return {prefijo + a for a in _archivos(carpeta) if not any(p.startswith(".") for p in a.split("/"))}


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
    # Los borradores salen todos; publicada hay una sola.
    esperadas = [m["id"] for m in _misiones_con_paquete()] if con_borradores else [MISION]
    assert incluidas == esperadas
    motor = _publicables(RAIZ / "juego", "juego/")
    paquetes = {f"misiones/{id_mision}/mision.json" for id_mision in esperadas}.union(*(
        _publicables(RAIZ / "misiones" / id_mision / "assets", f"misiones/{id_mision}/assets/")
        for id_mision in esperadas
    ))
    assert _archivos(salida) == motor | paquetes | {"404.html", "_headers", "index.html", "misiones/indice.json"}


def _cabeceras(salida):
    """{ruta: {cabecera: valor}} del archivo _headers."""
    reglas, actual = {}, None
    for linea in (salida / "_headers").read_text(encoding="utf-8").splitlines():
        if linea.startswith("/"):
            actual = reglas.setdefault(linea, {})
        elif linea:
            nombre, valor = linea.strip().split(": ", 1)
            actual[nombre] = valor
    return reglas


@pytest.mark.parametrize("pagina", ["404.html", "index.html", "juego/index.html"])
def test_las_paginas_enlazan_archivos_que_existen(repo, pagina):
    salida, _ = _armar(repo)
    texto = (salida / pagina).read_text(encoding="utf-8")
    enlaces = re.findall(r'(?:href|src)="([^"]+)"', texto)
    assert any(e.endswith("icono.svg") for e in enlaces)
    for enlace in enlaces:
        # La 404 se muestra en cualquier carpeta: una ruta relativa se rompería.
        assert pagina != "404.html" or enlace.startswith("/")
        base = salida if enlace.startswith("/") else (salida / pagina).parent
        assert (base / enlace.lstrip("/")).exists(), enlace


def test_la_404_cumple_la_politica_del_sitio(repo):
    # La política bloquea el código y los estilos escritos en la página.
    salida, _ = _armar(repo)
    texto = (salida / "404.html").read_text(encoding="utf-8")
    assert "<script" not in texto and "<style" not in texto and "style=" not in texto


def test_el_icono_es_solo_un_dibujo():
    assert errores_svg(RAIZ / "juego" / "icono.svg") == []


def test_las_cabeceras_repiten_la_politica_del_juego(repo):
    # Si cambia una sola, el navegador aplica las dos y algo deja de andar.
    salida, _ = _armar(repo)
    pagina = (RAIZ / "juego" / "index.html").read_text(encoding="utf-8")
    del_juego = re.search(r'Content-Security-Policy" content="([^"]+)"', pagina).group(1)
    todas = _cabeceras(salida)["/*"]
    assert todas["Content-Security-Policy"] == f"{del_juego}; frame-ancestors 'none'"
    assert todas["X-Content-Type-Options"] == "nosniff"


def test_los_archivos_de_las_misiones_no_ejecutan_codigo(repo):
    salida, _ = _armar(repo)
    politica = _cabeceras(salida)["/misiones/*"]["Content-Security-Policy"].split("; ")
    assert "sandbox" in politica and "default-src 'none'" in politica
    assert not any(p.startswith("script-src") for p in politica)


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


def _cambiar_id_en_el_indice(raiz, id_mision):
    ruta = raiz / "misiones" / "indice.json"
    indice = json.loads(ruta.read_text(encoding="utf-8"))
    indice["misiones"][0]["id"] = id_mision
    ruta.write_text(json.dumps(indice), encoding="utf-8")


@pytest.mark.parametrize("id_mision", [f"../../afuera/{MISION}", f"../misiones/{MISION}", f"./{MISION}", "", 7])
def test_un_id_que_no_es_un_nombre_simple_frena_todo(repo, id_mision):
    shutil.copytree(repo / "misiones" / MISION, repo.parent / "afuera" / MISION)
    _cambiar_id_en_el_indice(repo, id_mision)
    antes = _archivos(repo.parent)
    with pytest.raises(SitioInvalido, match="id inválido"):
        _armar(repo, con_borradores=True)
    assert _archivos(repo.parent) == antes


def test_un_id_con_ruta_absoluta_frena_todo(repo):
    _cambiar_id_en_el_indice(repo, str(repo / "misiones" / MISION))
    with pytest.raises(SitioInvalido, match="id inválido"):
        _armar(repo, con_borradores=True)


@pytest.mark.parametrize("ruta", [f"misiones/{MISION}", f"misiones/{MISION}/mision.json", "juego"])
def test_una_ruta_publicada_que_es_enlace_simbolico_frena_todo(repo, ruta):
    afuera = repo.parent / "afuera" / Path(ruta).name
    afuera.parent.mkdir()
    (repo / ruta).rename(afuera)
    (repo / ruta).symlink_to(afuera)
    with pytest.raises(SitioInvalido, match="enlace"):
        _armar(repo, con_borradores=True)


def test_un_svg_con_codigo_frena_todo(repo):
    svg = repo / "misiones" / MISION / "assets" / "bandera-brasil.svg"
    svg.write_text('<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>')
    with pytest.raises(SitioInvalido, match="script"):
        _armar(repo, con_borradores=True)
    assert not (repo.parent / "sitio").exists()


def test_una_mision_despues_de_una_no_lista_frena_todo(repo):
    ruta = repo / "misiones" / "indice.json"
    indice = json.loads(ruta.read_text(encoding="utf-8"))
    indice["misiones"][0]["id"] = None
    ruta.write_text(json.dumps(indice), encoding="utf-8")
    with pytest.raises(SitioInvalido, match="destrabar"):
        _armar(repo, con_borradores=True)
