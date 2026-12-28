"""Las frases que necesitan audio y cómo se le piden a la voz. Sin red."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from validador.audios import SIN_NOMBRE, frases_de_mision

# Voces de ElevenLabs que eligió Facundo. Con None, las frases de ese
# personaje las dice la voz del dispositivo. Un id de voz no es secreto.
VOCES = {"lumi": "cgSgspJ2msm6clMCkdW9", "bip": "cjVigY5qzO86Huf0OWal"}  # Jessica y Eric

# La voz las lee mal si no se le aclara. En la pantalla no cambia nada.
PRONUNCIACION = {"SLS": "ese, ele, ese", "NASA": "NASA"}


def frases_del_motor(cantidad_misiones: int) -> list[tuple[str, str]]:
    """Las que dice juego/motor.js en todas las misiones. Un test comprueba
    que sigan estando ahí."""
    fin = "Terminamos la misión, [nombre]. Gracias por jugar."
    numeros = range(1, cantidad_misiones + 1)
    frases = [
        ("lumi", "¡Hola, [nombre]! Soy Lumi. Soy una estrellita. Vamos a hacer misiones. Una misión es un viaje para ayudar."),
        ("bip", "¡Hola! Soy Bip. Soy un robot. Yo te doy las pistas y viajo con vos por el espacio."),
        ("lumi", "Hola, [nombre]. Soy Lumi."),
        ("bip", "Hola, [nombre]. Soy Bip."),
        ("lumi", "Tocá el botón verde."),
        ("bip", "Tocá el botón verde."),
        ("lumi", "¡Vamos a viajar al espacio, [nombre]! Tocá un dibujo para empezar."),
        ("lumi", "Tocá un dibujo para empezar."),
        ("bip", "Tocá un dibujo para empezar."),
        ("bip", "Esta misión todavía no está lista."),
        *(("bip", f"Primero hacemos la Misión {n}.") for n in numeros),
        *(("bip", n) for n in "321"),
        ("bip", "Despegamos."),
        ("bip", "Tocá tu respuesta."),
        ("bip", "Elegí otra respuesta."),
        ("lumi", fin),
        *(("lumi", f"{fin} Ahora podés hacer la Misión {n}.") for n in numeros if n > 1),
        ("lumi", "Terminamos la misión. ¡Felicitaciones, [nombre]! Cumpliste todas las misiones que ya están listas."),
    ]
    return [(p, t.replace("[nombre]", SIN_NOMBRE)) for p, t in frases]


def para_la_voz(texto: str) -> str:
    """El texto que se manda a la voz. Las mayúsculas de DESPEGAR o LUNA son
    para leer: la voz las podría gritar o deletrear."""
    def palabra(m):
        p = m.group()
        if p in PRONUNCIACION:
            return PRONUNCIACION[p]
        return p.lower() if len(p) > 1 and p.isupper() else p
    dicho = re.sub(r"[^\W\d_]+", palabra, texto)
    return dicho[:1].upper() + dicho[1:]


def nombre_archivo(personaje: str, texto: str, voz: str) -> str:
    """Cambia si cambia la voz o lo que dice: así se sabe qué regenerar."""
    huella = hashlib.sha256(f"{voz}|{para_la_voz(texto)}".encode("utf-8")).hexdigest()[:12]
    return f"{personaje}-{huella}.mp3"


class Destino:
    """Una misión o el motor: qué frases dice y dónde se anotan sus audios."""

    def __init__(self, carpeta: Path):
        self.es_motor = (carpeta / "motor.js").is_file()
        self.carpeta = carpeta
        if self.es_motor:
            indice = json.loads((carpeta.parent / "misiones" / "indice.json").read_text(encoding="utf-8"))
            self.frases = frases_del_motor(len(indice["misiones"]))
            self.subcarpeta = "voz"
        else:
            self.mision = json.loads((carpeta / "mision.json").read_text(encoding="utf-8"))
            self.frases = frases_de_mision(self.mision)
            self.subcarpeta = "assets/voz"

    def audios(self) -> list[dict]:
        """Uno por frase cuyo personaje ya tiene voz."""
        return [
            {"personaje": p, "texto": t, "archivo": f"{self.subcarpeta}/{nombre_archivo(p, t, VOCES[p])}"}
            for p, t in self.frases if VOCES[p]
        ]

    def faltan(self) -> list[dict]:
        return [a for a in self.audios() if not (self.carpeta / a["archivo"]).is_file()]

    def sobran(self) -> list[Path]:
        """Audios que generó este programa y que ya no usa ninguna frase."""
        usados = {self.carpeta / a["archivo"] for a in self.audios()}
        return [f for f in sorted((self.carpeta / self.subcarpeta).glob("*.mp3"))
                if f not in usados and re.fullmatch(r"(lumi|bip)-[0-9a-f]{12}\.mp3", f.name)]

    def anotar(self) -> None:
        """Escribe la lista de audios que existen."""
        lista = [a for a in self.audios() if (self.carpeta / a["archivo"]).is_file()]
        texto = json.dumps(lista, ensure_ascii=False, indent=2)
        if self.es_motor:
            ruta = self.carpeta / "audios.js"
            antes = ruta.read_text(encoding="utf-8").split("export const")[0]
            ruta.write_text(f"{antes}export const AUDIOS_DEL_MOTOR = {texto};\n", encoding="utf-8")
        else:
            self.mision.pop("audios", None)
            if lista:
                self.mision["audios"] = lista
            (self.carpeta / "mision.json").write_text(
                json.dumps(self.mision, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
