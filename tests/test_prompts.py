import json
import re

from agents.divulgador import divulgador_prompt
from agents.guionista import guionista_prompt
from evals.validacion import validar_guion


def test_guionista_prompt_embeds_idea():
    prompt = guionista_prompt("satelite")
    assert '"satelite"' in prompt


def test_guionista_prompt_requests_schema_fields():
    prompt = guionista_prompt("Falcon 9")
    campos = [
        "tarjeta_mision",
        "pasos",
        "pista_narrada",
        "opciones",
        "texto",
        "devolucion",
        "indice_correcto",
        "resolucion",
        "bitacora",
        "hechos_categoricos",
    ]
    for campo in campos:
        assert campo in prompt


def test_guionista_prompt_pide_3_opciones_una_sola_correcta():
    prompt = " ".join(guionista_prompt("satelite").split())
    assert "3 opciones" in prompt
    assert "una sola opcion es" in prompt.lower()
    assert "ninguna opcion incorrecta cumple la pista" in prompt


def test_guionista_prompt_pide_devolucion_por_opcion():
    prompt = guionista_prompt("satelite")
    # Cada opcion del esquema pide su propia devolucion.
    assert prompt.count('"devolucion"') >= 3
    assert "opcion correcta" in prompt and "opcion incorrecta" in prompt


def test_guionista_prompt_prohibe_el_formato_viejo():
    prompt = guionista_prompt("satelite")
    # Los campos viejos solo pueden aparecer como prohibicion explicita,
    # nunca como parte del esquema que se pide.
    assert "No uses los campos viejos" in prompt
    assert '"mensaje_acierto": "lo que se dice' not in prompt
    assert '"mensaje_error": "pista extra' not in prompt


def _extraer_ejemplo_paso(prompt):
    """Saca el paso de ejemplo del prompt renderizado y lo parsea como JSON."""
    m = re.search(r"\[EJEMPLO_PASO\](.*?)\[/EJEMPLO_PASO\]", prompt, re.DOTALL)
    assert m is not None, "el prompt no trae el ejemplo de paso delimitado"
    return json.loads(m.group(1))


def test_guionista_prompt_trae_ejemplo_de_paso_con_opciones_planas():
    paso = _extraer_ejemplo_paso(guionista_prompt("satelite"))
    # "opciones" es una lista plana de 3 objetos, no una lista que contiene una lista.
    assert isinstance(paso["opciones"], list)
    assert len(paso["opciones"]) == 3
    assert all(isinstance(o, dict) for o in paso["opciones"])
    assert all(not isinstance(o, list) for o in paso["opciones"])
    # Metido en un guion minimo valido, el ejemplo pasa validar_guion.
    guion = {
        "tarjeta_mision": "Mision de ejemplo",
        "pasos": [paso, paso],
        "resolucion": "Fin de la mision",
        "bitacora": "Dato curioso",
        "hechos_categoricos": ["Marte tiene dos lunas"],
    }
    assert validar_guion(guion) == []


def test_guionista_prompt_ejemplo_no_usa_palabras_que_angustian():
    paso = _extraer_ejemplo_paso(guionista_prompt("satelite"))
    texto = json.dumps(paso, ensure_ascii=False).lower()
    prohibidas = (
        "perdido", "perdida", "perdidos", "perdidas",
        "muerto", "muerta", "muertos", "muertas",
    )
    for palabra in prohibidas:
        assert palabra not in texto, f"el ejemplo usa la palabra prohibida '{palabra}'"


def _guion_de_ejemplo():
    return {
        "tarjeta_mision": "Una mision de prueba sobre Marte y sus lunas",
        "pasos": [],
        "resolucion": "Fin de la mision",
        "bitacora": "Dato curioso",
        "hechos_categoricos": ["Marte tiene dos lunas"],
    }


def test_divulgador_prompt_embeds_guion_json():
    guion = _guion_de_ejemplo()
    prompt = divulgador_prompt(guion)
    assert "Una mision de prueba sobre Marte y sus lunas" in prompt


def test_divulgador_prompt_embeds_hechos_categoricos():
    guion = _guion_de_ejemplo()
    prompt = divulgador_prompt(guion)
    assert "- Marte tiene dos lunas" in prompt


def test_divulgador_prompt_hechos_vacios_usa_fallback():
    guion = _guion_de_ejemplo()
    guion["hechos_categoricos"] = []
    prompt = divulgador_prompt(guion)
    assert "(el guionista no listo ninguno)" in prompt


def test_divulgador_prompt_embeds_catalogo():
    prompt = divulgador_prompt(_guion_de_ejemplo())
    assert "Fuentes disponibles para validar" in prompt
    assert "Datos ya cargados en el catalogo" in prompt
