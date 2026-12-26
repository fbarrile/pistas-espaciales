"""Catalogo de fuentes para el divulgador cientifico.

En vez de tener el catalogo duplicado a mano en Python, lo armamos
leyendo directamente los .md que son la fuente de verdad del proyecto:

- Doc/fuentes-oficiales-universo.md: lista de fuentes disponibles.
- Doc/catalogo-de-hechos.md: hechos categoricos ya validados.

El parseo es texto plano sobre tablas Markdown (sin dependencias
nuevas) porque estos documentos son chicos y de formato estable.
"""

import re
from pathlib import Path

DOC_DIR = Path(__file__).resolve().parent.parent / "Doc"
FUENTES_OFICIALES_MD = DOC_DIR / "fuentes-oficiales-universo.md"
CATALOGO_DATOS_MD = DOC_DIR / "catalogo-de-hechos.md"

HEADING_DATOS_VALIDADOS = "## Catálogo de datos validados (primer lote)"

NOTA_FINAL = """Nota: cualquier hecho que no aparezca arriba, aunque parezca razonable,
se marca "no_verificable" -- no lo aceptes por conocimiento general."""

_LINK_MARKDOWN = re.compile(r"\[([^\]]+)\]\([^)]+\)")


def _limpiar_markdown(texto: str) -> str:
    """Saca [texto](link) -> texto, para que quede legible en el prompt."""
    return _LINK_MARKDOWN.sub(r"\1", texto).strip()


def _celdas(fila: str) -> list:
    return [c.strip() for c in fila.strip().strip("|").split("|")]


def _extraer_tabla(lineas: list) -> list:
    """Encuentra el primer bloque contiguo de lineas '|...|' y lo
    devuelve como lista de dicts {columna: valor}."""
    filas_tabla = []
    dentro = False
    for linea in lineas:
        if linea.strip().startswith("|"):
            dentro = True
            filas_tabla.append(linea)
        elif dentro:
            break

    if len(filas_tabla) < 2:
        return []

    encabezado = _celdas(filas_tabla[0])
    # filas_tabla[1] es la fila separadora "---|---|..."
    filas = []
    for linea in filas_tabla[2:]:
        valores = [_limpiar_markdown(c) for c in _celdas(linea)]
        filas.append(dict(zip(encabezado, valores)))
    return filas


def _tabla_tras_heading(lineas: list, heading: str) -> list:
    for i, linea in enumerate(lineas):
        if linea.strip() == heading:
            return _extraer_tabla(lineas[i + 1:])
    return _extraer_tabla(lineas)


def _cargar_fuentes_oficiales() -> list:
    texto = FUENTES_OFICIALES_MD.read_text(encoding="utf-8")
    return _extraer_tabla(texto.splitlines())


def _cargar_datos_validados() -> list:
    texto = CATALOGO_DATOS_MD.read_text(encoding="utf-8")
    return _tabla_tras_heading(texto.splitlines(), HEADING_DATOS_VALIDADOS)


def ids_del_catalogo() -> set:
    """Ids de los hechos validados. Los usa el validador de paquete para
    comprobar que un hecho verificado exista en el catálogo."""
    return {d["Id"] for d in _cargar_datos_validados() if d.get("Id")}


def construir_catalogo() -> str:
    """Arma el texto de catalogo que se interpola en el prompt del
    divulgador, combinando la lista de fuentes y los hechos validados
    leidos de Doc/."""
    fuentes = _cargar_fuentes_oficiales()
    datos = _cargar_datos_validados()

    bullets_fuentes = "\n".join(
        f"- {f['Nombre']}: {f['Descripción']}" for f in fuentes
    )
    bullets_datos = "\n".join(
        f"- {d['Tema']} — {d['Dato']}: {d['Valor']} (fuente: {d['Fuente']})"
        for d in datos
    )

    return f"""
Fuentes disponibles para validar (con que tipo de dato consultar cada una):
{bullets_fuentes}

Datos ya cargados en el catalogo (hechos categoricos ya verificados):
{bullets_datos}

{NOTA_FINAL}
"""
