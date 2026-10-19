"""Agente Guionista: arma el prompt y le pide a Gemini el guion de una mision."""

from . import prompts
from .client import pedir_json


def guionista_prompt(idea: str) -> str:
    return prompts.GUIONISTA_TEMPLATE.format(idea=idea)


def generar_guion(client, idea: str) -> dict:
    return pedir_json(client, guionista_prompt(idea))
