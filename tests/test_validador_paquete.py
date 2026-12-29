"""Tests del validador de paquete. Sin red: arma paquetes en carpetas
temporales y valida también el paquete real de la Misión 1."""

import base64
import json
import shutil
from pathlib import Path

import pytest

from agents.fuentes import _cargar_datos_validados, ids_del_catalogo
from validador.paquete import advertencias_paquete, validar_paquete

# Las fotos más chicas que el validador acepta: solo la estructura.
JPG = b"\xff\xd8\xff\xd9"
FOTOS = {
    ".jpg": JPG,
    ".png": b"\x89PNG\r\n\x1a\n\0\0\0\0IEND\xaeB`\x82",
    ".webp": b"RIFF\x04\0\0\0WEBP",
}

RAIZ = Path(__file__).resolve().parent.parent
MISION_1 = RAIZ / "misiones" / "foto-satelite"
IDS = {"marte-lunas"}
SVG = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">{}</svg>'


def _paso():
    return {
        "vista": "assets/vista.svg",
        "pista_narrada": "Una pista.",
        "opciones": [{"texto": f"opción {i}", "devolucion": f"dato real {i}"} for i in range(3)],
        "indice_correcto": 1,
    }


def _mision():
    return {
        "formato": 1,
        "id": "mision-de-prueba",
        "estado": "borrador",
        "titulo": "Una misión",
        "tipo": "foto",
        "destino": "Un lugar",
        "nave": "Una nave",
        "inicio": {"objetivo": "Hola, [nombre].", "nave": "Vamos en esta nave."},
        "pistas": {"pasos": [_paso(), _paso()]},
        "llegada": {
            "accion": "Tocá la cámara.",
            "imagen": "assets/foto.png",
            "cierre": "Llegamos.",
            "porque_nave": "Por esto vinimos en esta nave.",
            "figurita": {"nombre": "N", "palabra": "P", "dato": "D", "imagen": "assets/figurita.webp"},
        },
        "palabras_nuevas": ["FOTO"],
    }


def _hecho(estado="pendiente", catalogo=None):
    return {"texto": "Un hecho.", "estado": estado, "catalogo": catalogo}


@pytest.fixture
def armar(tmp_path):
    def _armar(mision=None, hechos=None, carpeta="mision-de-prueba"):
        ruta = tmp_path / carpeta
        (ruta / "assets").mkdir(parents=True)
        for nombre in ("vista.svg", "foto.png", "figurita.webp"):
            contenido = SVG.format("").encode() if nombre.endswith(".svg") else FOTOS[Path(nombre).suffix]
            (ruta / "assets" / nombre).write_bytes(contenido)
        (ruta / "mision.json").write_text(json.dumps(mision or _mision()), encoding="utf-8")
        (ruta / "hechos.json").write_text(
            json.dumps([_hecho()] if hechos is None else hechos), encoding="utf-8"
        )
        return ruta

    return _armar


def _errores(ruta):
    return validar_paquete(ruta, IDS)


def test_paquete_valido_no_tiene_errores_ni_advertencias(armar):
    ruta = armar()
    assert _errores(ruta) == []
    assert advertencias_paquete(ruta) == []


def test_validar_no_modifica_el_paquete(armar):
    ruta = armar()
    antes = {p: p.read_bytes() for p in ruta.rglob("*") if p.is_file()}
    _errores(ruta)
    assert {p: p.read_bytes() for p in ruta.rglob("*") if p.is_file()} == antes


@pytest.mark.parametrize("etapa", ["inicio", "pistas", "llegada"])
def test_falta_una_etapa(armar, etapa):
    mision = _mision()
    del mision[etapa]
    assert _errores(armar(mision)) == [f"falta la etapa '{etapa}'"]


@pytest.mark.parametrize("cantidad", [1, 4])
def test_cantidad_de_pasos_invalida(armar, cantidad):
    mision = _mision()
    mision["pistas"]["pasos"] = [_paso() for _ in range(cantidad)]
    assert any("entre 2 y 3" in e for e in _errores(armar(mision)))


def test_usa_las_reglas_de_paso_del_guion(armar):
    mision = _mision()
    mision["pistas"]["pasos"][1]["opciones"].pop()
    assert any("paso 2: 'opciones'" in e for e in _errores(armar(mision)))


def test_falta_la_figurita(armar):
    mision = _mision()
    del mision["llegada"]["figurita"]
    assert _errores(armar(mision)) == ["llegada: falta la figurita"]


