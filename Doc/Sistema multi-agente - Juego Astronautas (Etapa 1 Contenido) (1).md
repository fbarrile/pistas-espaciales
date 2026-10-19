# Sistema multi-agente — Juego Astronautas (Etapa 1: Contenido)

Sep 23, 2026 · @Facundo

## Contexto y objetivo

Este documento consolida el diseño de un sistema multi-agente para *Juego Astronautas* (Pistas Espaciales), un juego de deducción espacial para chicos desde los 4 años, con foco en accesibilidad para el espectro autista.

El objetivo real detrás de este proyecto no es solo terminar el juego: es aprender a diseñar y operar un sistema multi-agente de punta a punta, usando el desarrollo del juego como vehículo concreto. Facundo es, por ahora, el único humano en el loop.

Este documento cubre únicamente la **Etapa 1: producción y validación de contenido** (guiones, misiones, diseño). La Etapa 2 (traducir ese contenido a software jugable) queda fuera de alcance por ahora, ver la sección de próximos pasos.

## Las dos etapas y la frontera entre ellas

El flujo completo del proyecto se separa en dos etapas con distinto ritmo, distinto tipo de falla, y distinta gente (humana o agente) mirando cada una:

1. **Contenido** — llevar la idea a algo concreto y validado: guiones, misiones, diseño visual, datos.
2. **Desarrollo** — traducir ese contenido validado en software jugable: historias de ingeniería, arquitectura, implementación.

La frontera entre las dos etapas es un gate de calidad, no un traspaso automático: nada pasa de Contenido a Desarrollo sin haber sido aprobado por la cadena de evaluadores de la Etapa 1 (ver siguiente sección). Este documento cubre en detalle solo la Etapa 1.

## Roles de la Etapa 1

| Rol | Tipo | Qué hace |
| --- | --- | --- |
| Guionista | Agente, produce | Escribe guiones de Bip, Lumi, misiones e instrucciones |
| Diseño | Agente, produce | Define estética, pictogramas, ilustraciones |
| Divulgador científico | Agente, evalúa | Valida datos contra fuentes reales (NASA, ESA, CONAE, enciclopedias científicas — a definir) |
| Experto en autismo | Humano, evalúa | Revisa estímulos, narrativa y pictogramas contra necesidades del espectro autista |
| Docente de nivel inicial | Humano, evalúa | Revisa si el contenido es interpretable por chicos de nivel inicial (órdenes, secuencias) |

**Por qué autismo y docencia son humanos, por ahora:** el PRD actual, incluidos sus pilares de diseño ("previsible, claro, amable"), fue generado por una IA sin validación de un experto real todavía. No existe hoy una fuente documentada y confiable contra la cual un agente evaluador pueda juzgar con criterio, a diferencia del divulgador científico, que sí tiene fuentes externas verificables. Automatizar estos dos roles sin esa fuente daría una ilusión de confiabilidad, no confiabilidad real (ver *Catálogo de criterio* más abajo para el plan de cómo se construye esa fuente con el tiempo).

## Flujo de evaluación en cadena

Guionista / Diseño → Divulgador científico (agente) → Experto en autismo (humano) → Docente de nivel inicial (humano) → aprobado, pasa a Etapa 2

**Orden por costo, de más barato a más caro:** el agente evalúa primero porque es rápido y no consume tiempo humano. Solo si los datos son correctos pasa a revisión humana, para no gastar el tiempo escaso de una persona en contenido que ya tiene un error de base.

**Entre los dos humanos, autismo antes que docencia:** el criterio de accesibilidad para el espectro autista es más restrictivo y tiene más probabilidad de rechazar contenido que el criterio pedagógico general. Conviene que actúe primero para no gastar el tiempo del docente revisando algo que el experto en autismo iba a frenar de todas formas.

Este es el mismo principio que un test unitario corriendo antes que un test end-to-end en un pipeline de CI: lo barato y rápido filtra primero, lo caro y lento revisa después, solo lo que ya pasó el filtro anterior.

## Manejo de rechazos

Por ahora, el feedback de cada evaluador (agente o humano) pasa por un chequeo humano único: Facundo. Es él quien interpreta el rechazo y decide el siguiente paso, en vez de que el sistema reintente automáticamente con el guionista o el diseño.

Es una decisión deliberadamente conservadora para esta etapa del proyecto: el sistema no tiene todavía suficiente criterio documentado como para resolver rechazos sin supervisión. A medida que el catálogo de criterio (ver abajo) madure, este punto de control se puede ir corriendo.

## Catálogo de criterio

Cada rechazo real de un evaluador humano (autismo, docencia) se registra y se convierte en insumo para ir construyendo, con el tiempo, la fuente documentada que hoy no existe. La fuente de verdad no nace completa: se construye caso por caso con evidencia real.

A medida que ese catálogo crezca y se vuelva confiable, la frontera de automatización se puede correr: en vez de que el experto en autismo revise cada guion desde cero, podría revisar solo los casos donde el catálogo todavía no tiene una respuesta clara.

## Patrones de arquitectura identificados

- **Evaluator-optimizer en cadena:** tres evaluadores en serie, cada uno con un criterio distinto, ordenados de barato a caro.
- **Regla de negocio externalizada:** el criterio de cada evaluador no vive implícito en un prompt, sino que se documenta aparte y se audita (cuando existe fuente real).
- **Punto de control humano móvil:** el nivel de automatización no es fijo, se corre a medida que el catálogo de criterio gana evidencia.

**Lo que falta resolver todavía:**

- Criterios de aceptación del divulgador científico, ya cerrados: consulta las fuentes de la pestaña Catálogo de fuentes.
- Regla de validación: hecho categórico simple aprobado si aparece confirmado, no verificable si no aparece en ninguna fuente.
- Superlativo o comparación va siempre a revisión humana, respaldado o no, porque el riesgo es de matiz científico.
- Investigación de fuentes reales documentadas para autismo y pedagogía de nivel inicial, antes de poder diseñar esos dos evaluadores como agentes.
- El diseño completo de la Etapa 2 (Product manager, Arquitecto, Desarrollo), todavía sin abordar.

## Próximos pasos

1. Diseñar la Etapa 2: roles de Product manager, Arquitecto y Desarrollo, y cómo se relaciona con la Etapa 1.
2. Investigar fuentes documentadas reales para accesibilidad en autismo y pedagogía de nivel inicial (guías de diseño, estándares de comunicación aumentativa, currícula), para poder eventualmente convertir esos dos roles humanos en evaluadores agente.
3. Definir las fuentes concretas contra las que valida el divulgador científico.
