# Misiones del MVP

Las cinco misiones del MVP van de lo más cercano a lo más lejano: la Tierra, la Estación Espacial, la Luna, Marte y una luna de Júpiter. Todas siguen las tres etapas del PRD: Inicio, Pistas y Llegada (ver [ADR 0001](../docs/adr/0001-tres-etapas.md)). En la etapa Pistas hay una cadena de 2 o 3 pasos: cada paso tiene una pista y 3 opciones, y una sola es correcta. Cada opción trae su devolución.

La Misión 1 ya está escrita en el formato nuevo. Las Misiones 2 a 5 siguen en el formato anterior (seis pasos, pista extra, 2 opciones) y están pendientes de pasar a tres etapas.

Los textos entre comillas son los que narra el juego; están escritos para nivel 1. En ellos, \[nombre\] es el nombre de la persona o del equipo, y las frases con "vos" se graban también con "ustedes" para el modo grupal.

## Misión 1: La primera foto del satélite

El o la astronauta lleva al espacio un satélite que saca fotos, y la primera foto tiene que ser de nuestro país. Las dos ideas se combinan: el satélite es el motivo y la foto de Argentina es el lugar a encontrar.

**Tipo:** Foto · **Destino:** la órbita de la Tierra, sobre Argentina · **Nave:** cohete Falcon 9 · **Pasos:** 2 · **Duración:** 5 a 7 minutos

**Ruta:** despegue → paso 1 → paso 2 → pictograma de la cámara (el encargo, no el destino).

**Etapa 1: Inicio**

Objetivo (narra Lumi):

> "Hola, \[nombre\]. Hoy vamos a llevar un satélite al espacio. Un satélite es una máquina que da vueltas alrededor de la Tierra. Este satélite saca fotos. Su primera foto tiene que ser de nuestro país. Vamos a responder preguntas para encontrarlo."

Nave (narra Bip):

> "Vamos en el cohete Falcon 9. Un cohete sirve para subir cosas al espacio. En un ratito vamos a despegar."

El chico toca DESPEGAR. El porqué de esta nave se cuenta en la Llegada (ver notas).

**Etapa 2: Pistas** (narra Bip) · *borrador: lo reescribe el guionista; Facundo lo revisa antes de mostrarlo a chicos*

En cada acierto la nave avanza un tramo en la ruta y la vista de la Tierra se acerca despacio: planeta → Sudamérica → Argentina.

*Paso 1: el continente*

> Pista: "Nuestro país está en la parte de abajo de la Tierra. Cerca hay mucho hielo y pingüinos. ¿Dónde está nuestro país?"

| Opción | Devolución |
| --- | --- |
| SUDAMÉRICA ✓ | "¡Sí! Nuestro país está en Sudamérica. Sudamérica está en la parte de abajo de la Tierra." |
| EUROPA | "Europa está en la parte de arriba de la Tierra. Nuestro país está en la parte de abajo." |
| ASIA | "Casi toda Asia está en la parte de arriba de la Tierra. Nuestro país está en la parte de abajo." |

*Paso 2: el país*

> Pista: "La bandera de nuestro país es celeste y blanca. En el medio tiene un sol. ¿Cuál es nuestro país?"

| Opción | Devolución |
| --- | --- |
| ARGENTINA ✓ | "¡Sí! Es Argentina. La bandera de Argentina es celeste y blanca, con un sol." |
| BRASIL | "La bandera de Brasil es verde, amarilla y azul. No tiene un sol." |
| COLOMBIA | "La bandera de Colombia es amarilla, azul y roja. No tiene un sol." |

**Etapa 3: Llegada**

El satélite se separa del cohete y el chico toca el botón de la cámara.

> "El satélite ya da vueltas alrededor de la Tierra. ¡Mirá su primera foto! Es Argentina. Este satélite ayuda a las personas que cultivan alimentos a saber si el suelo tiene agua."
>
> "¿Sabés por qué vinimos en este cohete? Porque el Falcon 9 llevó al espacio a los satélites argentinos SAOCOM."

**Figuritas:** el satélite SAOCOM y el cohete Falcon 9. Dato para el álbum: *"Los satélites SAOCOM son argentinos. Miden el agua que hay en el suelo."*

