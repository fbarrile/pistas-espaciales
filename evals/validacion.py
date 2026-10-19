"""Validador de la forma del guion que devuelve el guionista.

Funcion pura, sin red: recibe el dict y devuelve una lista de errores
(vacia = guion valido). La forma sale de agents/prompts.py::GUIONISTA_TEMPLATE.
"""

CAMPOS_TEXTO = ("tarjeta_mision", "resolucion", "bitacora")
CAMPOS_TEXTO_PASO = ("pista_narrada", "mensaje_acierto", "mensaje_error")
MIN_PASOS = 2
MAX_PASOS = 3
MIN_OPCIONES = 2


def _es_texto(valor) -> bool:
    return isinstance(valor, str) and valor.strip() != ""


def _validar_paso(paso, n: int) -> list[str]:
    if not isinstance(paso, dict):
        return [f"paso {n}: no es un objeto"]

    errores = []
    for campo in CAMPOS_TEXTO_PASO:
        if not _es_texto(paso.get(campo)):
            errores.append(f"paso {n}: '{campo}' falta o esta vacio")

    opciones = paso.get("opciones")
    if not isinstance(opciones, list) or len(opciones) < MIN_OPCIONES:
        errores.append(f"paso {n}: 'opciones' debe ser una lista de al menos {MIN_OPCIONES}")
        opciones = None
    elif not all(_es_texto(o) for o in opciones):
        errores.append(f"paso {n}: 'opciones' tiene elementos vacios o que no son texto")

    indice = paso.get("indice_correcto")
    # bool es subclase de int: True no es un indice valido.
    if not isinstance(indice, int) or isinstance(indice, bool):
        errores.append(f"paso {n}: 'indice_correcto' falta o no es un entero (vale {indice!r})")
    elif opciones is not None and not 0 <= indice < len(opciones):
        errores.append(
            f"paso {n}: indice_correcto={indice} fuera de rango ({len(opciones)} opciones)"
        )
    return errores


def validar_guion(guion) -> list[str]:
    if not isinstance(guion, dict):
        return ["el guion no es un objeto JSON"]

    errores = []
    for campo in CAMPOS_TEXTO:
        if not _es_texto(guion.get(campo)):
            errores.append(f"'{campo}' falta o esta vacio")

    hechos = guion.get("hechos_categoricos")
    if not isinstance(hechos, list) or not all(isinstance(h, str) for h in hechos):
        errores.append("'hechos_categoricos' debe ser una lista de textos")

    pasos = guion.get("pasos")
    if not isinstance(pasos, list):
        errores.append("'pasos' falta o no es una lista")
        return errores
    if not MIN_PASOS <= len(pasos) <= MAX_PASOS:
        errores.append(f"'pasos' debe tener entre {MIN_PASOS} y {MAX_PASOS} elementos (tiene {len(pasos)})")

    for n, paso in enumerate(pasos, start=1):
        errores.extend(_validar_paso(paso, n))
    return errores
