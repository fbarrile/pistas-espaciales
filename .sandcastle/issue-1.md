title:	Misión 1 jugable de punta a punta en tres etapas (Inicio · Pistas · Llegada)
state:	OPEN
author:	fbarrile (Facundo)
labels:	
comments:	0
assignees:	
projects:	
milestone:	
issue-type:	
parent:	
sub-issues:	fbarrile/pistas-espaciales#2, fbarrile/pistas-espaciales#3, fbarrile/pistas-espaciales#4, fbarrile/pistas-espaciales#5, fbarrile/pistas-espaciales#6, fbarrile/pistas-espaciales#7, fbarrile/pistas-espaciales#9
sub-issues-completed:	2/7
blocked-by:	
blocking:	
number:	1
--
## Problem Statement

Facundo quiere probar con chicos de 4 años, incluidos chicos del espectro autista, si la cadena de preguntas estilo Carmen Sandiego se entiende y se disfruta. Hoy no hay forma de jugar una misión. Lo único "jugable" es un recorrido por consola de un guion que el guionista genera en el momento, así que cada partida es distinta y necesita internet. Además, el contenido sigue el formato viejo: un único mensaje de error por paso, 2 opciones o más y nada de Inicio ni Llegada. El divulgador y el juez de estilo solo revisan una parte del texto que va a escuchar el chico.

## Solution

La Misión 1, "La primera foto del satélite", se puede jugar de punta a punta en el navegador de una tablet, con las tres etapas del ADR 0001: **Inicio · Pistas · Llegada**. El contenido sale de un archivo de misión fijo y revisado, no de un llamado al modelo. El pipeline de contenido (guionista, divulgador, juez de estilo) se actualiza al contrato nuevo:

- cada **paso** tiene una **pista**, 3 **opciones** y una sola correcta;
- cada opción trae su propia **devolución**;
- el divulgador y el juez revisan la misión completa.

## User Stories