**Palabras nuevas:** SATÉLITE, FOTO, ARGENTINA, HIELO, SOL (pendiente de validar).

**Notas:**

- Hay un aviso antes del despegue. El sonido del cohete es suave y se puede silenciar; la cuenta regresiva es opcional.
- El porqué del Falcon 9 ("satélites argentinos") adelanta la respuesta del paso 2. Por eso se cuenta en la Llegada y no en el Inicio.
- Ninguna opción incorrecta cumple la pista de su paso. Por eso salieron estas pistas del formato anterior: "montañas muy altas" (África, Europa y Colombia también tienen), "río muy ancho" (Egipto tiene el Nilo) y "hielo y pingüinos" como pista de país (Chile también). Uruguay no puede ser opción del paso 2: su bandera también es celeste y blanca, con un sol.
- "Arriba" y "abajo" de la Tierra se refieren a cómo se ve en la pantalla, con el norte arriba. Hay que revisarlo con el divulgador.
- "La tierra" se cambió por "el suelo", para no confundirla con la Tierra, el planeta.
- El dato del Falcon 9 y los SAOCOM está pendiente de verificar. Se puede jugar en el prototipo, pero no mostrar a chicos hasta verificarlo.
- El país debería ser configurable si el juego se usa fuera de Argentina.
- El eclipse, el equinoccio y la salida del sol son difíciles de convertir en un lugar a encontrar y son abstractos a los 4 años. Quedan como figuritas o para misiones de niveles superiores.

## Misión 2: Fruta para la Estación Espacial

> Formato anterior, pendiente de pasar a tres etapas (ver [ADR 0001](../docs/adr/0001-tres-etapas.md)).

El o la astronauta lleva fruta fresca y dibujos de los chicos a Ana y Tomás, dos astronautas que viven en la Estación Espacial. Para eso tiene que encontrar la Estación Espacial entre las otras cosas que dan vueltas alrededor de la Tierra.

**Tipo:** Entrega · **Destino:** la Estación Espacial Internacional · **Nave:** Dragon de carga · **Duración:** 6 a 8 minutos

**1. Tarjeta de misión** (narra Lumi)

> "Ana y Tomás viven en la Estación Espacial. Son astronautas, como vos. Tienen ganas de comer fruta fresca. También les vamos a llevar dibujos de los chicos del jardín. La Estación Espacial da vueltas alrededor de la Tierra. Hay otras cosas que también dan vueltas. Busquemos pistas para encontrarla."

**2. Explorar** (Centro de Control)

| Objeto que toca | Pista narrada | Palabra |
| --- | --- | --- |
| Pelota de fútbol | "La Estación Espacial es muy grande. Es tan larga como una cancha de fútbol." | GRANDE |
| Maqueta de panel solar | "Tiene muchos paneles solares. Los paneles solares toman la luz del Sol para dar energía." | PANEL |
| Casco de astronauta | "Adentro de la Estación Espacial viven astronautas." | ASTRONAUTA |
| Pista extra, si hace falta | "De noche, desde la Tierra, se ve como una luz que se mueve en el cielo." | LUZ |

**3. Elegir destino:** en la pantalla del radar hay dos cosas que dan vueltas a la Tierra. Una es un satélite chico, con dos paneles. La otra es una estructura grande con muchos paneles y ventanas. Respuesta: ESTACIÓN.

**4. Conocer la nave**

> "Vamos en la nave Dragon. Esta nave lleva comida, agua y herramientas a la Estación Espacial. Se engancha a la Estación para que los astronautas puedan sacar las cosas."

**5. Programar la ruta:** 3 flechas para subir a la órbita y acercarse a la Estación.

**6. Cumplir la misión:** la Dragon se engancha a la Estación despacio. El chico toca la caja y Ana y Tomás sacan la fruta y pegan los dibujos en la pared.

> "Ana y Tomás recibieron la fruta y los dibujos. Ana y Tomás están contentos."

**Figuritas:** la Estación Espacial Internacional y la nave Dragon. Dato para el álbum: *"En la Estación Espacial las cosas flotan. Los astronautas duermen en bolsas de dormir atadas a la pared."*

**Palabras nuevas:** ESTACIÓN, FRUTA, ASTRONAUTA, PANEL, LUZ.

