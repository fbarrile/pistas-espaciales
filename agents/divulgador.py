"""Agente Divulgador cientifico: arma el prompt (con el catalogo cargado
desde Doc/) y le pide a Gemini los veredictos sobre el guion."""

import json

from . import prompts
from .client import pedir_json
from .fuentes import construir_catalogo


def divulgador_prompt(guion: dict) -> str:
    guion_texto = json.dumps(guion, ensure_ascii=False, indent=2)
    hechos = guion.get("hechos_categoricos") or []
    hechos_texto = "\n".join(f"- {h}" for h in hechos) or "(el guionista no listo ninguno)"
    return prompts.DIVULGADOR_TEMPLATE.format(
        fuentes_catalogo=construir_catalogo(),
        guion_texto=guion_texto,
        hechos_texto=hechos_texto,
    )


def generar_veredictos(client, guion: dict) -> list:
    return pedir_json(client, divulgador_prompt(guion))
