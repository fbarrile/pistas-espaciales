# Pistas Espaciales — Juego Astronautas

## Qué es esto
Juego de deducción espacial para chicos desde los 4 años, con foco en
accesibilidad para el espectro autista. Diseño completo en PRD.md y
Misiones del MVP.md.

## Un solo repo, dividido por carpetas (ADR 0003)
- `juego/`: el **Motor**, una web estática que reproduce cualquier
  paquete de misión válido. No contiene misiones ni usa código del
  pipeline editorial. Sin build ni dependencias.
- `misiones/`: un paquete por misión (ADR 0002). La Misión 1 está en
  `misiones/foto-satelite/`. El orden está en `misiones/indice.json`.
- `agents/`, `validador/`, `evals/` y `Doc/`: el pipeline editorial.
- A la web se publica solo `juego/` y los paquetes `publicada`, sin
  `hechos.json` ni `NOTAS.md` (#11).

## Mecánica del juego (no negociable)
- Cada misión es una cadena de 2-3 pasos. Cada paso trae su propia
  pista narrada y sus propias opciones de elección múltiple, estilo
  Carmen Sandiego. Elegir bien revela el paso siguiente.
- No es "juntar pistas y elegir al final" — cada paso tiene su propia
  decisión.

## Reglas de contenido (siempre)
- Lenguaje literal, simple, sin dobles sentidos ni metáforas.
- Frases cortas, tono calmo y amable.
- Nunca las palabras "perdido"/"muerto" (ni sus variantes de género y
  número). Preferir "apagado", "jugando a las escondidas".
- El texto lo narra Lumi o Bip.
- Todo texto en español, incluidos los prompts, va con tildes y eñes.
  Eso incluye los comentarios y docstrings del código.

## Arquitectura de agentes (pipeline editorial)
- Guionista (agente, produce): recibe una idea suelta, devuelve
  tarjeta de misión + 2-3 pasos con pista/opciones/índice correcto +
  resolución + bitácora + lista de hechos categóricos.
- Validador de forma (validador/guion.py, función pura, sin red): revisa
  que el JSON del guion tenga la forma esperada. Corre antes de recorrer
  o revisar un guion; si falla, el guion no se recorre. Vive en
  validador/, no en evals/: no consume cuota y lo corre el CI.
- Divulgador científico (agente, evalúa): valida cada hecho del guion
  contra Doc/catalogo-de-hechos.md (hechos confirmados) y usa
  Doc/fuentes-oficiales-universo.md como lista de fuentes donde
  verificar. Ambos se leen en agents/fuentes.py. Hecho simple →
  aprobado o no_verificable. Superlativo o comparación → siempre a
  revisión humana, esté o no respaldado — el riesgo ahí es de matiz
  científico, no de dato mal escrito.
- Juez de estilo (agente, evalúa): chequeo aparte, independiente del
  guionista y del divulgador, que valida solo la regla de lenguaje
  literal de arriba. No opina de precisión científica. Corre a mano
  (evals/estilo.py), no dentro de main.py.
- Experto en autismo y Docente de nivel inicial: humanos por ahora
  (Facundo). No automatizar — no hay fuente documentada real todavía.

## Specs
- specs/ tiene un archivo por agente (contrato de input/output, reglas
  de comportamiento). Si cambia el comportamiento de un agente a
  propósito, actualizá su spec en el mismo commit. Si no cambia el
  comportamiento, no toques la spec.

## Stack
- Agentes en Python. Proveedor del modelo: en transición. El código usa
  Gemini (SDK `google-genai`); Groq (SDK `groq`, modelo
  `llama-3.3-70b-versatile`) está en evaluación. La constante del
  modelo vive en agents/client.py, no repetida en cada script.
- agents/ — cliente y lógica de cada agente.
- validador/ — validadores de forma, sin red: guion.py, paquete.py, svg.py, foto.py y la
  entrada `python -m validador <ruta>` (un guion o una carpeta de misión). No vive en evals/.
- publicar/ — arma la carpeta del sitio web, sin red:
  `python -m publicar <salida>`. Copia solo lo permitido (ADR 0003).
- voces/ — genera los audios con ElevenLabs: `python -m voces <carpeta>`
  cuenta sin red; con `--generar` consume créditos y no corre solo.
- evals/ — evals con llamado real al modelo (run_guionista.py,
  run_divulgador.py, estilo.py). Consumen cuota — no corren solos.
- tests/ — tests unitarios sin red (validación de forma del JSON).
  Corren solos en cada edición (ver hook).

## Fuentes
- Doc/catalogo-de-hechos.md es el registro de hechos confirmados. Un
  hecho entra al contenido del juego solo si está en el catálogo.
- Doc/fuentes-oficiales-universo.md es la lista de fuentes donde verificar
  un hecho nuevo. Un hecho nuevo se verifica ahí y, recién entonces, se
  agrega al catálogo.

## Flujo de desarrollo
- Los tests de tests/ corren solos (hook PostToolUse) en cada edición
  — no los ignores si fallan, arreglalos antes de seguir.
- Los evals con red (evals/run_*.py, evals/estilo.py) NO corren solos.
  Corrélos a mano antes de cerrar la tarea, uno por agente tocado.
- Antes de implementar, el cambio tiene que tener un plan aprobado por
  Facundo si: toca más de un archivo en agents/ o evals/, cambia la
  firma de una función existente, agrega o saca una dependencia, o
  toca algo descripto en specs/. Un typo, un mensaje de error o un
  comentario no lo necesitan.
  - En una sesión interactiva, el plan es plan mode (Shift+Tab).
  - En un ticket que salió de /to-tickets, el ticket es el plan
    aprobado. Si al implementarlo aparece un cambio que no está en el
    ticket y cae en alguno de los casos de arriba, no lo hagas:
    dejalo anotado en el resumen final para que Facundo decida.
- El mensaje referencia el ticket (#N) o la spec que motivó el cambio.
- El CI (GitHub Actions) corre pytest y el validador en cada PR a `main`.
  No se pushea directo a `main` ni se mergea un PR con el CI en rojo. La
  rama no se puede proteger en la cuenta Free con repo privado; antes de
  aceptar misiones de otras personas hay que activar la protección real
  (repo público o GitHub Pro).

## Agent skills

### Issue tracker

Las issues viven en GitHub Issues (fbarrile/pistas-espaciales), con el
CLI `gh`. Ver `docs/agents/issue-tracker.md`.

### Triage labels

Etiquetas por defecto: needs-triage, needs-info, ready-for-agent,
ready-for-human, wontfix. Ver `docs/agents/triage-labels.md`.

### Domain docs

Un solo contexto: `GLOSSARY.md` y `docs/adr/` en la raíz. Ver
`docs/agents/domain.md`.