**Notas:**

- El enganche es lento y silencioso, sin alarmas ni luces que titilan.
- La cara de Ana y Tomás muestra alegría y la voz la nombra, como en todo el juego.
- Cambio respecto del PRD: la nave pasa de Crew Dragon a Dragon de carga, que es la versión que lleva provisiones.

## Misión 3: La cámara del Apolo 11

> Formato anterior, pendiente de pasar a tres etapas (ver [ADR 0001](../docs/adr/0001-tres-etapas.md)).

Los astronautas del Apolo 11 dejaron en la Luna sus cámaras de fotos, y el o la astronauta tiene que encontrar el lugar donde aterrizaron para rescatar una. La historia se apoya en un hecho real: dejaron las cámaras para que la nave pesara menos al volver y se trajeron solo los rollos de fotos. Por eso el juego dice "dejaron" y no "olvidaron": es más literal y es verdad.

**Tipo:** Rescate · **Destino:** el Mar de la Tranquilidad, en la Luna · **Nave:** Orion · **Duración:** 6 a 8 minutos

**1. Tarjeta de misión** (narra Lumi)

> "Hace mucho tiempo, en 1969, los astronautas del Apolo 11 fueron a la Luna. Dejaron su cámara de fotos allá, para que la nave pesara menos al volver. Hoy el museo quiere mostrarla. Busquemos pistas para encontrar el lugar donde aterrizaron."

**2. Explorar** (dentro de la nave, dando vueltas a la Luna)

| Objeto que toca | Pista narrada | Palabra |
| --- | --- | --- |
| Libro de historia | "Los astronautas bajaron en una parte de la Luna plana y oscura." | OSCURO |
| Cartel con el nombre | "El lugar se llama Mar de la Tranquilidad. Se llama mar, pero no tiene agua." | MAR |
| Bota de astronauta | "Ahí quedaron las huellas de sus botas. En la Luna no hay viento, por eso las huellas no se borran." | HUELLA |
| Pista extra, si hace falta | "Al lado de las huellas dejaron una bandera." | BANDERA |

**3. Elegir destino:** por la ventana se ven dos lugares de la Luna. Uno es una zona plana y oscura. El otro es un cráter grande y claro, rodeado de montañas. Respuesta: la zona plana y oscura (MAR).

**4. Conocer la nave**

> "Vamos en la nave Orion. Orion es la nave que hoy lleva personas de vuelta hacia la Luna."

**5. Programar la ruta:** 3 flechas para bajar de la órbita al lugar elegido.

**6. Cumplir la misión:** el chico sigue las huellas con toques (3 o 4 huellas) hasta encontrar la cámara, y la toca para guardarla.

> "Encontramos la cámara del Apolo 11. La cámara vuelve con nosotros. El museo está contento."

**Figuritas:** el Apolo 11 (con su historia narrada) y la nave Orion. Dato para el álbum: *"Neil Armstrong y Buzz Aldrin fueron las primeras personas que caminaron en la Luna, en 1969."*

**Palabras nuevas:** LUNA, MAR, HUELLA, CÁMARA, BANDERA.

**Notas:**

- "Mar" es una palabra con doble sentido: el juego siempre aclara que es un nombre y que ahí no hay agua.
- El alunizaje es lento, con aviso previo y sin sacudones fuertes.
- Cambio respecto del PRD: la nave de la Luna pasa a ser Orion, y el Apolo 11 aparece como la historia de la misión. Así el chico conoce la nave de 1969 y la de hoy.
- Los sitios de alunizaje del Apolo son patrimonio histórico. Si hace falta, el cierre puede cambiar a sacarle una foto a la cámara en lugar de llevársela.

## Misión 4: El rover sin batería

> Formato anterior, pendiente de pasar a tres etapas (ver [ADR 0001](../docs/adr/0001-tres-etapas.md)).

Un rover que explora Marte se quedó sin energía. El o la astronauta lo encuentra gracias a las últimas fotos que mandó, le limpia los paneles y le pone una batería nueva. El rover, Rodi, es un personaje del juego inspirado en los rovers reales Spirit y Opportunity, que funcionaban con paneles solares.

