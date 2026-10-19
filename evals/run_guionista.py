"""Eval del guionista: corre 5 ideas de prueba contra Gemini y valida
la forma del JSON (incluido que indice_correcto este en rango).

Uso:
  export GEMINI_API_KEY="tu-key-aca"
  python -m evals.run_guionista
  python -m evals.run_guionista --salida evals/resultados   # guarda cada guion

Sale con codigo 1 si alguna idea falla.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from agents.client import crear_cliente
from agents.guionista import generar_guion
from evals.validacion import validar_guion

IDEAS = ["satelite", "primera foto", "Argentina", "Falcon 9", "la Luna"]


def _nombre_archivo(idea: str) -> str:
    return "".join(c if c.isalnum() else "_" for c in idea) + ".json"


def correr_idea(client, idea: str, salida: Path | None) -> list[str]:
    try:
        guion = generar_guion(client, idea)
    except json.JSONDecodeError as e:
        return [f"la respuesta no es JSON valido: {e}"]
    except Exception as e:  # errores de API, red, cuota
        return [f"error llamando a Gemini: {type(e).__name__}: {e}"]

    if salida is not None:
        salida.mkdir(parents=True, exist_ok=True)
        (salida / _nombre_archivo(idea)).write_text(
            json.dumps(guion, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    return validar_guion(guion)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--salida", type=Path, help="carpeta donde guardar cada guion crudo")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Falta la variable de entorno GEMINI_API_KEY.")
        print('Setealá con: export GEMINI_API_KEY="tu-key-aca"')
        sys.exit(1)

    client = crear_cliente(api_key)

    fallidas = 0
    for idea in IDEAS:
        errores = correr_idea(client, idea, args.salida)
        if errores:
            fallidas += 1
            print(f"FALLA  {idea}")
            for e in errores:
                print(f"         - {e}")
        else:
            print(f"OK     {idea}")

    print(f"\n{len(IDEAS) - fallidas}/{len(IDEAS)} ok")
    sys.exit(1 if fallidas else 0)


if __name__ == "__main__":
    main()
