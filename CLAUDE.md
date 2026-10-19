# Pistas Espaciales — Juego Astronautas

## Qué es esto
Juego de deducción espacial para chicos desde los 4 años, con foco en
accesibilidad para el espectro autista. Diseño completo en PRD.md y
Misiones del MVP.md.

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

## Arquitectura de agentes (Etapa 1: contenido)
- Guionista (agente, produce): recibe una idea suelta, devuelve
  tarjeta de misión + 2-3 pasos con pista/opciones/índice correcto +
  resolución + bitácora + lista de hechos categóricos.
- Divulgador científico (agente, evalúa): valida cada hecho del guion
  contra fuentes-oficiales-universo.md. Hecho simple → aprobado o
  no_verificable. Superlativo o comparación → siempre a revisión
  humana, esté o no respaldado — el riesgo ahí es de matiz científico,
  no de dato mal escrito.
- Juez de estilo (agente, evalúa): chequeo aparte, independiente del
  guionista y del divulgador, que valida solo la regla de lenguaje
  literal de arriba. No opina de precisión científica.
- Experto en autismo y Docente de nivel inicial: humanos por ahora
  (Facundo). No automatizar — no hay fuente documentada real todavía.

## Specs
- specs/ tiene un archivo por agente (contrato de input/output, reglas
  de comportamiento). Si cambia el comportamiento de un agente a
  propósito, actualizá su spec en el mismo commit. Si no cambia el
  comportamiento, no toques la spec.

## Stack
- Agentes en Python. Proveedor del modelo: Groq (SDK `groq`), modelo
  `llama-3.3-70b-versatile`. La constante del modelo vive en
  agents/client.py, no repetida en cada script.
- agents/ — cliente y lógica de cada agente.
- evals/ — evals con llamado real al modelo (run_guionista.py,
  run_divulgador.py, estilo.py). Consumen cuota — no corren solos.
- tests/ — tests unitarios sin red (validación de forma del JSON).
  Corren solos en cada edición (ver hook).

## Fuentes
- fuentes-oficiales-universo.md son las únicas fuentes válidas para el
  divulgador científico. No inventar datos aunque suenen razonables.

## Flujo de desarrollo
- Los tests de tests/ corren solos (hook PostToolUse) en cada edición
  — no los ignores si fallan, arreglalos antes de seguir.
- Los evals con red (evals/run_*.py, evals/estilo.py) NO corren solos.
  Corrélos a mano antes de cerrar la tarea, uno por agente tocado.
- Entrá en plan mode vos mismo (Shift+Tab) antes de pedir una tarea si
  el cambio: toca más de un archivo en agents/ o evals/, cambia la
  firma de una función existente, agrega o saca una dependencia, o
  toca algo descripto en specs/. Un typo, un mensaje de error o un
  comentario no lo necesitan.
- Commit con mensaje que referencia qué spec motivó el cambio, no solo
  "fix" o "update".