**Tipo:** Reparación (tipo nuevo) · **Destino:** al lado del volcán Monte Olimpo, en Marte · **Nave:** Mars 2020 · **Duración:** 7 a 9 minutos

**1. Tarjeta de misión** (narra Lumi)

> "Un rover es un robot con ruedas que explora Marte. El rover Rodi no manda mensajes desde hace unos días. Rodi está apagado porque se quedó sin batería. Hay que encontrarlo y ponerle una batería nueva. Miremos las últimas fotos que mandó."

**2. Explorar** (las últimas fotos de Rodi, en la pantalla del Centro de Control)

| Objeto que toca | Pista narrada | Palabra |
| --- | --- | --- |
| Foto 1 | "Rodi veía un volcán enorme. Es el volcán más grande del Sistema Solar." | VOLCÁN |
| Foto 2 | "Alrededor de Rodi hay polvo rojo y piedras." | ROJO |
| Foto 3 | "Los paneles solares de Rodi están tapados de polvo. Por eso no podían cargar la batería." | POLVO |
| Pista extra, si hace falta | "En el lugar donde está Rodi no hay hielo." | HIELO |

**3. Elegir destino:** en el mapa de Marte hay dos lugares marcados. Uno está al lado de un volcán gigante. El otro está en el polo, cubierto de hielo blanco. Respuesta: al lado del VOLCÁN.

**4. Conocer la nave**

> "Vamos en la nave Mars 2020. Esta nave llevó al rover Perseverance hasta Marte."

**5. Programar la ruta:** 3 flechas para aterrizar cerca del volcán.

**6. Cumplir la misión:** dos acciones con toques simples: tocar los paneles para limpiarlos y tocar la batería nueva para ponerla. Rodi se enciende, prende sus luces y hace un sonido suave.

> "Rodi tiene energía otra vez. Rodi está contento. Ahora puede seguir explorando Marte."

**Figuritas:** el rover (Rodi, con una ficha sobre los rovers reales) y la nave Mars 2020. Dato para el álbum: *"En la vida real, los rovers Spirit y Opportunity usaban paneles solares. A veces el viento de Marte les limpiaba el polvo."*

**Palabras nuevas:** MARTE, ROVER, VOLCÁN, POLVO, BATERÍA.

**Notas:**

- El rover está "apagado" o "sin energía", nunca "muerto". Es literal y no angustia.
- La ficha separa el juego de la realidad: *"Rodi es un rover del juego. Spirit, Opportunity y Perseverance son rovers de verdad."*
- Tipo de misión nuevo, Reparación: hay que sumarlo a la tabla de tipos del PRD, con su pictograma y su color.

## Misión 5: ¿Dónde está Lumi?

> Formato anterior, pendiente de pasar a tres etapas (ver [ADR 0001](../docs/adr/0001-tres-etapas.md)).

Es la misión final y la más larga. Lumi manda mensajes con pistas y el o la astronauta la sigue en tres partes, desde Marte hasta Europa, una luna de Júpiter. Para que no genere angustia, Lumi no está perdida: está jugando a las escondidas y quiere que la encuentren.

**Tipo:** Rescate · **Destino final:** Europa, una luna de Júpiter · **Nave:** Europa Clipper · **Duración:** 12 a 15 minutos, en 3 partes de unos 5 minutos, con guardado entre partes

**1. Tarjeta de misión** (narra Bip, porque Lumi no está)

> "Hoy Lumi no vino al Centro de Control. Mandó un mensaje: 'Estoy jugando a las escondidas en el espacio. Te voy a mandar pistas para que me encuentres.' Esta misión es más larga. Tiene tres partes."

La agenda visual muestra las tres partes. Cada parte repite los pasos explorar, elegir destino y programar la ruta.

**4. Conocer la nave** (una sola vez, al comienzo de la parte 1)

> "Vamos en la nave Europa Clipper. Es una nave que puede viajar muy, muy lejos."

El porqué completo se cuenta al final, para no adelantar el destino.

**Las tres partes**

