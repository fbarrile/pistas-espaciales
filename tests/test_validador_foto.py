"""Tests de la limpieza de metadatos de las fotos. Sin red."""

import struct
import sys

import pytest

from validador.foto import FotoInvalida, errores_foto, main, quitar_metadatos


def _segmento(marca, contenido):
    return bytes([0xFF, marca]) + struct.pack(">H", len(contenido) + 2) + contenido


def _chunk_png(tipo, contenido=b""):
    return struct.pack(">I", len(contenido)) + tipo + contenido + b"crc_"


def _chunk_webp(tipo, contenido):
    return tipo + struct.pack("<I", len(contenido)) + contenido + b"\0" * (len(contenido) % 2)


def _webp(*partes):
    cuerpo = b"WEBP" + b"".join(partes)
    return b"RIFF" + struct.pack("<I", len(cuerpo)) + cuerpo


def _exif(giro):
    return b"MM\0*\0\0\0\x08\0\x01" + struct.pack(">HHIHH", 0x0112, 3, 1, giro, 0) + b"\0\0\0\0"


JFIF = _segmento(0xE0, b"JFIF\0resto")
COLOR = _segmento(0xE2, b"ICC_PROFILE\0perfil")
ADOBE = _segmento(0xEE, b"Adobe\0")
# Datos con un 0xFF escapado y una marca de reinicio, que no son el fin.
IMAGEN = _segmento(0xDB, b"tabla") + _segmento(0xDA, b"x") + b"\x01\xff\x00\x02\xff\xd0\x03"
FIN = b"\xff\xd9"
JPG = b"\xff\xd8" + JFIF + COLOR + ADOBE + IMAGEN + FIN
PNG = b"\x89PNG\r\n\x1a\n" + _chunk_png(b"IHDR", b"x") + _chunk_png(b"IDAT", b"y") + _chunk_png(b"IEND")
WEBP = _webp(_chunk_webp(b"VP8X", b"\x10" + b"\0" * 9), _chunk_webp(b"VP8 ", b"foto!"))

SUCIAS = {
    "exif": (".jpg", JPG.replace(JFIF, JFIF + _segmento(0xE1, b"Exif\0\0" + _exif(1))), JPG),
    "xmp": (".jpg", JPG.replace(JFIF, JFIF + _segmento(0xE1, b"http://ns.adobe.com/xap/1.0/\0")), JPG),
    "iptc": (".jpg", JPG.replace(JFIF, JFIF + _segmento(0xED, b"Photoshop 3.0\0")), JPG),
    "comentario": (".jpg", JPG.replace(JFIF, JFIF + _segmento(0xFE, b"nota")), JPG),
    "entre barridos": (".jpg", JPG[:-2] + _segmento(0xFE, b"nota") + IMAGEN + FIN, JPG[:-2] + IMAGEN + FIN),
    "despues del fin": (".jpg", JPG + b"un video", JPG),
    "png texto": (".png", PNG.replace(_chunk_png(b"IDAT", b"y"), _chunk_png(b"tEXt", b"nota") + _chunk_png(b"IDAT", b"y")), PNG),
    "png exif": (".png", PNG.replace(_chunk_png(b"IDAT", b"y"), _chunk_png(b"eXIf", _exif(1)) + _chunk_png(b"IDAT", b"y")), PNG),
    "webp": (
        ".webp",
        _webp(
            _chunk_webp(b"VP8X", b"\x1c" + b"\0" * 9), _chunk_webp(b"VP8 ", b"foto!"),
            _chunk_webp(b"EXIF", _exif(1)), _chunk_webp(b"XMP ", b"nota"),
        ),
        WEBP,
    ),
}


@pytest.mark.parametrize("extension, foto", [(".jpg", JPG), (".png", PNG), (".webp", WEBP)])
def test_una_foto_limpia_no_cambia(extension, foto):
    assert errores_foto(foto, extension) == []
    assert quitar_metadatos(foto, extension) == foto


@pytest.mark.parametrize("extension, sucia, limpia", SUCIAS.values(), ids=SUCIAS.keys())
def test_detecta_y_quita_los_metadatos(extension, sucia, limpia):
    assert "tiene metadatos" in errores_foto(sucia, extension)[0]
    assert quitar_metadatos(sucia, extension) == limpia


@pytest.mark.parametrize("extension, foto", [(".jpg", JPG), (".png", PNG), (".webp", WEBP)])
def test_una_foto_cortada_o_de_otro_tipo_es_un_error(extension, foto):
    for largo in range(len(foto)):
        assert errores_foto(foto[:largo], extension)
    assert errores_foto(b"<script>alert(1)</script>", extension)


def test_no_limpia_una_foto_girada_por_sus_metadatos():
    girada = JPG.replace(JFIF, JFIF + _segmento(0xE1, b"Exif\0\0" + _exif(6)))
    with pytest.raises(FotoInvalida, match="girada"):
        quitar_metadatos(girada, ".jpg")
    assert "tiene metadatos" in errores_foto(girada, ".jpg")[0]


def test_el_comando_limpia_las_buenas_y_no_toca_las_malas(tmp_path, monkeypatch, capsys):
    buena, mala = tmp_path / "buena.jpg", tmp_path / "mala.jpg"
    buena.write_bytes(SUCIAS["exif"][1])
    mala.write_bytes(b"no es una foto")
    monkeypatch.setattr(sys, "argv", ["foto", str(mala), str(buena)])
    assert main() == 1
    assert buena.read_bytes() == JPG
    assert mala.read_bytes() == b"no es una foto"
    assert "mala.jpg: no es un JPG" in capsys.readouterr().err