1. Como astronauta, quiero escuchar mi nombre al empezar, para saber que la misión es para mí.
2. Como adulto acompañante, quiero tipear el nombre del chico antes de empezar, para que el juego lo llame por su nombre.
3. Como astronauta, quiero que Lumi me cuente el objetivo de la misión al principio, para saber qué tengo que hacer.
4. Como astronauta, quiero ver el tipo de misión (Foto) con su pictograma en el Inicio, para reconocer qué clase de encargo es.
5. Como astronauta, quiero que Bip me presente la nave en el Inicio, para conocer en qué viajo.
6. Como astronauta, quiero un aviso antes del despegue ("En un ratito vamos a despegar"), para que no me tome por sorpresa.
7. Como astronauta, quiero tocar DESPEGAR yo, para poner la misión en marcha.
8. Como astronauta sensible al sonido, quiero que el sonido del despegue sea suave, para no asustarme.
9. Como adulto acompañante, quiero poder silenciar el sonido del despegue, para adaptarlo al chico.
10. Como adulto acompañante, quiero que la cuenta regresiva sea opcional, para evitarla si genera ansiedad.
11. Como astronauta, quiero ver la ruta de la nave siempre en el mismo lugar, para saber dónde estoy y cuánto falta.
12. Como astronauta, quiero que la ruta empiece en la plataforma de despegue, tenga un punto por cada paso y termine en el pictograma de la cámara, para anticipar toda la misión.
13. Como astronauta, quiero que el final de la ruta muestre qué voy a hacer y no adónde voy, para que la respuesta no se adelante.
14. Como astronauta, quiero escuchar la pista de cada paso narrada por Bip, para no depender de saber leer.
15. Como astronauta, quiero ver la pista escrita en mayúscula de imprenta, para ir familiarizándome con las letras.
16. Como astronauta, quiero ver 3 opciones grandes y separadas en cada paso, para poder tocarlas sin equivocarme de botón.
17. Como astronauta, quiero escuchar cada opción si la toco o si se lee en voz alta, para saber qué dice.
18. Como astronauta, quiero tocar un botón REPETIR, siempre en el mismo lugar, para volver a escuchar la pista.
19. Como astronauta, quiero que al elegir bien Bip me lo confirme con su devolución, para saber que acerté y por qué.
20. Como astronauta, quiero que al elegir bien la nave avance un tramo en la ruta, para ver que me acerco al destino.
21. Como astronauta, quiero que la vista de la Tierra se acerque despacio con cada acierto (planeta → Sudamérica → Argentina), para sentir que las preguntas me llevan al destino.
22. Como astronauta, quiero que al elegir una opción incorrecta Bip me cuente algo real de esa opción, para aprender algo del error.
23. Como astronauta, quiero que la opción incorrecta que elegí se ponga gris pero quede en la pantalla, para entender qué pasó sin que la pantalla cambie de golpe.
24. Como astronauta del espectro, quiero que un error no tenga cruces rojas, sonidos de error ni animaciones fuertes, para no angustiarme.
25. Como astronauta, quiero poder volver a elegir todas las veces que quiera, para que nunca haya derrota.
26. Como astronauta, quiero quedarme en el mismo paso después de un error, para no perder lo que ya hice.
27. Como astronauta, quiero que no haya tiempo límite en ningún paso, para pensar a mi ritmo.
28. Como astronauta, quiero tocar el botón de la cámara en la Llegada, para cumplir el encargo yo.
29. Como astronauta, quiero ver la primera foto del satélite (Argentina) y escuchar el cierre, para saber que la misión salió bien.
30. Como astronauta, quiero que en la Llegada Bip me cuente por qué vinimos en el Falcon 9, para entender la elección de la nave sin que se adelante el destino.
31. Como astronauta, quiero ver la figurita al final con su palabra escrita, para quedarme con algo aprendido.
32. Como astronauta, quiero que la misión termine con un cierre claro y no empiece otra sola, para saber que terminó.
33. Como adulto acompañante, quiero que todos los botones midan al menos 60 px, para que un chico de 4 años los pueda tocar.
34. Como adulto acompañante, quiero que no haya destellos de más de 3 por segundo, para cuidar a chicos sensibles.
35. Como adulto acompañante, quiero que el juego funcione en el navegador de una tablet sin instalar nada, para probarlo en el jardín o en casa.
36. Como adulto acompañante, quiero que la misión dure entre 5 y 7 minutos, para que entre en una sesión corta.
37. Como adulto acompañante, quiero que la voz se entienda aunque sea sintética, para no tener que leer todo yo. Si no se entiende, quiero poder leer yo el texto que aparece en pantalla.
38. Como autor de contenido, quiero que la misión salga de un archivo de datos fijo, para que todos los chicos jueguen exactamente lo mismo y lo pueda revisar antes.
39. Como autor de contenido, quiero editar los textos de la misión sin tocar el código del juego, para corregir el contenido rápido.
40. Como autor de contenido, quiero que el guionista genere los pasos con el formato nuevo (3 opciones con devolución cada una), para armar la misión sin escribirlos a mano.
41. Como autor de contenido, quiero que un validador me diga si un archivo de misión está mal formado (falta una etapa, un paso tiene 2 opciones, hay dos opciones correctas, falta una devolución), para no descubrirlo jugando.
42. Como autor de contenido, quiero que el divulgador revise la misión completa (Inicio, pistas, devoluciones, Llegada y figurita), para que ningún dato entre sin validar.
43. Como autor de contenido, quiero que el divulgador me avise si una opción incorrecta también cumple la pista de su paso (por ejemplo, Uruguay también tiene un sol en la bandera), para no decirle "no" a un chico que razonó bien.
44. Como autor de contenido, quiero que el juez de estilo revise todo el texto narrado de la misión, incluidas las devoluciones, el Inicio y la Llegada, para que se cumpla la regla de lenguaje literal en todo.
45. Como autor de contenido, quiero marcar un dato como pendiente de verificar (Falcon 9 / SAOCOM) y aun así jugar el prototipo, para no frenar la prueba por un solo dato.
46. Como autor de contenido, quiero que el recorrido por consola siga funcionando con el formato nuevo, para revisar rápido un borrador del guionista.
47. Como autor de contenido, quiero que las specs del guionista y del divulgador describan el contrato nuevo, para que el próximo cambio tenga contra qué compararse.

## Implementation Decisions

**Contrato del archivo de misión (nuevo, punto central del cambio)**