@pytest.mark.parametrize("campo", ["nombre", "palabra", "dato", "imagen"])
def test_falta_un_campo_de_la_figurita(armar, campo):
    mision = _mision()
    del mision["llegada"]["figurita"][campo]
    errores = _errores(armar(mision))
    assert len(errores) == 1 and "figurita" in errores[0] and campo in errores[0]


@pytest.mark.parametrize("campo", ["accion", "cierre", "porque_nave", "imagen"])
def test_falta_un_campo_de_la_llegada(armar, campo):
    mision = _mision()
    del mision["llegada"][campo]
    errores = _errores(armar(mision))
    assert len(errores) == 1 and campo in errores[0]


@pytest.mark.parametrize(
    "campo, valor, esperado",
    [
        ("tipo", "paseo", "'tipo'"),
        ("tipo", ["foto"], "'tipo'"),
        ("tipo", "busqueda", "necesita el formato 2"),
        ("estado", "lista", "'estado'"),
        ("formato", 3, "formato desconocido"),
        ("formato", True, "formato desconocido"),
        ("formato", "1", "formato desconocido"),
        ("id", "otra-mision", "no coincide con la carpeta"),
        ("id", "Misión 1", "'id'"),
        ("titulo", " ", "'titulo'"),
        ("palabras_nuevas", [], "'palabras_nuevas'"),
    ],
)
def test_identificacion_invalida(armar, campo, valor, esperado):
    mision = _mision()
    mision[campo] = valor
    errores = _errores(armar(mision))
    assert len(errores) == 1 and esperado in errores[0]


def test_una_busqueda_con_formato_2_es_valida(armar):
    mision = _mision()
    mision.update(tipo="busqueda", formato=2)
    assert _errores(armar(mision)) == []


@pytest.mark.parametrize(
    "ruta_asset, esperado",
    [
        ("../otra/foto.png", "ruta relativa"),
        ("assets/../../foto.png", "ruta relativa"),
        ("/etc/foto.png", "ruta relativa"),
        ("https://ejemplo.com/foto.png", "ruta relativa"),
        ("//ejemplo.com/foto.png", "ruta relativa"),
        ("assets/%2e%2e/foto.png", "ruta relativa"),
        ("assets/no-existe.png", "no existe"),
        ("assets/codigo.js", "tipo permitido"),
        (7, "falta o está vacío"),
    ],
)
def test_asset_invalido(armar, ruta_asset, esperado):
    mision = _mision()
    mision["llegada"]["imagen"] = ruta_asset
    ruta = armar(mision)
    (ruta / "assets" / "codigo.js").write_text("x")
    errores = _errores(ruta)
    assert len(errores) == 1 and esperado in errores[0]


def test_enlace_simbolico_que_sale_del_paquete(armar, tmp_path):
    ruta = armar()
    afuera = tmp_path / "afuera.png"
    afuera.write_bytes(FOTOS[".png"])
    (ruta / "assets" / "foto.png").unlink()
    (ruta / "assets" / "foto.png").symlink_to(afuera)
    errores = _errores(ruta)
    assert len(errores) == 1 and "afuera del paquete" in errores[0]


@pytest.mark.parametrize("nombre", ["mision.json", "hechos.json"])
def test_los_json_no_pueden_ser_enlaces_simbolicos(armar, tmp_path, nombre):
    ruta = armar()
    afuera = tmp_path / nombre
    (ruta / nombre).rename(afuera)
    (ruta / nombre).symlink_to(afuera)
    assert _errores(ruta) == [f"{nombre} es un enlace simbólico"]


@pytest.mark.parametrize(
    "contenido",
    [
        SVG.format('<defs><linearGradient id="a"/></defs><rect fill="url(#a)"/><use href="#a"/>'),
        SVG.format('<image xlink:href="data:image/jpeg;base64,/9j/2Q=="/>'),
        '<?xml version="1.0" encoding="UTF-8"?>' + SVG.format("<!-- nota --><path/>"),
    ],
)
def test_svg_permitido(armar, contenido):
    ruta = armar()
    (ruta / "assets" / "vista.svg").write_text(contenido, encoding="utf-8")
    assert _errores(ruta) == []


