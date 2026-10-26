"""Centro de Control — pipeline editorial, con Gemini.

Mismo sistema de dos agentes que armamos en el artifact de Claude
(guionista -> divulgador cientifico), corriendo contra la API de
Gemini. La arquitectura no cambia: lo unico que cambia es quien
responde el llamado.

Setup:
  1. Conseguir una API key gratis en https://aistudio.google.com/apikey
  2. pip install -r requirements.txt
  3. export GEMINI_API_KEY="tu-key-aca"
  4. python main.py
"""

import os
import sys

from agents.client import crear_cliente
from agents.divulgador import generar_veredictos
from agents.guionista import generar_guion
from evals.validacion import validar_guion


def jugar_pasos(guion: dict):
    print("\n--- TARJETA DE MISION ---")
    print(guion.get("tarjeta_mision", ""))

    for i, paso in enumerate(guion.get("pasos", []), start=1):
        print(f"\n--- Pista {i} ---")
        print(paso.get("pista_narrada", ""))
        opciones = paso.get("opciones", [])
        for idx, op in enumerate(opciones):
            print(f"  {idx + 1}. {op.get('texto', '')}")
        while True:
            try:
                elegido = int(input("Elegi una opcion (numero): ")) - 1
            except ValueError:
                elegido = -1
            if not 0 <= elegido < len(opciones):
                print("Elegí un número de la lista.")
                continue
            # La devolucion de la opcion elegida ocupa el lugar del viejo
            # mensaje de acierto/error: siempre se muestra.
            print(opciones[elegido].get("devolucion", ""))
            if elegido == paso.get("indice_correcto"):
                break
            # Si la opcion es incorrecta, se repite el mismo paso.

    print("\n--- RESOLUCION ---")
    print(guion.get("resolucion", ""))
    print("\n--- BITACORA ---")
    print(guion.get("bitacora", ""))


def mostrar_veredictos(veredictos: list):
    print("\n=== VALIDACION DEL DIVULGADOR CIENTIFICO ===")
    if not veredictos:
        print("No se encontraron hechos verificables en este guion.")
        return
    for v in veredictos:
        flag = "  [el guionista no lo habia listado]" if v.get("en_lista_guionista") is False else ""
        print(f"\n[{v.get('veredicto', '?').upper()}] {v.get('hecho', '')}{flag}")
        print(f"  motivo: {v.get('motivo', '')}")


def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Falta la variable de entorno GEMINI_API_KEY.")
        print('Setealá con: export GEMINI_API_KEY="tu-key-aca"')
        sys.exit(1)

    client = crear_cliente(api_key)

    idea = input("Idea suelta para la mision (ej: satelite, primera foto, Argentina, Falcon 9): ")

    print("\nGenerando guion...")
    guion = generar_guion(client, idea)

    # Un guion mal formado no se recorre: jugar_pasos asume la forma nueva
    # del paso y con otra forma se cae o repite un paso sin fin.
    errores = validar_guion(guion)
    if errores:
        print("\nEl guion no tiene la forma esperada:")
        for error in errores:
            print(f"  - {error}")
        sys.exit(1)

    jugar_pasos(guion)

    print("\nValidando con el divulgador cientifico...")
    veredictos = generar_veredictos(client, guion)

    mostrar_veredictos(veredictos)


if __name__ == "__main__":
    main()