- Una misión tiene identificación (número, título, tipo, destino, nave) y sus tres etapas.
- **Inicio:** el texto del objetivo (narra Lumi), el texto de la nave (narra Bip) y el porqué de la nave, aparte. Ese porqué se narra en la Llegada cuando adelantaría el destino, como pasa en la Misión 1.
- **Pistas:** una lista de 2 a 3 pasos. Cada paso tiene su pista y exactamente 3 opciones. Cada opción tiene su texto y su devolución. El paso indica una sola opción correcta, por índice.
- **Llegada:** la acción del chico (en la Misión 1, tocar la cámara), el texto de cierre y la figurita (nombre, palabra y dato para el álbum).
- Las palabras nuevas de la misión y la lista de hechos que afirma, cada uno con su estado de verificación (por ejemplo, pendiente o verificado).
- Los textos usan el marcador `[nombre]`, que el juego reemplaza por el nombre que tipea el adulto.
- No hay "mensaje de error" ni "pista extra": la devolución de cada opción ocupa ese lugar (ADR 0001, GLOSSARY).

**Validador**

- Es una función pura y sin red: recibe una misión y devuelve una lista de errores (vacía si es válida).
- Extiende el validador de guion que ya existe. La salida del guionista se valida con las mismas reglas de paso: 3 opciones exactas, una devolución no vacía por opción e índice correcto entero y en rango.

**Guionista**

- El contrato de salida cambia. Cada opción del paso pasa a ser un objeto con texto y devolución, y desaparecen `mensaje_acierto` y `mensaje_error`.
- El prompt pide exactamente 3 opciones, una sola correcta, y que ninguna opción incorrecta cumpla la pista.
- Para cada opción incorrecta, pide una devolución con un dato real sobre esa opción que la diferencie de la pista.
- El guionista sigue produciendo solo tarjeta, pasos, resolución, bitácora y hechos. El Inicio y la Llegada de la Misión 1 se escriben a mano a partir de "Misiones del MVP".

**Divulgador científico**

- Recibe la misión completa, no solo el guion.
- Regla nueva: en cada paso, cruza cada opción incorrecta contra la pista de ese paso y las fuentes, y reporta las opciones que también la cumplen.
- La respuesta pasa a ser un objeto con dos listas: los veredictos de hechos (misma forma y mismas reglas que hoy) y las opciones que cumplen la pista (paso, opción y motivo).
- Las reglas actuales no cambian. Un hecho simple es `aprobado` o `no_verificable`. Un superlativo o una comparación va siempre a `revision_humana`.

**Juez de estilo**

- Revisa todo el texto narrado de la misión: el objetivo y la nave del Inicio, las pistas, las devoluciones, el cierre de la Llegada y el dato de la figurita.
- Sigue juzgando solo la regla de lenguaje literal, sin opinar de ciencia.

**Recorrido por consola**

- Se adapta al contrato nuevo: al elegir una opción, muestra su devolución, y si es incorrecta, repite el paso.

**Contenido de la Misión 1**

- Se arma un único archivo de misión con el Inicio y la Llegada de "Misiones del MVP".
- Los 2 pasos salen del borrador del guionista, sin edición humana: continente (Sudamérica / Europa / Asia) y país, por la bandera (Argentina / Brasil / Colombia).
- El dato del Falcon 9 y los SAOCOM va como pendiente de verificar.
- El archivo se congela después de pasar el validador, el divulgador y el juez.
- Este contenido es provisional. Se congela solo para esta prueba, cuyo objetivo es validar la estructura del juego. Los guiones se revisan después.

**Prototipo web**

- HTML, CSS y JS estáticos, sin build ni dependencias. Lee el archivo de misión.
- Se sirve con un servidor local estático, porque el navegador no deja leer un archivo local por fetch.
- Pantallas: nombre → Inicio (objetivo, nave, aviso, DESPEGAR) → un paso por vez → Llegada (cámara, foto, cierre, figurita) → fin.
- La ruta es la agenda visual: una sola línea arriba, siempre visible. Va de la plataforma, pasa por un punto por paso y termina en el pictograma del encargo. La nave avanza un tramo por cada acierto.
- La vista de la Tierra hace un zoom lento por cada acierto, con animación suave.
- Si el chico elige una opción incorrecta: se narra su devolución, la opción queda en gris y se puede volver a elegir sin límite. No hay cruces, sonidos de error ni temporizadores.
- La voz es la síntesis de voz del navegador, en español (rioplatense si está disponible; si no, otro español).
- Botón REPETIR fijo. Toda la letra en mayúscula de imprenta. Botones de al menos 60 px. Sonido del despegue suave y silenciable. Cuenta regresiva opcional.
- Los pictogramas son placeholders (emojis o formas simples), no los definitivos.

