"""Validador de la forma del guion que devuelve el guionista.

Funcion pura, sin red: recibe el dict y devuelve una lista de errores
(vacia = guion valido). La forma sale de agents/prompts.py::GUIONISTA_TEMPLATE.

Formato del paso (contrato nuevo, ADR 0001 / GLOSSARY): una pista, 3
opciones exactas y un indice_correcto. Cada opcion es un objeto con
'texto' y 'devolucion'. No existe el formato viejo (mensaje_acierto /
mensaje_error en el paso): su lugar lo ocupa la devolucion de cada opcion.
"""

CAMPOS_TEXTO = ("tarjeta_mision", "resolucion", "bitacora")
CAMPOS_TEXTO_OPCION = ("texto", "devolucion")
CAMPOS_VIEJOS_PASO = ("mensaje_acierto", "mensaje_error")
MIN_PASOS = 2
MAX_PASOS = 3
OPCIONES_POR_PASO = 3


def _es_texto(valor) -> bool:
    return isinstance(valor, str) and valor.strip() != ""


def _validar_opcion(opcion, n: int, m: int) -> list[str]:
    if not isinstance(opcion, dict):
        return [f"paso {n}: opcion {m} no es un objeto"]
    errores = []
    for campo in CAMPOS_TEXTO_OPCION:
        if not _es_texto(opcion.get(campo)):
            errores.append(f"paso {n}: opcion {m} '{campo}' falta o esta vacio")
    return errores


def _validar_paso(paso, n: int) -> list[str]:
    if not isinstance(paso, dict):
        return [f"paso {n}: no es un objeto"]

    errores = []
    if not _es_texto(paso.get("pista_narrada")):
        errores.append(f"paso {n}: 'pista_narrada' falta o esta vacio")

    # El formato viejo (un mensaje de acierto o de error por paso) ya no
    # se acepta: la devolucion de cada opcion ocupa ese lugar.
    for campo in CAMPOS_VIEJOS_PASO:
        if campo in paso:
            errores.append(
                f"paso {n}: '{campo}' es del formato viejo; usa la devolucion de cada opcion"
            )

    opciones = paso.get("opciones")
    if not isinstance(opciones, list) or len(opciones) != OPCIONES_POR_PASO:
        errores.append(f"paso {n}: 'opciones' debe ser una lista de exactamente {OPCIONES_POR_PASO}")
        opciones = None
    else:
        for m, opcion in enumerate(opciones, start=1):
            errores.extend(_validar_opcion(opcion, n, m))

    indice = paso.get("indice_correcto")
    # bool es subclase de int: True no es un indice valido.
    if not isinstance(indice, int) or isinstance(indice, bool):
        errores.append(f"paso {n}: 'indice_correcto' falta o no es un entero (vale {indice!r})")
    elif opciones is not None and not 0 <= indice < len(opciones):
        errores.append(
            f"paso {n}: indice_correcto={indice} fuera de rango ({len(opciones)} opciones)"
        )
    return errores


def validar_pasos(pasos) -> list[str]:
    """Reglas de los pasos. Las comparten el guion y el paquete de misión."""
    if not isinstance(pasos, list):
        return ["'pasos' falta o no es una lista"]

    errores = []
    if not MIN_PASOS <= len(pasos) <= MAX_PASOS:
        errores.append(f"'pasos' debe tener entre {MIN_PASOS} y {MAX_PASOS} elementos (tiene {len(pasos)})")
    for n, paso in enumerate(pasos, start=1):
        errores.extend(_validar_paso(paso, n))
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

    errores.extend(validar_pasos(guion.get("pasos")))
    return errores
