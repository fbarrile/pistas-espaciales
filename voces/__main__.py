"""Genera los audios de una misión o del motor con ElevenLabs.

  python -m voces misiones/foto-satelite            cuenta, sin red ni costo
  python -m voces misiones/foto-satelite --generar  pide los que faltan

Lee la clave de la variable ELEVENLABS_API_KEY. Nunca la muestra. Solo
manda los textos del juego: ningún dato de quien juega.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from voces.frases import VOCES, Destino, para_la_voz

DIRECCION = "https://api.elevenlabs.io/v1/text-to-speech/{voz}?output_format=mp3_44100_64"
MODELO = "eleven_multilingual_v2"
# Estable y sin exagerar, para que suene calmo y parejo entre frases.
AJUSTES = {"stability": 0.65, "similarity_boost": 0.75, "style": 0, "speed": 0.92}
A_LA_VEZ = 2


def pedir_audio(clave: str, personaje: str, texto: str) -> bytes:
    pedido = urllib.request.Request(
        DIRECCION.format(voz=VOCES[personaje]),
        data=json.dumps({"text": para_la_voz(texto), "model_id": MODELO, "voice_settings": AJUSTES, "seed": 7}).encode("utf-8"),
        headers={"xi-api-key": clave, "Content-Type": "application/json", "Accept": "audio/mpeg"},
    )
    try:
        with urllib.request.urlopen(pedido, timeout=60) as respuesta:
            audio = respuesta.read()
    except urllib.error.HTTPError as e:
        detalle = e.read(600).decode("utf-8", "replace")
        raise RuntimeError(f"ElevenLabs respondió {e.code}: {detalle}") from None
    except urllib.error.URLError as e:
        raise RuntimeError(f"no se pudo llegar a ElevenLabs ({e.reason})") from None
    if not audio.startswith((b"ID3", b"\xff")):
        raise RuntimeError("la respuesta no es un MP3")
    return audio


def main() -> int:
    opciones = argparse.ArgumentParser(description="Genera los audios que faltan.")
    opciones.add_argument("carpeta", type=Path, help="misiones/<id> o juego")
    opciones.add_argument("--generar", action="store_true", help="pide los audios a ElevenLabs; consume créditos")
    opciones.add_argument("--maximo", type=int, help="genera solo los primeros N, para probar")
    args = opciones.parse_args()

    destino = Destino(args.carpeta)
    faltan = destino.faltan()[:args.maximo]
    letras = sum(len(para_la_voz(a["texto"])) for a in faltan)
    sin_voz = sum(1 for p, _ in destino.frases if not VOCES[p])
    print(f"{args.carpeta}: {len(destino.frases)} frases. Para generar: {len(faltan)} ({letras} caracteres). "
          f"De un personaje sin voz elegida: {sin_voz}.")
    if not args.generar:
        return 0

    clave = os.environ.get("ELEVENLABS_API_KEY")
    if not clave:
        print("Falta la variable de entorno ELEVENLABS_API_KEY (ver README.md).")
        return 1
    (destino.carpeta / destino.subcarpeta).mkdir(parents=True, exist_ok=True)

    def generar(audio):
        datos = pedir_audio(clave, audio["personaje"], audio["texto"])
        (destino.carpeta / audio["archivo"]).write_bytes(datos)

    error = None
    # El primero va solo: si la clave o la voz no sirven, no se insiste.
    for grupo in (faltan[:1], faltan[1:]):
        if error or not grupo:
            continue
        with ThreadPoolExecutor(A_LA_VEZ) as hilos:
            for futuro in [hilos.submit(generar, a) for a in grupo]:
                try:
                    futuro.result()
                except RuntimeError as e:
                    error = error or e
    # Los que sí llegaron quedan anotados: no se pagan dos veces.
    destino.anotar()
    if error:
        print(f"Error: {error}")
        return 1
    for viejo in destino.sobran():
        viejo.unlink()
    print("Listo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