**Specs y documentación**

- Se crean las specs del guionista y del divulgador con el contrato nuevo, en el mismo commit que cambia su comportamiento, como pide CLAUDE.md.
- El README se actualiza: tres etapas, cómo correr el prototipo y el formato nuevo.

## Testing Decisions

- Un buen test prueba comportamiento externo (qué errores devuelve el validador, qué texto llega al prompt), no la forma interna de las funciones. Los tests de `tests/` no usan red y corren solos en cada edición.
- **Validador de misión (el punto de prueba principal):**
  - una misión válida no tiene errores;
  - falla si falta cada etapa, si hay menos de 2 o más de 3 pasos, si un paso tiene 2 o 4 opciones, si falta la devolución de una opción, si el índice correcto está fuera de rango o no es entero, o si falta el texto de la figurita;
  - no modifica la misión que recibe.
  - Además, un test verifica que el archivo real de la Misión 1 pasa el validador.
  - Antecedente: los tests actuales del validador de guion.
- **Texto que llega al divulgador y al juez:**
  - el prompt del divulgador incluye los textos del Inicio, las devoluciones y la Llegada;
  - lo que revisa el juez incluye todos los campos narrados de la misión y excluye lo que no se narra.
  - Antecedente: los tests actuales de los prompts y del juez de estilo, con un cliente falso que cuenta llamados.
- **Evals con red (se corren a mano, uno por agente tocado):**
  - en el divulgador se suma un caso con una opción incorrecta que cumple la pista (Uruguay en el paso de la bandera), que tiene que aparecer reportada;
  - el eval del guionista valida el formato nuevo;
  - el juez se corre sobre el archivo de la Misión 1.
- **El prototipo web no tiene tests automáticos.** Solo lee el archivo, que ya está validado, y se prueba jugándolo de punta a punta en una tablet. Testear la lógica en JS exigiría sumar Node y un test runner a un prototipo descartable.

## Out of Scope

- Las Misiones 2 a 5. Siguen en el formato anterior y pendientes de pasar a tres etapas.
- Programar la ruta (flechas o bloques), que salió del MVP según el ADR 0001.
- Álbum, enciclopedia, cuaderno de preguntas y Bip responde.
- Modo grupal (las frases con "ustedes", los roles), modo "Leamos juntos", pausa y guardado, rincón tranquilo, panel y ajustes del adulto, y límite de tiempo.
- Voz grabada por una persona, nombre grabado, pictogramas definitivos y arte final.
- Resaltado de palabras durante la narración.
- Unity, Godot o una app instalable.
- El desfase entre CLAUDE.md (Groq) y el código (Gemini).
- La frase del PRD donde dice que Lumi "es quien se perdió".

## Further Notes

- Vocabulario: GLOSSARY.md (Misión, Etapa, Inicio, Pistas, Llegada, Ruta, Paso, Pista, Opción, Devolución). Decisión de estructura: ADR 0001.
- Flujo del contenido de la Misión 1: borrador del guionista → validador, divulgador y juez → archivo congelado.
- El dato del Falcon 9 y los SAOCOM se puede jugar en el prototipo, pero no mostrar a chicos reales hasta verificarlo con la CONAE.
- El contenido de la Misión 1 se puede construir y jugar internamente sin revisión humana, pero no se muestra a chicos reales hasta que Facundo lo revise. Esa revisión no es parte del alcance de este spec.
- Hay que revisar con el divulgador si "arriba" y "abajo" de la Tierra (paso 1) son literales para un chico de 4 años.
- Según CLAUDE.md, este cambio necesita un plan aprobado por Facundo antes de implementarse: toca varios archivos de agentes y evals, cambia el contrato del guionista y toca lo que describen las specs. En una sesión interactiva, el plan es plan mode. Si la spec se parte con /to-tickets, cada ticket es el plan aprobado.

- El motor y las misiones viven en este mismo repo, en `juego/` y `misiones/` (ADR 0003). El servidor local es para desarrollar; publicar el juego en internet es el #11.
