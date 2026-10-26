# Pistas Espaciales

Juego de deducción espacial para chicos desde los 4 años, con foco en accesibilidad para el espectro autista. Los textos los narran **Lumi** y **Bip**.

Este repositorio contiene el prototipo de la **Etapa 1 (contenido)**: agentes que generan y validan los guiones de las misiones.

## Cómo funciona el juego

- Cada misión es una cadena de 2-3 **pasos**.
- Cada paso trae una **pista** narrada y exactamente **3 opciones** de elección múltiple, estilo Carmen Sandiego. Una sola opción es la correcta.
- Elegir bien revela el paso siguiente. No se juntan pistas para elegir al final: cada paso es una decisión.

### Formato del paso

Cada paso tiene una `pista_narrada`, exactamente 3 `opciones` y el `indice_correcto` (la posición, empezando en 0, de la única opción correcta). Cada opción es un objeto con su `texto` y su `devolucion`:

```json
{
  "pista_narrada": "...",
  "opciones": [
    {"texto": "opción A", "devolucion": "lo que dice Bip si eligen A"},
    {"texto": "opción B", "devolucion": "lo que dice Bip si eligen B"},
    {"texto": "opción C", "devolucion": "lo que dice Bip si eligen C"}
  ],
  "indice_correcto": 0
}
```

La **devolución** es lo que dice Bip después de elegir una opción. Para la correcta, confirma por qué lo es; para una incorrecta, da un dato real sobre esa opción que la diferencia de la pista: el error también enseña. No hay "mensaje de acierto" ni "mensaje de error" por paso — esos campos del formato viejo desaparecen y los reemplaza la devolución de cada opción. El contrato completo del guionista está en [`specs/guionista.md`](specs/guionista.md).

## Reglas de contenido

- Lenguaje literal y simple, sin dobles sentidos ni metáforas.
- Frases cortas, tono calmo y amable.
- Nunca usar "perdido" ni "muerto". Preferir "apagado" o "jugando a las escondidas".

## Arquitectura (Etapa 1)

Flujo de `main.py`:

```
idea suelta → Guionista → guion → Validador de forma → recorrido por consola → Divulgador científico → veredictos
                                                                                        ↑
                                                                    Doc/catalogo-de-hechos.md
                                                                    Doc/fuentes-oficiales-universo.md
```

Aparte, a mano:

```
guion guardado → Juez de estilo → problemas de estilo
```

- **Guionista** (agente, produce): devuelve tarjeta de misión, pasos (cada uno con su pista y 3 opciones con devolución), resolución, bitácora y lista de hechos categóricos. Contrato completo en [`specs/guionista.md`](specs/guionista.md).
- **Validador de forma** ([`evals/validacion.py`](evals/validacion.py), sin red): revisa que el JSON del guion tenga la forma esperada antes de recorrerlo. Si falla, muestra los errores y el guion no se recorre.
- **Divulgador científico** (agente, evalúa): valida cada hecho contra el catálogo de hechos confirmados (`Doc/catalogo-de-hechos.md`) y usa `Doc/fuentes-oficiales-universo.md` como lista de fuentes. Los dos se leen en [`agents/fuentes.py`](agents/fuentes.py). Hecho simple → `aprobado` o `no_verificable`. Superlativo o comparación → revisión humana.
- **Juez de estilo** (agente, evalúa): chequeo aparte, independiente del guionista y del divulgador. Marca metáforas, dobles sentidos y palabras prohibidas en el texto narrado; no opina de precisión científica. No corre dentro de `main.py`: se corre a mano sobre un guion guardado con `python -m evals.estilo <guion.json>`.
- **Experto en autismo** y **Docente de nivel inicial**: son humanos por ahora. No se automatizan porque todavía no hay una fuente documentada real.

## Instalación

Requiere Python 3 y una API key gratuita de Gemini ([aistudio.google.com/apikey](https://aistudio.google.com/apikey)).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuración

El código lee `GEMINI_API_KEY` desde las variables de entorno, no directamente desde el archivo `.env`. Guardá la key en `.env`:

```
GEMINI_API_KEY=tu-key-aca
```

y cargala en cada terminal nueva:

```bash
set -a; source .env; set +a
```

> No subas `.env` a ningún repositorio.

## Uso

Generar y validar el guion de una misión (el guionista genera el guion, se recorre por consola para revisarlo y el divulgador valida los hechos). Es una herramienta de producción de contenido, no el juego final:

```bash
python main.py
```

Correr el eval del guionista (5 ideas de prueba, valida la forma del JSON):

```bash
python -m evals.run_guionista                        # solo valida
python -m evals.run_guionista --salida evals/resultados   # guarda cada guion
```

Tests (no llaman a Gemini):

```bash
pytest
```

## Estructura del proyecto

```
main.py            Flujo interactivo de contenido: guionista → revisión del guion → divulgador
agents/
  client.py        Cliente de Gemini y modelo usado
  prompts.py       Prompts del guionista y del divulgador
  guionista.py     Genera el guion
  divulgador.py    Valida los hechos del guion
  fuentes.py       Arma el catálogo leyendo los .md de Doc/
evals/             Eval del guionista y validación de forma del JSON
tests/             Tests unitarios
Doc/               Documentos de diseño y fuentes
```

## Fuentes de datos

`Doc/fuentes-oficiales-universo.md` son las únicas fuentes válidas para el divulgador. No se inventan datos, aunque suenen razonables: lo que no está en el catálogo se marca `no_verificable`. El catálogo se lee directamente de los `.md` de `Doc/`, que son la fuente de verdad.

## Documentación de diseño

- [PRD](Doc/PRD.md)
- [Misiones del MVP](Doc/Misiones%20del%20MVP.md)
- [Sistema multi-agente (Etapa 1)](Doc/Sistema%20multi-agente%20-%20Juego%20Astronautas%20(Etapa%201%20Contenido)%20(1).md)
- [Fuentes oficiales del universo](Doc/fuentes-oficiales-universo.md)
- [Catálogo de hechos](Doc/catalogo-de-hechos.md)

## Problemas frecuentes

- **"Falta la variable de entorno GEMINI_API_KEY"**: falta cargar el `.env` en esa terminal (ver Configuración).
- **Modelo no encontrado**: actualizá `MODEL` en [agents/client.py](agents/client.py). Los nombres vigentes están en [ai.google.dev/gemini-api/docs/models](https://ai.google.dev/gemini-api/docs/models).
- **Error 429 o de cuota**: es el límite del plan gratuito. Esperá un rato y reintentá.
