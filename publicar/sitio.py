"""Arma la carpeta del sitio: el motor y las misiones que se pueden ver.

Sin red. Copia solo lo que está permitido, en lugar de copiar todo y
borrar lo que sobra: un archivo nuevo del repo no se publica por
accidente (ADR 0003, #11).
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from validador.paquete import EXTENSIONES, ID_VALIDO, validar_paquete

EXTENSIONES_MOTOR = (".html", ".css", ".js", ".mp3", ".svg", ".png")

PORTADA = """<!doctype html>
<html lang="es-AR">
<head>
  <meta charset="utf-8">
  <meta http-equiv="refresh" content="0; url=juego/">
  <title>Pistas Espaciales</title>
  <link rel="icon" type="image/svg+xml" href="juego/icono.svg">
</head>
<body><a href="juego/">Abrir Pistas Espaciales</a></body>
</html>
"""

# Cloudflare Pages la muestra, con el código 404, para cualquier dirección que
# no existe. Sin este archivo mostraría la portada con el código 200. Las rutas
# empiezan con / porque la dirección pedida puede estar en cualquier carpeta.
# En /misiones/ se ve sin estilos ni dibujo, por la segunda política de CABECERAS:
# el texto no los nombra.
PAGINA_404 = """<!doctype html>
<html lang="es-AR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Esta página no existe - Pistas Espaciales</title>
  <link rel="icon" type="image/svg+xml" href="/juego/icono.svg">
  <link rel="stylesheet" href="/juego/estilo.css">
</head>
<body>
  <main id="pantalla" class="portada">
    <div class="centro-portada">
      <img class="personaje" src="/juego/icono.svg" alt="">
      <div class="entrada">
        <h1>Esta página no existe</h1>
        <p>Para jugar, tocá IR AL JUEGO.</p>
        <a class="boton verde" href="/juego/">Ir al juego</a>
      </div>
    </div>
  </main>
</body>
</html>
"""


# Cabeceras que aplica Cloudflare Pages. La primera política es la de
# juego/index.html más frame-ancestors, que no funciona en una etiqueta
# <meta>. La segunda se suma a la primera: aunque un SVG con código pase el
# validador, no se ejecuta al abrir su dirección.
CABECERAS = """/*
  Content-Security-Policy: default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; media-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: no-referrer
  Permissions-Policy: camera=(), microphone=(), geolocation=()

/misiones/*
  Content-Security-Policy: sandbox; default-src 'none'; style-src 'unsafe-inline'; img-src data:
"""


class SitioInvalido(Exception):
    """El sitio no se puede armar. El mensaje dice por qué."""


def _rechazar_enlace(ruta: Path) -> None:
    # Un enlace simbólico podría traer un archivo de afuera.
    if ruta.is_symlink():
        raise SitioInvalido(f"{ruta} es un enlace simbólico")


def _copiar(origen: Path, destino: Path, extensiones) -> None:
    _rechazar_enlace(origen)
    for archivo in sorted(origen.rglob("*")):
        relativa = archivo.relative_to(origen)
        _rechazar_enlace(archivo)
        if not archivo.is_file() or any(p.startswith(".") for p in relativa.parts):
            continue
        if archivo.suffix not in extensiones:
            raise SitioInvalido(f"{archivo} no es de un tipo que se publique")
        (destino / relativa).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(archivo, destino / relativa)


def armar_sitio(raiz: Path, salida: Path, ids_catalogo, con_borradores: bool = False) -> list[str]:
    """Arma el sitio en `salida` y devuelve los ids de las misiones incluidas.

    `salida` tiene que estar vacía o no existir: nunca se borra nada.
    """
    if salida.exists() and (not salida.is_dir() or any(salida.iterdir())):
        raise SitioInvalido(f"{salida} ya existe y no está vacía")

    # Primero se revisa todo; recién después se copia.
    indice = json.loads((raiz / "misiones" / "indice.json").read_text(encoding="utf-8"))
    incluidas, entradas = [], []
    for entrada in indice["misiones"]:
        id_mision = entrada["id"]
        if id_mision is not None:
            # El id arma rutas: con "../" se podría leer y escribir afuera.
            if not isinstance(id_mision, str) or not ID_VALIDO.fullmatch(id_mision):
                raise SitioInvalido(f"el índice tiene un id inválido: {id_mision!r}")
            carpeta = raiz / "misiones" / id_mision
            _rechazar_enlace(carpeta)
            errores = validar_paquete(carpeta, ids_catalogo)
            if errores:
                raise SitioInvalido(f"{id_mision}: {'; '.join(errores)}")
            mision = json.loads((carpeta / "mision.json").read_text(encoding="utf-8"))
            if mision["estado"] != "publicada" and not con_borradores:
                id_mision = None  # figura como todavía no lista
        if id_mision is not None:
            if any(e["id"] is None for e in entradas):
                raise SitioInvalido(f"{id_mision}: hay una misión anterior que no está lista, y no se podría destrabar")
            incluidas.append(id_mision)
        entradas.append({"id": id_mision, "titulo": entrada["titulo"], "tipo": entrada["tipo"]})

    _copiar(raiz / "juego", salida / "juego", EXTENSIONES_MOTOR)
    for id_mision in incluidas:
        origen, destino = raiz / "misiones" / id_mision, salida / "misiones" / id_mision
        _copiar(origen / "assets", destino / "assets", EXTENSIONES)
        shutil.copyfile(origen / "mision.json", destino / "mision.json")
    (salida / "misiones").mkdir(exist_ok=True)
    (salida / "misiones" / "indice.json").write_text(
        json.dumps({"formato": indice["formato"], "misiones": entradas}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (salida / "index.html").write_text(PORTADA, encoding="utf-8")
    (salida / "404.html").write_text(PAGINA_404, encoding="utf-8")
    (salida / "_headers").write_text(CABECERAS, encoding="utf-8")
    return incluidas