@pytest.mark.parametrize(
    "contenido, esperado",
    [
        (SVG.format("<script>alert(1)</script>"), "<script>"),
        (SVG.format("<foreignObject/>"), "<foreignObject>"),
        (SVG.format('<a href="#x"/>'), "<a>"),
        (SVG.format('<set attributeName="href"/>'), "<set>"),
        (SVG.format('<x:script xmlns:x="http://www.w3.org/1999/xhtml"/>'), "<script>"),
        (SVG.format('<image xmlns="http://www.w3.org/1999/xhtml"/>'), "<image>"),
        (SVG.format('<rect onclick="alert(1)"/>'), "'onclick'"),
        (SVG.format('<image href="https://ejemplo.com/a.png"/>'), "enlace"),
        (SVG.format('<image xlink:href="javascript:alert(1)"/>'), "enlace"),
        (SVG.format('<image href="data:image/svg+xml;base64,AAAA"/>'), "enlace"),
        (SVG.format('<rect style="fill:url(https://ejemplo.com/a)"/>'), "'style'"),
        ('<!DOCTYPE svg [<!ENTITY a "b">]>' + SVG.format(""), "declaración"),
        ('<?xml-stylesheet href="a.css"?>' + SVG.format(""), "declaración"),
        ('<?xml version="1.0" encoding="UTF-7"?>' + SVG.format(""), "UTF-8"),
        ("esto no es XML", "SVG válido"),
        ('<html xmlns="http://www.w3.org/1999/xhtml"/>', "<html>"),
    ],
)
def test_svg_con_contenido_no_permitido(armar, contenido, esperado):
    ruta = armar()
    (ruta / "assets" / "vista.svg").write_text(contenido, encoding="utf-8")
    errores = _errores(ruta)
    assert len(errores) == 1
    assert errores[0].startswith("assets/vista.svg: ") and esperado in errores[0]


def test_svg_que_no_es_utf8(armar):
    ruta = armar()
    (ruta / "assets" / "vista.svg").write_bytes(SVG.format("").encode("utf-16"))
    errores = _errores(ruta)
    assert len(errores) == 1 and "UTF-8" in errores[0]


def test_tambien_se_revisa_un_svg_que_la_mision_no_usa(armar):
    # assets/ se publica entera, no solo lo que nombra mision.json.
    ruta = armar()
    (ruta / "assets" / "suelto.svg").write_text(SVG.format("<script/>"))
    errores = _errores(ruta)
    assert len(errores) == 1 and "assets/suelto.svg" in errores[0]


def test_una_foto_con_metadatos_no_es_valida(armar):
    # Aunque mision.json no la use: assets/ se publica entera.
    ruta = armar()
    (ruta / "assets" / "suelta.jpg").write_bytes(b"\xff\xd8\xff\xfe\x00\x06nota\xff\xd9")
    errores = _errores(ruta)
    assert len(errores) == 1 and errores[0].startswith("assets/suelta.jpg: tiene metadatos")


def test_una_foto_incrustada_en_un_svg_tambien_se_revisa(armar):
    ruta = armar()
    foto = base64.b64encode(b"\xff\xd8\xff\xfe\x00\x06nota\xff\xd9").decode()
    (ruta / "assets" / "vista.svg").write_text(SVG.format(f'<image href="data:image/jpeg;base64,{foto}"/>'))
    errores = _errores(ruta)
    assert len(errores) == 1 and "la foto incrustada: tiene metadatos" in errores[0]


def test_vista_de_un_paso_tambien_se_revisa(armar):
    mision = _mision()
    mision["pistas"]["pasos"][0]["vista"] = "assets/no-existe.svg"
    errores = _errores(armar(mision))
    assert len(errores) == 1 and "paso 1: 'vista'" in errores[0]


def test_la_imagen_de_la_nave_es_opcional_pero_se_revisa(armar):
    mision = _mision()
    mision["nave_imagen"] = "assets/no-existe.svg"
    errores = _errores(armar(mision))
    assert len(errores) == 1 and "'nave_imagen'" in errores[0]


def test_las_opciones_con_imagen_son_validas(armar):
    mision = _mision()
    for opcion in mision["pistas"]["pasos"][0]["opciones"]:
        opcion["imagen"] = "assets/vista.svg"
    assert _errores(armar(mision)) == []


def test_si_una_opcion_tiene_imagen_la_tienen_todas(armar):
    mision = _mision()
    mision["pistas"]["pasos"][0]["opciones"][1]["imagen"] = "assets/vista.svg"
    errores = _errores(armar(mision))
    assert len(errores) == 2 and all("'imagen'" in e for e in errores)


