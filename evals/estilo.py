"""Juez de estilo (LLM-as-judge): tercer chequeo, independiente del
guionista y del divulgador. Le pide a Gemini, en UN solo llamado, que
marque metaforas, dobles sentidos y las palabras "perdido"/"muerto" en
el texto narrado del guion.

Uso sobre un guion guardado con run_guionista --salida:
  export GEMINI_API_KEY="tu-key-aca"
  python -m evals.estilo evals/resultados/la_Luna.json

Sale con codigo 1 si encuentra problemas.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from agents.client import crear_cliente, pedir_json

CAMPOS_PROBLEMA = ("campo", "frase", "tipo", "motivo")

JUEZ_ESTILO_TEMPLATE = """Sos revisor de estilo de "Pistas Espaciales", un juego para chicos
desde los 4 anios, con foco en accesibilidad para el espectro autista.

La regla de estilo es:
- Lenguaje literal. Sin metaforas (ej.: "la Luna es un queso").
- Sin dobles sentidos ni frases que se puedan entender de dos formas.
- Nunca las palabras "perdido" o "muerto" (tampoco "perdida", "perdidos",
  "muerta", "muertos", etc.).

Juzga SOLO el estilo. No evalues si los datos cientificos son correctos.

Textos a revisar (cada uno con su campo entre corchetes):
{textos}

Devolve SOLO un JSON con esta forma exacta:
{{"problemas": [{{"campo": "el campo entre corchetes", "frase": "copia textual de la frase con el problema", "tipo": "metafora" | "doble_sentido" | "palabra_prohibida", "motivo": "explicacion breve"}}]}}

Si no hay ningun problema, devolve {{"problemas": []}}."""


def _es_texto(valor) -> bool:
    return isinstance(valor, str) and valor.strip() != ""


def textos_a_juzgar(guion: dict) -> list[tuple[str, str]]:
    """Pares (campo, texto) del texto narrado. Saltea lo que falta.

    Por cada paso se juzgan la pista y la devolucion de cada opcion: las
    devoluciones tambien se narran al chico, asi que entran en el chequeo
    de lenguaje literal.
    """
    textos = []
    if _es_texto(guion.get("tarjeta_mision")):
        textos.append(("tarjeta_mision", guion["tarjeta_mision"]))
    pasos = guion.get("pasos")
    for n, paso in enumerate(pasos if isinstance(pasos, list) else [], start=1):
        if not isinstance(paso, dict):
            continue
        if _es_texto(paso.get("pista_narrada")):
            textos.append((f"paso {n} · pista_narrada", paso["pista_narrada"]))
        opciones = paso.get("opciones")
        for m, opcion in enumerate(opciones if isinstance(opciones, list) else [], start=1):
            if isinstance(opcion, dict) and _es_texto(opcion.get("devolucion")):
                textos.append((f"paso {n} · opcion {m} · devolucion", opcion["devolucion"]))
    if _es_texto(guion.get("resolucion")):
        textos.append(("resolucion", guion["resolucion"]))
    return textos


def juez_estilo_prompt(guion: dict) -> str:
    textos = "\n".join(f"[{campo}] {texto}" for campo, texto in textos_a_juzgar(guion))
    return JUEZ_ESTILO_TEMPLATE.format(textos=textos)


def interpretar_juicio(respuesta) -> list[dict]:
    """Valida la forma de la respuesta del juez y devuelve los problemas."""
    if not isinstance(respuesta, dict) or not isinstance(respuesta.get("problemas"), list):
        raise ValueError("la respuesta del juez no tiene una lista 'problemas'")
    for n, p in enumerate(respuesta["problemas"], start=1):
        if not isinstance(p, dict) or not all(isinstance(p.get(c), str) for c in CAMPOS_PROBLEMA):
            raise ValueError(f"problema {n}: le faltan campos {CAMPOS_PROBLEMA}")
    return respuesta["problemas"]


def juzgar_estilo(client, guion: dict) -> list[dict]:
    """Un solo llamado a Gemini. Lista vacia = aprobado."""
    return interpretar_juicio(pedir_json(client, juez_estilo_prompt(guion)))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("guion", type=Path, help="archivo JSON con un guion")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Falta la variable de entorno GEMINI_API_KEY.")
        print('Setealá con: export GEMINI_API_KEY="tu-key-aca"')
        sys.exit(1)

    guion = json.loads(args.guion.read_text(encoding="utf-8"))
    try:
        problemas = juzgar_estilo(crear_cliente(api_key), guion)
    except Exception as e:  # errores de API, red, cuota, forma invalida
        print(f"ERROR  {type(e).__name__}: {e}")
        sys.exit(1)

    if not problemas:
        print("APROBADO")
        sys.exit(0)
    for p in problemas:
        print(f"[{p['tipo']}] {p['campo']}: \"{p['frase']}\" — {p['motivo']}")
    sys.exit(1)


if __name__ == "__main__":
    main()
