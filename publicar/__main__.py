"""Arma el sitio: python -m publicar <carpeta de salida> [--con-borradores]"""

import argparse
import sys
from pathlib import Path

from agents.fuentes import ids_del_catalogo
from publicar.sitio import SitioInvalido, armar_sitio

RAIZ = Path(__file__).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m publicar", description="Arma la carpeta del sitio.")
    parser.add_argument("salida", type=Path)
    parser.add_argument(
        "--con-borradores", action="store_true",
        help="incluye las misiones en borrador; solo para un sitio con acceso restringido",
    )
    opciones = parser.parse_args()
    try:
        incluidas = armar_sitio(RAIZ, opciones.salida, ids_del_catalogo(), opciones.con_borradores)
    except SitioInvalido as e:
        print(f"No se armó el sitio. {e}", file=sys.stderr)
        return 1
    print(f"Sitio armado en {opciones.salida}. Misiones: {', '.join(incluidas) or 'ninguna'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