def test_una_foto_jpg_es_valida(armar):
    mision = _mision()
    mision["llegada"]["foto_nave"] = "assets/foto.jpg"
    ruta = armar(mision)
    (ruta / "assets" / "foto.jpg").write_bytes(JPG)
    assert _errores(ruta) == []


def test_la_foto_de_la_nave_es_opcional_pero_se_revisa(armar):
    mision = _mision()
    mision["llegada"]["foto_nave"] = "assets/no-existe.webp"
    errores = _errores(armar(mision))
    assert len(errores) == 1 and "'foto_nave'" in errores[0]


def test_asset_sin_usar_es_advertencia_y_no_error(armar):
    ruta = armar()
    (ruta / "assets" / "suelto.png").write_bytes(FOTOS[".png"])
    (ruta / "assets" / ".DS_Store").write_text("x")
    assert _errores(ruta) == []
    assert advertencias_paquete(ruta) == ["assets/suelto.png: ningún campo de mision.json lo usa"]


def test_hecho_verificado_con_id_del_catalogo(armar):
    assert _errores(armar(hechos=[_hecho("verificado", "marte-lunas")])) == []


@pytest.mark.parametrize("id_hecho", ["no-existe", None, ["marte-lunas"]])
def test_hecho_verificado_sin_id_valido(armar, id_hecho):
    errores = _errores(armar(hechos=[_hecho("verificado", id_hecho)]))
    assert len(errores) == 1 and "no está en el catálogo" in errores[0]


def test_publicada_con_hecho_pendiente(armar):
    mision = _mision()
    mision["estado"] = "publicada"
    errores = _errores(armar(mision, [_hecho("verificado", "marte-lunas"), _hecho()]))
    assert len(errores) == 1 and "hecho 2: está pendiente" in errores[0]


def test_publicada_con_todo_verificado(armar):
    mision = _mision()
    mision["estado"] = "publicada"
    assert _errores(armar(mision, [_hecho("verificado", "marte-lunas")])) == []


@pytest.mark.parametrize("hechos", [{"a": 1}, ["texto"], [{"texto": "x", "estado": "quizás", "catalogo": None}]])
def test_hechos_mal_formados(armar, hechos):
    assert len(_errores(armar(hechos=hechos))) == 1


@pytest.mark.parametrize("archivo", ["mision.json", "hechos.json"])
def test_archivo_faltante_o_roto(armar, archivo):
    ruta = armar()
    (ruta / archivo).write_text("{ roto")
    assert any("no es un JSON válido" in e for e in _errores(ruta))
    (ruta / archivo).unlink()
    assert f"falta {archivo}" in _errores(ruta)


@pytest.mark.parametrize("contenido", ["[]", "null", '{"inicio": 1, "pistas": [], "llegada": "x"}'])
def test_mision_con_forma_inesperada_no_rompe(armar, contenido):
    ruta = armar()
    (ruta / "mision.json").write_text(contenido)
    assert _errores(ruta)
    advertencias_paquete(ruta)


def test_ids_del_catalogo_completos_y_sin_repetir():
    ids = [fila["Id"] for fila in _cargar_datos_validados()]
    assert all(ids)
    assert len(ids) == len(set(ids)) == len(ids_del_catalogo())


def test_la_mision_1_real_es_valida():
    assert validar_paquete(MISION_1, ids_del_catalogo()) == []
    assert advertencias_paquete(MISION_1) == []


def test_la_mision_1_no_se_puede_publicar_con_hechos_pendientes(tmp_path):
    copia = tmp_path / "foto-satelite"
    shutil.copytree(MISION_1, copia)
    mision = json.loads((copia / "mision.json").read_text(encoding="utf-8"))
    mision["estado"] = "publicada"
    (copia / "mision.json").write_text(json.dumps(mision), encoding="utf-8")
    # Con todos los hechos aprobados se puede publicar.
    assert validar_paquete(copia, ids_del_catalogo()) == []
    # Alcanza con que uno vuelva a quedar pendiente para que no se pueda.
    hechos = json.loads((copia / "hechos.json").read_text(encoding="utf-8"))
    hechos[0].update(estado="pendiente", catalogo=None)
    (copia / "hechos.json").write_text(json.dumps(hechos), encoding="utf-8")
    assert any("pendiente" in e for e in validar_paquete(copia, ids_del_catalogo()))
