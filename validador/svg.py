"""Revisa que un SVG sea solo un dibujo.

Un SVG puede traer código. El motor lo muestra con <img>, y ahí no se
ejecuta, pero sí se ejecuta si alguien abre la dirección del archivo. Por
eso se acepta solo una lista de etiquetas, sin eventos ni enlaces.

Función pura, sin red.
"""

from __future__ import annotations

import base64
import binascii
import re
from pathlib import Path
from xml.etree import ElementTree

from validador.foto import errores_foto

_ESPACIO_SVG = "http://www.w3.org/2000/svg"
# Si un dibujo necesita otra etiqueta, se agrega acá. Nunca las que
# ejecutan código, enlazan o cambian atributos: script, foreignObject, a,
# style, animate, set.
_ETIQUETAS = {
    f"{{{_ESPACIO_SVG}}}{nombre}"
    for nombre in (
        "svg", "g", "defs", "title", "desc", "path", "rect", "circle", "ellipse",
        "line", "polyline", "polygon", "text", "tspan", "image", "use", "clipPath",
        "mask", "linearGradient", "radialGradient", "stop", "filter", "feGaussianBlur",
    )
}
_DECLARACIONES = ("<!DOCTYPE", "<!ENTITY", "<?XML-STYLESHEET")
_CODIFICACION = re.compile(r"""^\s*<\?xml[^>]*\bencoding\s*=\s*["']([^"']*)""")
_IMAGEN_INCRUSTADA = re.compile(r"data:image/(png|jpeg|webp);base64,")
_URL_EXTERNA = re.compile(r"""url\(\s*["']?(?!["'#\s])""", re.IGNORECASE)


def _sin_espacio(nombre: str) -> str:
    """'{http://...}href' -> 'href'"""
    return nombre.split("}")[-1]


def _errores_foto_incrustada(valor: str) -> list[str]:
    tipo = _IMAGEN_INCRUSTADA.match(valor).group(1)
    try:
        datos = base64.b64decode(valor.split(",", 1)[1])
    except binascii.Error:
        return ["tiene una foto incrustada que no se puede leer"]
    extension = ".jpg" if tipo == "jpeg" else f".{tipo}"
    return [f"la foto incrustada: {error}" for error in errores_foto(datos, extension)]


def errores_svg(archivo: Path) -> list[str]:
    """Lista de errores (vacía = el SVG es solo un dibujo)."""
    try:
        texto = archivo.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        return ["tiene que estar en UTF-8"]
    # El navegador lee el archivo con la codificación que declara. Con otra,
    # podría ver algo distinto de lo que se revisa acá.
    codificacion = _CODIFICACION.match(texto)
    if codificacion and codificacion.group(1).lower() != "utf-8":
        return ["tiene que estar en UTF-8"]
    # Antes de interpretar el XML, para no expandir entidades.
    if any(declaracion in texto.upper() for declaracion in _DECLARACIONES):
        return ["tiene una declaración que no se permite (DOCTYPE, ENTITY o xml-stylesheet)"]
    try:
        raiz = ElementTree.fromstring(texto)
    except ElementTree.ParseError as e:
        return [f"no es un SVG válido ({e})"]

    errores = []
    for nodo in raiz.iter():
        if nodo.tag not in _ETIQUETAS:
            errores.append(f"la etiqueta <{_sin_espacio(nodo.tag)}> no se permite")
        for nombre, valor in nodo.attrib.items():
            nombre = _sin_espacio(nombre).lower()
            if nombre.startswith("on"):
                errores.append(f"el atributo '{nombre}' no se permite")
            elif nombre == "href" and _IMAGEN_INCRUSTADA.match(valor):
                errores.extend(_errores_foto_incrustada(valor))
            elif nombre == "href" and not valor.startswith("#"):
                errores.append("tiene un enlace que sale del archivo")
            elif _URL_EXTERNA.search(valor):
                errores.append(f"el atributo '{nombre}' usa algo de afuera del archivo")
    return errores