| Parte | Mensaje de Lumi | Opciones de destino | Respuesta | Palabra |
| --- | --- | --- | --- | --- |
| 1 | "Pasé por un lugar con muchísimas rocas que dan vueltas alrededor del Sol." | Cinturón de asteroides o Venus (nubes amarillas) | Cinturón de asteroides | ROCA |
| 2 | "Ahora veo un planeta gigante, con rayas y una mancha roja." | Júpiter o Neptuno (azul) | Júpiter | JÚPITER |
| 3 | "Estoy en una luna de Júpiter. Es blanca, de hielo, y tiene rayas marrones." | Europa o Ío (amarilla, con volcanes) | Europa | EUROPA |

En cada parte, al tocar objetos, aparecen pistas extra. Por ejemplo, en la parte 2: *"La mancha roja de Júpiter es una tormenta más grande que la Tierra."*

**6. Cumplir la misión:** en Europa, el chico toca las grietas del hielo hasta que Lumi aparece.

> "¡Me encontraste, \[nombre\]! Lumi está contenta."
>
> "¿Sabés por qué vinimos en esta nave? Porque la Europa Clipper está viajando de verdad hacia Europa, para estudiar su hielo."

Después, Lumi y \[nombre\] vuelven juntos al Centro de Control.

**Cierre del MVP:** el álbum se muestra completo y Bip dice: *"Terminaste todas las misiones. Podés volver a jugarlas cuando quieras."* No hay intriga ni final abierto, para que el cierre sea claro.

**Figuritas:** Júpiter, Europa, el cinturón de asteroides y la nave Europa Clipper. Dato para el álbum: *"Debajo del hielo de Europa hay un océano de agua."*

**Palabras nuevas:** ROCA, JÚPITER, EUROPA, LUNA (repaso), HIELO (repaso).

**Notas:**

- "Escondidas" es un juego conocido: lo que podría angustiar (una amiga perdida) se vuelve un juego.
- Las partes se pueden jugar en días distintos; el juego retoma en la parte siguiente con un recordatorio: *"La última vez, Lumi estaba cerca de Júpiter."*
- Es la única misión que cambia la estructura (tres partes). Se anticipa al inicio y la agenda lo muestra todo el tiempo.

## Resumen

| # | Misión | Tipo | Destino | Nave | Palabras nuevas |
| --- | --- | --- | --- | --- | --- |
| 1 | La primera foto del satélite | Foto | Órbita de la Tierra, sobre Argentina | Falcon 9 | SATÉLITE, FOTO, ARGENTINA, HIELO, SOL |
| 2 | Fruta para la Estación Espacial | Entrega | Estación Espacial Internacional | Dragon de carga | ESTACIÓN, FRUTA, ASTRONAUTA, PANEL, LUZ |
| 3 | La cámara del Apolo 11 | Rescate | Mar de la Tranquilidad, Luna | Orion | LUNA, MAR, HUELLA, CÁMARA, BANDERA |
| 4 | El rover sin batería | Reparación | Monte Olimpo, Marte | Mars 2020 | MARTE, ROVER, VOLCÁN, POLVO, BATERÍA |
| 5 | ¿Dónde está Lumi? | Rescate | Europa, luna de Júpiter | Europa Clipper | ROCA, JÚPITER, EUROPA |

En total son unas 26 palabras y unos 40 minutos de juego repartidos en 5 misiones.

**Datos a verificar con fuentes oficiales antes de producir los textos**

- [ ] El Falcon 9 llevó al espacio a los satélites SAOCOM 1A y 1B, y SAOCOM mide la humedad del suelo (CONAE).
- [ ] Misión 1: Sudamérica está en el hemisferio sur y Europa y casi toda Asia en el norte; las banderas de Brasil y Colombia no tienen sol.
- [ ] La Estación Espacial mide lo mismo que una cancha de fútbol y se ve de noche desde la Tierra (NASA).
- [ ] El Apolo 11 dejó cámaras en la Luna y trajo los rollos de fotos (NASA).
- [ ] Qué dice hoy la NASA sobre la nave Orion y las misiones Artemis con astronautas.
- [ ] Los eventos de limpieza de paneles de Spirit y Opportunity, y la llegada de Mars 2020 en 2021 (NASA/JPL).
- [ ] La Gran Mancha Roja es más grande que la Tierra, Europa tiene un océano bajo el hielo y la Europa Clipper está en viaje hacia Europa (NASA).
