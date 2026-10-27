"""CLI del validador de forma.

Uso:
  python -m validador <ruta>

Hoy <ruta> es un guion guardado (.json): muestra los errores de forma y
sale con código distinto de 0 si hay alguno. Cuando exista el validador
de paquete (#3), <ruta> va a poder ser una carpeta misiones/<id>/.

Función pura, sin red: no llama a ningún modelo ni consume cuota.
"""

import argparse
import json
import sys
from pathlib import Path

from validador.guion import validar_guion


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


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("ruta", type=Path, help="guion guardado (.json)")
    args = parser.parse_args()
    ruta = args.ruta

    # El validador de paquete llega con el #3; por ahora una carpeta no se
    # puede validar todavía. Sale con error a propósito: un paquete sin
    # validar no tiene que pasar el CI.
    if ruta.is_dir():
        print(
            f"{ruta}: el validador de paquete todavía no existe (#3). "
            "Por ahora el validador solo toma un guion guardado (.json)."
        )
        sys.exit(1)

    sys.exit(validar_json(ruta))


if __name__ == "__main__":
    main()
