"""Audios de una misión: el campo opcional 'audios' de mision.json.

Cada audio es {personaje, texto, archivo}. El motor lo busca por personaje
y texto exacto: si cambia una palabra del guion, el audio deja de
coincidir y esa frase la dice la voz del dispositivo. Acá se avisa.
"""

from __future__ import annotations

PERSONAJES = ("lumi", "bip")
EXTENSIONES_AUDIO = (".mp3", ".ogg")
# La voz no dice el nombre de quien juega (ver ponerNombre en juego/voz.js).
SIN_NOMBRE = "astronauta"
# Lo que el motor agrega a inicio.nave (ver inicioNave en juego/motor.js).
FRASE_DESPEGAR = "Tocá el botón DESPEGAR cuando quieras."


def frases_de_mision(mision: dict) -> list[tuple[str, str]]:
    """(personaje, texto) de cada frase que dice una misión válida, en
    orden y tal como las arma juego/motor.js."""
    inicio, llegada = mision["inicio"], mision["llegada"]
    figurita = llegada["figurita"]
    frases = [("lumi", inicio["objetivo"]), ("bip", f"{inicio['nave']} {FRASE_DESPEGAR}")]
    for paso in mision["pistas"]["pasos"]:
        frases.append(("bip", paso["pista_narrada"]))
        frases.extend(("bip", o["texto"]) for o in paso["opciones"])
        frases.extend(("bip", o["devolucion"]) for o in paso["opciones"])
    frases.extend(("bip", llegada[campo]) for campo in ("accion", "cierre", "porque_nave"))
    frases.append(("bip", f"{figurita['palabra']}. {figurita['dato']}"))
    # Sin repetir: la misma frase usa el mismo audio.
    return list(dict.fromkeys((p, t.replace("[nombre]", SIN_NOMBRE)) for p, t in frases))


def advertencias_audios(mision: dict) -> list[str]:
    """Audios que quedaron viejos y frases sin audio. Una misión sin
    'audios' no tiene advertencias: usa la voz del dispositivo."""
    audios = mision.get("audios")
    if not audios:
        return []
    frases = frases_de_mision(mision)
    con_audio = {(a["personaje"], a["texto"].replace("[nombre]", SIN_NOMBRE)) for a in audios}
    viejos = [f"audio viejo, el guion ya no dice ({p}): {t}" for p, t in sorted(con_audio - set(frases))]
    faltan = [f"frase sin audio ({p}): {t}" for p, t in frases if (p, t) not in con_audio]
    return viejos + faltan
