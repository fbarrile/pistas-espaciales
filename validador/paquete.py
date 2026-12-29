"""Validador del paquete de misión: una carpeta misiones/<id>/ (ADR 0002).

Sin red: lee la carpeta y devuelve una lista de errores (vacía = paquete
válido). No modifica nada. Las reglas de los pasos son las mismas del
guion y viven en validador/guion.py.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from validador.audios import EXTENSIONES_AUDIO, PERSONAJES, advertencias_audios
from validador.foto import EXTENSIONES_FOTO, errores_foto
from validador.guion import _es_texto, validar_pasos
from validador.svg import errores_svg

FORMATOS_CONOCIDOS = (1, 2)
ESTADOS = ("borrador", "publicada")
TIPOS = ("foto", "entrega", "rescate", "reparacion", "busqueda")
# Un motor que solo conoce el formato 1 no puede reproducir estos tipos.
TIPOS_DESDE_FORMATO_2 = ("busqueda",)
ESTADOS_HECHO = ("pendiente", "verificado")
EXTENSIONES = (".svg", ".png", ".jpg", ".webp", ".mp3", ".ogg")

ID_VALIDO = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
# Una ruta de asset es relativa y simple. Estos caracteres solo aparecen
# en una URL, en una ruta de Windows o en una ruta codificada.
_CARACTERES_PROHIBIDOS = (":", "\\", "?", "#", "%")


def _objeto(valor) -> dict:
    return valor if isinstance(valor, dict) else {}


def _leer_json(ruta: Path):
    """Devuelve (contenido, errores)."""
    # Un enlace simbólico podría traer un archivo de afuera del paquete.
    if ruta.is_symlink():
        return None, [f"{ruta.name} es un enlace simbólico"]
    try:
        return json.loads(ruta.read_text(encoding="utf-8")), []
    except FileNotFoundError:
        return None, [f"falta {ruta.name}"]
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        return None, [f"{ruta.name} no es un JSON válido ({e})"]


def _faltan_textos(objeto: dict, campos, donde: str) -> list[str]:
    return [
        f"{donde}: '{campo}' falta o está vacío"
        for campo in campos
        if not _es_texto(objeto.get(campo))
    ]


def _assets_de(mision: dict) -> list[tuple[str, object, bool]]:
    """Todas las referencias a assets: (dónde, ruta, si es obligatoria)."""
    inicio = _objeto(mision.get("inicio"))
    llegada = _objeto(mision.get("llegada"))
    figurita = _objeto(llegada.get("figurita"))
    pasos = _objeto(mision.get("pistas")).get("pasos")

    assets = [
        ("misión: 'nave_imagen'", mision.get("nave_imagen"), False),
        ("inicio: 'vista'", inicio.get("vista"), False),
    ]
    for n, paso in enumerate(pasos if isinstance(pasos, list) else [], start=1):
        assets.append((f"paso {n}: 'vista'", _objeto(paso).get("vista"), False))
        opciones = _objeto(paso).get("opciones")
        opciones = opciones if isinstance(opciones, list) else []
        # Todas las opciones de un paso tienen imagen, o ninguna: si solo
        # una la tiene, se distingue de las demás y adelanta la respuesta.
        con_imagen = any(_objeto(o).get("imagen") is not None for o in opciones)
        for m, opcion in enumerate(opciones, start=1):
            assets.append((f"paso {n}, opción {m}: 'imagen'", _objeto(opcion).get("imagen"), con_imagen))
    assets.append(("llegada: 'vista'", llegada.get("vista"), False))
    assets.append(("llegada: 'foto_nave'", llegada.get("foto_nave"), False))
    assets.append(("llegada: 'imagen'", llegada.get("imagen"), True))
    assets.append(("figurita: 'imagen'", figurita.get("imagen"), True))
    return assets


def _validar_asset(carpeta: Path, donde: str, ruta) -> list[str]:
    if not _es_texto(ruta):
        return [f"{donde} falta o está vacío"]
    if (
        ruta.startswith("/")
        or ".." in ruta.split("/")
        or any(c in ruta for c in _CARACTERES_PROHIBIDOS)
    ):
        return [f"{donde}: '{ruta}' tiene que ser una ruta relativa dentro del paquete"]
    if not ruta.endswith(EXTENSIONES):
        return [f"{donde}: '{ruta}' no es de un tipo permitido ({', '.join(EXTENSIONES)})"]

    archivo = (carpeta / ruta).resolve()
    if not archivo.is_file():
        return [f"{donde}: no existe el archivo '{ruta}'"]
    # Un enlace simbólico puede apuntar afuera aunque la ruta sea relativa.
    if carpeta.resolve() not in archivo.parents:
        return [f"{donde}: '{ruta}' apunta afuera del paquete"]
    return []


def _validar_audios(carpeta: Path, audios) -> list[str]:
    if audios is None:
        return []
    if not isinstance(audios, list):
        return ["'audios' tiene que ser una lista"]

    errores, vistos = [], set()
    for n, audio in enumerate(audios, start=1):
        donde = f"audio {n}"
        if not isinstance(audio, dict):
            errores.append(f"{donde}: no es un objeto")
            continue
        personaje, texto, archivo = (audio.get(c) for c in ("personaje", "texto", "archivo"))
        if personaje not in PERSONAJES:
            errores.append(f"{donde}: 'personaje' tiene que ser uno de {PERSONAJES} (vale {personaje!r})")
        errores.extend(_faltan_textos(audio, ("texto",), donde))
        errores_archivo = _validar_asset(carpeta, f"{donde}: 'archivo'", archivo)
        if not errores_archivo and not archivo.endswith(EXTENSIONES_AUDIO):
            errores_archivo = [f"{donde}: '{archivo}' no es un audio ({', '.join(EXTENSIONES_AUDIO)})"]
        errores.extend(errores_archivo)
        if isinstance(personaje, str) and isinstance(texto, str):
            if (personaje, texto) in vistos:
                errores.append(f"{donde}: repite una frase que ya tiene audio")
            vistos.add((personaje, texto))
    return errores


def _errores_imagen(archivo: Path) -> list[str]:
    extension = archivo.suffix.lower()
    if extension == ".svg":
        return errores_svg(archivo)
    if extension in EXTENSIONES_FOTO:
        return errores_foto(archivo.read_bytes(), extension)
    return []


def _validar_imagenes(carpeta: Path) -> list[str]:
    """Revisa todos los dibujos y fotos del paquete, los use o no
    mision.json: la carpeta assets/ se publica entera."""
    return [
        f"{archivo.relative_to(carpeta).as_posix()}: {error}"
        for archivo in sorted(carpeta.rglob("*"))
        if archivo.is_file() and not archivo.name.startswith(".")
        for error in _errores_imagen(archivo)
    ]


def _validar_mision(mision, carpeta: Path) -> list[str]:
    if not isinstance(mision, dict):
        return ["mision.json no es un objeto JSON"]

    errores = []
    formato = mision.get("formato")
    # bool es subclase de int: True no es un formato válido.
    if isinstance(formato, bool) or not isinstance(formato, int) or formato not in FORMATOS_CONOCIDOS:
        errores.append(f"formato desconocido: {formato!r}")

    id_mision = mision.get("id")
    if not isinstance(id_mision, str) or not ID_VALIDO.fullmatch(id_mision):
        errores.append(f"'id' tiene que usar solo minúsculas sin tilde, números y guiones (vale {id_mision!r})")
    elif id_mision != carpeta.resolve().name:
        errores.append(f"el id '{id_mision}' no coincide con la carpeta '{carpeta.resolve().name}'")

    if mision.get("estado") not in ESTADOS:
        errores.append(f"'estado' tiene que ser uno de {ESTADOS} (vale {mision.get('estado')!r})")
    if mision.get("tipo") not in TIPOS:
        errores.append(f"'tipo' tiene que ser uno de {TIPOS} (vale {mision.get('tipo')!r})")
    elif mision["tipo"] in TIPOS_DESDE_FORMATO_2 and formato == 1:
        errores.append(f"el tipo '{mision['tipo']}' necesita el formato 2")
    errores.extend(_faltan_textos(mision, ("titulo", "destino", "nave"), "misión"))

    for etapa in ("inicio", "pistas", "llegada"):
        if not isinstance(mision.get(etapa), dict):
            errores.append(f"falta la etapa '{etapa}'")

    if isinstance(mision.get("inicio"), dict):
        errores.extend(_faltan_textos(mision["inicio"], ("objetivo", "nave"), "inicio"))
    if isinstance(mision.get("pistas"), dict):
        errores.extend(validar_pasos(mision["pistas"].get("pasos")))
    if isinstance(mision.get("llegada"), dict):
        llegada = mision["llegada"]
        errores.extend(_faltan_textos(llegada, ("accion", "cierre", "porque_nave"), "llegada"))
        if not isinstance(llegada.get("figurita"), dict):
            errores.append("llegada: falta la figurita")
        else:
            errores.extend(_faltan_textos(llegada["figurita"], ("nombre", "palabra", "dato"), "figurita"))

    palabras = mision.get("palabras_nuevas")
    if not isinstance(palabras, list) or not palabras or not all(_es_texto(p) for p in palabras):
        errores.append("'palabras_nuevas' tiene que ser una lista de textos con al menos uno")

    for donde, ruta, obligatoria in _assets_de(mision):
        # Si falta la etapa o la figurita, ese error ya está en la lista.
        contenedor_falta = (
            donde.startswith("llegada") and not isinstance(mision.get("llegada"), dict)
            or donde.startswith("figurita") and not isinstance(_objeto(mision.get("llegada")).get("figurita"), dict)
        )
        if ruta is None and (not obligatoria or contenedor_falta):
            continue
        errores.extend(_validar_asset(carpeta, donde, ruta))
    errores.extend(_validar_audios(carpeta, mision.get("audios")))
    return errores


def _validar_hechos(hechos, publicada: bool, ids_catalogo) -> list[str]:
    if not isinstance(hechos, list):
        return ["hechos.json no es una lista"]

    errores = []
    for n, hecho in enumerate(hechos, start=1):
        if not isinstance(hecho, dict):
            errores.append(f"hecho {n}: no es un objeto")
            continue
        errores.extend(_faltan_textos(hecho, ("texto",), f"hecho {n}"))
        estado = hecho.get("estado")
        if estado not in ESTADOS_HECHO:
            errores.append(f"hecho {n}: 'estado' tiene que ser uno de {ESTADOS_HECHO} (vale {estado!r})")
        if "catalogo" not in hecho:
            errores.append(f"hecho {n}: falta 'catalogo' (null si está pendiente)")
        elif estado == "verificado":
            id_hecho = hecho["catalogo"]
            if not isinstance(id_hecho, str) or id_hecho not in ids_catalogo:
                errores.append(f"hecho {n}: está verificado, pero el Id {id_hecho!r} no está en el catálogo")
        if publicada and estado == "pendiente":
            errores.append(f"hecho {n}: está pendiente, y un paquete publicado no puede tener hechos pendientes")
    return errores


def validar_paquete(carpeta: Path, ids_catalogo) -> list[str]:
    """Errores del paquete. `ids_catalogo` son los Ids que existen en
    Doc/catalogo-de-hechos.md (ver agents/fuentes.py::ids_del_catalogo)."""
    mision, errores = _leer_json(carpeta / "mision.json")
    if not errores:
        errores.extend(_validar_mision(mision, carpeta))

    hechos, errores_hechos = _leer_json(carpeta / "hechos.json")
    errores.extend(errores_hechos)
    if not errores_hechos:
        publicada = _objeto(mision).get("estado") == "publicada"
        errores.extend(_validar_hechos(hechos, publicada, ids_catalogo))
    errores.extend(_validar_imagenes(carpeta))
    return errores


def advertencias_paquete(carpeta: Path) -> list[str]:
    """Archivos de assets/ que mision.json no usa, audios viejos y frases
    sin audio, de un paquete válido. No lo invalidan."""
    mision, _ = _leer_json(carpeta / "mision.json")
    audios = _objeto(mision).get("audios") or []
    usados = {
        (carpeta / ruta).resolve()
        for _, ruta, _ in _assets_de(_objeto(mision))
        if _es_texto(ruta)
    } | {(carpeta / audio["archivo"]).resolve() for audio in audios}
    return advertencias_audios(_objeto(mision)) + [
        f"{archivo.relative_to(carpeta).as_posix()}: ningún campo de mision.json lo usa"
        for archivo in sorted((carpeta / "assets").rglob("*"))
        if archivo.is_file() and not archivo.name.startswith(".") and archivo.resolve() not in usados
    ]
