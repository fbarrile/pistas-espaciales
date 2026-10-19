# Spec — Agente Guionista

El guionista recibe una idea suelta y devuelve el borrador del guion de
una misión: tarjeta, pasos, resolución, bitácora y la lista de hechos
categóricos. No escribe el Inicio ni la Llegada de la misión (esos se
escriben a mano a partir de "Misiones del MVP").

Implementación: `agents/guionista.py` (arma el prompt y llama al modelo)
y `agents/prompts.py::GUIONISTA_TEMPLATE` (la plantilla). El validador de
forma vive en `evals/validacion.py::validar_guion`.

## Input

- `idea` (str): una idea suelta para la misión (por ejemplo "satelite",
  "primera foto", "Falcon 9").

## Output

Un JSON con esta forma exacta, sin texto antes ni después:

```json
{
  "tarjeta_mision": "texto narrado que presenta la misión al arrancar",
  "pasos": [
    {
      "pista_narrada": "una pista que da información y plantea qué hay que elegir",
      "opciones": [
        {"texto": "opción A", "devolucion": "lo que dice el personaje si eligen A"},
        {"texto": "opción B", "devolucion": "lo que dice el personaje si eligen B"},
        {"texto": "opción C", "devolucion": "lo que dice el personaje si eligen C"}
      ],
      "indice_correcto": 0
    }
  ],
  "resolucion": "texto que cierra la misión una vez acertados todos los pasos",
  "bitacora": "un dato curioso y real para el álbum, en una frase simple",
  "hechos_categoricos": ["cada afirmación verificable del guion, una por línea"]
}
```

## Reglas de comportamiento

### Pasos y opciones (contrato nuevo, ADR 0001 / GLOSSARY)

- `pasos` tiene entre 2 y 3 elementos.
- Cada paso tiene una `pista_narrada`, exactamente **3 opciones** y un
  `indice_correcto`.
- Una sola opción es la correcta; `indice_correcto` es su posición
  (empezando en 0) dentro de `opciones`.
- Las otras dos opciones son plausibles, pero **ninguna opción
  incorrecta cumple la pista**.
- Cada opción es un objeto con `texto` y `devolucion`:
  - **Correcta:** la devolución confirma por qué es correcta, con cariño.
  - **Incorrecta:** la devolución trae un dato real sobre esa opción que
    la diferencia de la pista. El error también enseña: no reta ni dice
    "mal".
- No existen `mensaje_acierto` ni `mensaje_error` en el paso: la
  devolución de cada opción ocupa ese lugar.

### Estilo (regla de lenguaje literal)

- Lenguaje literal y simple, sin dobles sentidos ni metáforas.
- Frases cortas, tono calmo y amable.
- Nunca las palabras "perdido"/"muerto" ni sus variantes; preferir
  "apagado" o "jugando a las escondidas".
- El texto narrado lo dice un personaje del juego (Lumi o Bip).

El juez de estilo (`evals/estilo.py`) chequea este punto aparte, sobre la
pista de cada paso y la devolución de cada opción, entre otros textos
narrados.

### Hechos

- Las opciones incorrectas se apoyan en información real y verificable,
  no en datos absurdos.
- `hechos_categoricos` lista cada afirmación verificable que aparece en
  el guion, en palabras del guionista. El divulgador científico puede
  detectar hechos que el guionista no haya listado.

## Validación de forma

`validar_guion` devuelve una lista de errores (vacía = válido) y exige:

- las claves de primer nivel (`tarjeta_mision`, `pasos`, `resolucion`,
  `bitacora`, `hechos_categoricos`) presentes y con el tipo correcto;
- entre 2 y 3 pasos;
- por paso: `pista_narrada` no vacía, exactamente 3 opciones, cada una un
  objeto con `texto` y `devolucion` no vacíos, e `indice_correcto` entero
  (no booleano) y dentro del rango de opciones;
- rechaza el formato viejo: si un paso trae `mensaje_acierto` o
  `mensaje_error`, es un error.
