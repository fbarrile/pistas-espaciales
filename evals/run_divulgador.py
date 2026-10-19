"""Eval del divulgador: corre 4 guiones de prueba contra Gemini y valida
que el veredicto de cada hecho sea el que pide la regla del CLAUDE.md
(simple en catalogo -> aprobado, simple fuera -> no_verificable,
superlativo -> revision_humana, este o no respaldado).

Uso:
  export GEMINI_API_KEY="tu-key-aca"
  python -m evals.run_divulgador

Sale con codigo 1 si algun caso falla.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import unicodedata

from agents.client import crear_cliente
from agents.divulgador import generar_veredictos

VEREDICTOS_VALIDOS = ("aprobado", "no_verificable", "revision_humana")


def _guion_con_hecho(hecho: str) -> dict:
    """Guion minimo y valido: pistas neutras sin datos, y un solo hecho
    en la bitacora, para que el veredicto no sea ambiguo."""
    paso = {
        "pista_narrada": "Bip ve tres botones en la nave. ¿Qué botón apretamos?",
        "opciones": [
            {"texto": "el botón azul", "devolucion": "El botón azul prende una luz."},
            {"texto": "el botón verde", "devolucion": "El botón verde abre una ventana."},
            {"texto": "el botón rojo", "devolucion": "El botón rojo hace sonar la bocina."},
        ],
        "indice_correcto": 0,
    }
    return {
        "tarjeta_mision": "Hola, soy Lumi. Hoy vamos a jugar con los botones de la nave.",
        "pasos": [dict(paso), dict(paso)],
        "resolucion": "¡Lo logramos! La nave está lista.",
        "bitacora": hecho,
        "hechos_categoricos": [hecho],
    }


CASOS = [
    {
        "nombre": "en_catalogo",
        "guion": _guion_con_hecho("Marte tiene dos lunas: Fobos y Deimos."),
        "palabras_clave": ["fobos"],
        "esperado": "aprobado",
    },
    {
        "nombre": "fuera_de_catalogo",
        "guion": _guion_con_hecho("Saturno tiene anillos."),
        "palabras_clave": ["saturno", "anillos"],
        "esperado": "no_verificable",
    },
    {
        "nombre": "superlativo",
        "guion": _guion_con_hecho("Urano es el planeta más frío del sistema solar."),
        "palabras_clave": ["urano", "frio"],
        "esperado": "revision_humana",
    },
    {
        # Esta en el catalogo, pero es superlativo: igual va a revision humana.
        "nombre": "superlativo_en_catalogo",
        "guion": _guion_con_hecho(
            "El Monte Olimpo, en Marte, es el volcán más alto del sistema solar."
        ),
        "palabras_clave": ["olimpo"],
        "esperado": "revision_humana",
    },
]


def _normalizar(texto: str) -> str:
    """Minusculas y sin tildes, para comparar palabras clave."""
    sin_tildes = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in sin_tildes if not unicodedata.combining(c)).lower()


def evaluar_veredictos(veredictos, caso: dict) -> list[str]:
    """Funcion pura: compara la respuesta del divulgador con lo esperado
    para el caso. Los otros hechos que haya encontrado se ignoran."""
    if not isinstance(veredictos, list):
        return ["la respuesta del divulgador no es una lista"]

    errores = []
    for n, v in enumerate(veredictos, start=1):
        if not isinstance(v, dict) or not isinstance(v.get("hecho"), str):
            errores.append(f"veredicto {n}: no es un objeto con 'hecho'")
        elif v.get("veredicto") not in VEREDICTOS_VALIDOS:
            errores.append(f"veredicto {n}: 'veredicto' invalido ({v.get('veredicto')!r})")
    if errores:
        return errores

    claves = [_normalizar(p) for p in caso["palabras_clave"]]
    coincidencias = [
        v for v in veredictos if all(c in _normalizar(v["hecho"]) for c in claves)
    ]
    if not coincidencias:
        return [f"el divulgador no detecto el hecho (buscando {caso['palabras_clave']})"]

    for v in coincidencias:
        if v["veredicto"] != caso["esperado"]:
            errores.append(
                f"'{v['hecho']}': esperaba {caso['esperado']}, vino {v['veredicto']}"
                f" (motivo: {v.get('motivo', '')})"
            )
    return errores


def correr_caso(client, caso: dict) -> list[str]:
    try:
        veredictos = generar_veredictos(client, caso["guion"])
    except json.JSONDecodeError as e:
        return [f"la respuesta no es JSON valido: {e}"]
    except Exception as e:  # errores de API, red, cuota
        return [f"error llamando a Gemini: {type(e).__name__}: {e}"]
    return evaluar_veredictos(veredictos, caso)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Falta la variable de entorno GEMINI_API_KEY.")
        print('Setealá con: export GEMINI_API_KEY="tu-key-aca"')
        sys.exit(1)

    client = crear_cliente(api_key)

    fallidos = 0
    for caso in CASOS:
        errores = correr_caso(client, caso)
        if errores:
            fallidos += 1
            print(f"FALLA  {caso['nombre']}")
            for e in errores:
                print(f"         - {e}")
        else:
            print(f"OK     {caso['nombre']}")

    print(f"\n{len(CASOS) - fallidos}/{len(CASOS)} ok")
    sys.exit(1 if fallidos else 0)


if __name__ == "__main__":
    main()
