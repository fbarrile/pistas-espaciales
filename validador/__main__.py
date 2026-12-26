"""CLI del validador de forma.

Uso:
  python -m validador <ruta>

<ruta> es un guion guardado (.json) o un paquete de misión (una carpeta
misiones/<id>/). Muestra los errores de forma y sale con código distinto
de 0 si hay alguno. Las advertencias se muestran, pero no son un error.

Función pura, sin red: no llama a ningún modelo ni consume cuota.
"""

import argparse
import json
import sys
from pathlib import Path

from agents.fuentes import ids_del_catalogo
from validador.guion import validar_guion
from validador.paquete import advertencias_paquete, validar_paquete


def validar_json(ruta: Path) -> int:
    """Valida un guion guardado en un .json. Devuelve el código de salida
    (0 sin errores, 1 con errores o si el archivo no se puede leer)."""
    try:
        guion = json.loads(ruta.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"No encontré el archivo: {ruta}")
        return 1
    except json.JSONDecodeError as e:
        print(f"{ruta}: no es un JSON válido ({e})")
        return 1

    errores = validar_guion(guion)
    if errores:
        print(f"{ruta}: el guion no tiene la forma esperada:")
        for error in errores:
            print(f"  - {error}")
        return 1

    print(f"{ruta}: guion válido.")
    return 0


def validar_carpeta(carpeta: Path) -> int:
    """Valida un paquete de misión. Devuelve el código de salida."""
    errores = validar_paquete(carpeta, ids_del_catalogo())
    for advertencia in advertencias_paquete(carpeta):
        print(f"{carpeta}: advertencia: {advertencia}")
    if errores:
        print(f"{carpeta}: el paquete tiene errores:")
        for error in errores:
            print(f"  - {error}")
        return 1

    print(f"{carpeta}: paquete válido.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("ruta", type=Path, help="guion guardado (.json) o carpeta misiones/<id>/")
    args = parser.parse_args()
    ruta = args.ruta

    if ruta.is_dir():
        sys.exit(validar_carpeta(ruta))
    sys.exit(validar_json(ruta))


if __name__ == "__main__":
    main()
