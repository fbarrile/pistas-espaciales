"""Metadatos de las fotos: dónde y con qué se sacaron, nombres, correos.

El sitio publica las fotos tal cual, así que tienen que estar limpias. El
validador solo avisa. Para limpiar una foto, sin perder calidad:

  python -m validador.foto <foto> [<foto> ...]

El crédito del autor va en NOTAS.md. Sin red ni dependencias.
"""

from __future__ import annotations

import argparse
import struct
import sys
from pathlib import Path

_PNG = b"\x89PNG\r\n\x1a\n"
_PNG_METADATOS = (b"eXIf", b"tEXt", b"iTXt", b"zTXt", b"tIME")
_WEBP_METADATOS = (b"EXIF", b"XMP ")


class FotoInvalida(Exception):
    """El archivo no es una foto del tipo que dice su extensión."""


def _limpiar_jpg(datos: bytes) -> tuple[bytes, bytes]:
    if datos[:2] != b"\xff\xd8":
        raise FotoInvalida("no es un JPG")
    salida, exif, i = bytearray(datos[:2]), b"", 2
    while True:
        if datos[i] != 0xFF:
            raise FotoInvalida("el JPG está dañado")
        marca = datos[i + 1]
        if marca == 0xFF:  # relleno
            i += 1
            continue
        if marca == 0xD9:  # fin: lo que sigue no es parte de la foto
            return bytes(salida + datos[i:i + 2]), exif
        fin = i + 2 + struct.unpack(">H", datos[i + 2:i + 4])[0]
        contenido = datos[i + 4:fin]
        if marca == 0xE1 and contenido.startswith(b"Exif\0\0"):
            exif = contenido[6:]
        # De los segmentos de aplicación quedan solo los que cambian cómo
        # se ve la foto: JFIF, perfil de color y Adobe.
        se_queda = (
            marca == 0xE0 and contenido.startswith(b"JFIF\0")
            or marca == 0xE2 and contenido.startswith(b"ICC_PROFILE\0")
            or marca == 0xEE and contenido.startswith(b"Adobe")
            or not (0xE0 <= marca <= 0xEF or marca == 0xFE)
        )
        if marca == 0xDA:  # después vienen los datos de la imagen
            while not (datos[fin] == 0xFF and datos[fin + 1] != 0 and not 0xD0 <= datos[fin + 1] <= 0xD7):
                fin += 1
        if se_queda:
            salida += datos[i:fin]
        i = fin


def _limpiar_png(datos: bytes) -> tuple[bytes, bytes]:
    if not datos.startswith(_PNG):
        raise FotoInvalida("no es un PNG")
    salida, exif, i = bytearray(_PNG), b"", len(_PNG)
    while True:
        largo, tipo = struct.unpack(">I4s", datos[i:i + 8])
        fin = i + 12 + largo
        if fin > len(datos):
            raise FotoInvalida("el PNG está cortado")
        if tipo == b"eXIf":
            exif = datos[i + 8:i + 8 + largo]
        if tipo not in _PNG_METADATOS:
            salida += datos[i:fin]
        if tipo == b"IEND":
            return bytes(salida), exif
        i = fin


def _limpiar_webp(datos: bytes) -> tuple[bytes, bytes]:
    if datos[:4] != b"RIFF" or datos[8:12] != b"WEBP":
        raise FotoInvalida("no es un WebP")
    final = 8 + struct.unpack("<I", datos[4:8])[0]
    if final > len(datos):
        raise FotoInvalida("el WebP está cortado")
    partes, exif, i = bytearray(), b"", 12
    while i < final:
        tipo, largo = struct.unpack("<4sI", datos[i:i + 8])
        fin = i + 8 + largo + largo % 2
        parte = bytearray(datos[i:fin])
        if tipo == b"EXIF":
            exif = bytes(parte[8:])
            exif = exif[6:] if exif.startswith(b"Exif\0\0") else exif
        if tipo == b"VP8X":
            parte[8] &= ~0x0C  # avisos de que hay EXIF y XMP
        if tipo not in _WEBP_METADATOS:
            partes += parte
        i = fin
    return b"RIFF" + struct.pack("<I", 4 + len(partes)) + b"WEBP" + bytes(partes), exif


_LIMPIAR = {".jpg": _limpiar_jpg, ".png": _limpiar_png, ".webp": _limpiar_webp}
EXTENSIONES_FOTO = tuple(_LIMPIAR)


def _esta_girada(exif: bytes) -> bool:
    """La cámara puede guardar la foto acostada y anotar en el EXIF cómo
    girarla. Sin ese dato, se vería mal."""
    try:
        orden = {b"II": "<", b"MM": ">"}[exif[:2]]
        inicio = struct.unpack(orden + "I", exif[4:8])[0]
        cantidad = struct.unpack(orden + "H", exif[inicio:inicio + 2])[0]
        for n in range(cantidad):
            campo = inicio + 2 + n * 12
            etiqueta = struct.unpack(orden + "H", exif[campo:campo + 2])[0]
            if etiqueta == 0x0112:
                return struct.unpack(orden + "H", exif[campo + 8:campo + 10])[0] > 1
    except (KeyError, struct.error):
        pass
    return False


def _limpiar(datos: bytes, extension: str) -> tuple[bytes, bytes]:
    try:
        return _LIMPIAR[extension](datos)
    except (IndexError, struct.error):
        raise FotoInvalida("la foto está cortada") from None


def quitar_metadatos(datos: bytes, extension: str) -> bytes:
    """La misma foto, sin metadatos. No la vuelve a comprimir."""
    limpia, exif = _limpiar(datos, extension)
    if _esta_girada(exif):
        raise FotoInvalida("la foto está girada por sus metadatos: abrila, girala, guardala y probá de nuevo")
    return limpia


def errores_foto(datos: bytes, extension: str) -> list[str]:
    """Lista de errores (vacía = la foto está limpia)."""
    try:
        limpia, _ = _limpiar(datos, extension)
    except FotoInvalida as e:
        return [str(e)]
    return [] if limpia == datos else ["tiene metadatos. Se quitan con: python -m validador.foto <foto>"]


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m validador.foto", description="Quita los metadatos de una foto.")
    parser.add_argument("fotos", type=Path, nargs="+")
    fallas = 0
    for foto in parser.parse_args().fotos:
        try:
            if foto.suffix not in _LIMPIAR:
                raise FotoInvalida(f"no es de un tipo conocido ({', '.join(EXTENSIONES_FOTO)})")
            datos = foto.read_bytes()
            limpia = quitar_metadatos(datos, foto.suffix)
        except (FotoInvalida, OSError) as e:
            print(f"{foto}: {e}", file=sys.stderr)
            fallas += 1
            continue
        if limpia != datos:
            foto.write_bytes(limpia)
        print(f"{foto}: {len(datos) - len(limpia)} bytes de metadatos quitados.")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
