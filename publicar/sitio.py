"""Arma la carpeta del sitio: el motor y las misiones que se pueden ver.

Sin red. Copia solo lo que está permitido, en lugar de copiar todo y
borrar lo que sobra: un archivo nuevo del repo no se publica por
accidente (ADR 0003, #11).
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from validador.paquete import EXTENSIONES, validar_paquete

EXTENSIONES_MOTOR = (".html", ".css", ".js")

PORTADA = """<!doctype html>
<html lang="es-AR">
<head>
  <meta charset="utf-8">
  <meta http-equiv="refresh" content="0; url=juego/">
  <title>Pistas Espaciales</title>
</head>
<body><a href="juego/">Abrir Pistas Espaciales</a></body>
</html>
"""


class SitioInvalido(Exception):
    """El sitio no se puede armar. El mensaje dice por qué."""


def _copiar(origen: Path, destino: Path, extensiones) -> None:
    for archivo in sorted(origen.rglob("*")):
        relativa = archivo.relative_to(origen)
        # Un enlace simbólico podría traer un archivo de afuera.
        if archivo.is_symlink():
            raise SitioInvalido(f"{archivo} es un enlace simbólico")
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
            carpeta = raiz / "misiones" / id_mision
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
    return incluidas
