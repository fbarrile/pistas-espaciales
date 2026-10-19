"""Cliente de Gemini compartido por los agentes."""

import json
import os

from google import genai
from google.genai import types

# Se puede cambiar sin tocar el código: GEMINI_MODEL=otro-modelo python main.py
# Si da error de modelo no encontrado, mirar los nombres vigentes en
# ai.google.dev/gemini-api/docs/models
MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash-lite")


def crear_cliente(api_key: str) -> genai.Client:
    # Reintenta solo ante errores temporales (503 "high demand", 429, 500...),
    # esperando cada vez más entre intentos (1s, 2s, 4s... hasta 60s).
    return genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(attempts=6),
        ),
    )


def pedir_json(client: genai.Client, prompt: str):
    """Un llamado a Gemini, forzando salida en JSON. Misma idea que
    sample.json() en el artifact de Claude."""
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
        ),
    )
    return json.loads(response.text)
