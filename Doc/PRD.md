# PRD — Juego espacial de pistas (nombre a definir)

23 de septiembre de 2026 · Facundo Barrile

## Resumen y visión

Es un juego de deducción al estilo *¿Dónde está Carmen Sandiego?*, ambientado en el espacio. Está pensado **desde los 4 años y sin edad máxima**: el nivel 1 está diseñado para nivel inicial, y los niveles más altos, la enciclopedia y el álbum sirven para chicos más grandes, jóvenes y adultos. En cada misión el jugador recibe un encargo distinto (rescatar, entregar, fotografiar, reparar), pero siempre resuelve lo mismo: encontrar un lugar a través de pistas. En el camino aprende sobre el universo, los programas espaciales y las primeras nociones de tecnología, idealmente acompañado por un adulto.

**Visión:** que cualquier chico, incluidos los que están dentro del espectro autista, pueda explorar el espacio a su ritmo, con instrucciones claras, sin presión y con una experiencia sensorial cuidada.

**Pilares de diseño:**

- **Previsible:** cada misión sigue siempre la misma estructura.
- **Claro:** toda instrucción combina pictograma, palabra escrita y voz.
- **Amable:** no hay tiempo límite, ni derrota, ni sustos.
- **Curioso:** la recompensa es saber más y tener nuevas preguntas. El contenido es real y se puede profundizar tanto como se quiera.
- **Compartido:** está pensado para jugar con un adulto que lee, pregunta e investiga junto al chico.
- **Con principio y fin:** cada sesión termina en un cierre claro e invita a desconectarse de la pantalla.

## Problema, oportunidad y público

Hay pocos juegos educativos sobre el espacio pensados para nivel inicial, y todavía menos diseñados desde el comienzo para niños dentro del espectro autista. La mayoría sobrecarga los sentidos, exige leer o usa lenguaje ambiguo. Por otro lado, el espacio suele ser un interés especial en muchos chicos del espectro, lo que lo convierte en una puerta de entrada ideal al aprendizaje.

| Perfil | Quién es | Qué necesita |
| --- | --- | --- |
| Jugador principal | Desde los 4 años. El nivel 1 está pensado para nivel inicial, cuando todavía no hay lectura autónoma | Instrucciones con pictogramas y voz, sesiones cortas, un adulto que acompañe |
| Jugador del espectro autista | Cualquier edad desde los 4 años, con distintos perfiles sensoriales y de comunicación | Previsibilidad, control sensorial, lenguaje literal, sin presión de tiempo, una estética que no infantilice a los más grandes |
| Adulto acompañante | Madre, padre, docente o terapeuta | Guías por misión, ayuda para leer las pistas juntos, control del tiempo de juego y seguimiento del progreso y las preguntas |
| Institución | Jardín de infantes, escuela especial, centro terapéutico | Modo grupal para jugar con toda la sala, uso sin internet, varios perfiles en un mismo dispositivo, contenido alineado al currículo, álbum y guías imprimibles |

## Objetivos, no-objetivos y métricas

**Objetivos**

1. Fomentar la curiosidad, la investigación y el conocimiento: que cada misión termine con algo nuevo aprendido y con nuevas preguntas.
2. Enseñar conceptos básicos del Sistema Solar, el universo y los programas espaciales.
3. Introducir el pensamiento secuencial (instrucciones paso a paso) como primer contacto con la programación. *Fuera del MVP: Programar la ruta salió de la misión hasta revisarlo (ver [ADR 0001](../docs/adr/0001-tres-etapas.md)).*
4. Acompañar la alfabetización temprana: reconocer letras y palabras, leyendo junto a un adulto.
5. Ofrecer una experiencia accesible y regulada para personas dentro del espectro autista.
6. Promover una relación sana con las pantallas: sesiones con principio y fin, y actividades fuera de la pantalla.

**No-objetivos**

- No es un juego competitivo: no hay rankings, puntajes contra otros ni tiempo.
- No busca maximizar el tiempo de uso ni que el chico vuelva todos los días.
- No pretende enseñar a leer; acompaña el proceso sin exigirlo.
- No es una herramienta terapéutica ni de diagnóstico.
- No incluye chat entre usuarios, publicidad ni compras dentro del juego.

**Métricas de éxito** (valores a validar en el piloto)

| Métrica | Cómo se mide | Meta inicial |
| --- | --- | --- |
| Misiones completadas | % de misiones empezadas que se terminan | 80% |
| Aprendizaje | Reconocimiento de planetas y palabras antes y después (actividad breve) | Mejora en 7 de cada 10 chicos |
| Curiosidad | Preguntas anotadas en el cuaderno por chico | 1 por misión en promedio |
| Juego acompañado | % de sesiones jugadas en modo "Leamos juntos" | 50% |
| Cierre natural | % de sesiones que terminan en el cierre de la misión o por el límite del adulto, sin abandono | 90% |
| Regulación | Sesiones abandonadas por frustración o sobrecarga, según el adulto | Menos del 10% |
| Fuera de la pantalla | Familias que hicieron al menos una actividad sugerida (encuesta) | 60% |
| Satisfacción del adulto | Encuesta corta a familias y docentes | 4 sobre 5 |

## Concepto narrativo y personajes

El jugador es astronauta, y el juego lo llama así. El juego no pide el nombre (ver Modos de juego). En cada misión recibe un encargo distinto, pero el objetivo es siempre el mismo: **encontrar un lugar a través de pistas**. Cambiar el motivo de la misión mantiene el interés, y mantener la estructura (misión, pistas, resolver) da previsibilidad.

**Tipos de misión**

| Tipo | Encargo | Ejemplo | Lugar a encontrar |
| --- | --- | --- | --- |
| Rescate | Recuperar algo que quedó en un lugar | La cámara que dejó el Apolo 11 | La Luna |
| Búsqueda | Encontrar a alguien o algo | Lumi juega a las escondidas en el espacio | Europa, una luna de Júpiter |
| Entrega | Llevar algo a quien lo necesita | Dos científicos llevan semillas para estudiar las plantas | La Estación Espacial Internacional |
| Foto | Sacar una foto del lugar correcto | La primera foto de un satélite nuevo | Argentina, vista desde el espacio |
| Reparación | Arreglar algo que dejó de funcionar | Un rover se quedó sin batería | Monte Olimpo, en Marte |
| Aterrizaje | Encontrar un lugar seguro para bajar | La nave busca un lugar plano y sin rocas | La Luna |
| Muestra | Juntar algo para el laboratorio | El laboratorio quiere hielo de un lugar muy frío | Un cometa |
| Señal | Descubrir de dónde viene un mensaje | Llega un sonido desde un planeta azul y helado | Neptuno |
| Historia | Visitar un lugar famoso de la exploración espacial | ¿Dónde caminó el primer astronauta? | La Luna (Apolo 11) |

**Reglas para los tipos de misión**

- Cada tipo tiene un pictograma y un color fijos, que aparecen en la tarjeta de misión al comienzo.
- Los tipos se presentan de a uno. Antes de jugar un tipo nuevo por primera vez, una historia breve con pictogramas explica de qué se trata.
- El adulto puede limitar el juego a los tipos que el chico ya conoce.
- Cada misión termina con el mismo cierre: el lugar encontrado, el encargo cumplido y una figurita.

**Personajes**

| Personaje | Rol | Rasgos de diseño |
| --- | --- | --- |
| Astronauta (el jugador) | Protagonista | Avatar personalizable (color de traje, nave); el juego le dice "astronauta" |
| Lumi | Estrellita del Centro de Control que presenta cada misión. Ella y Bip se presentan al empezar el juego; en las de rescate, es quien se perdió | Expresiones simples y siempre nombradas ("Lumi está contenta") |
| Bip | Robot guía que acompaña todas las misiones | Da las consignas con voz calma y frases cortas; siempre ofrece ayuda y nunca se enoja |
| Personajes de misión | Astronautas, el rover, el telescopio | Cada uno tiene nombre propio (por ejemplo, los astronautas Ana y Tomás) para no confundirse con el jugador, y dice qué necesita con frases literales |

**Tono:** cálido y tranquilo. Cada misión termina con el encargo cumplido y una celebración breve, sin estridencias.

## Loop de juego y misiones

Cada misión dura entre 5 y 10 minutos y sigue siempre las mismas tres etapas: Inicio, Pistas y Llegada (ver [ADR 0001](../docs/adr/0001-tres-etapas.md)). Lo central del juego es la etapa Pistas: una cadena de 2 o 3 pasos al estilo Carmen Sandiego, donde cada respuesta correcta acerca la nave al destino.

```mermaid
flowchart LR
  A[Inicio<br/>objetivo, nave, despegue] --> B[Paso 1<br/>pista y 3 opciones]
  B -->|opción incorrecta:<br/>devolución| B
  B -->|correcta| C[Paso 2<br/>pista y 3 opciones]
  C -->|opción incorrecta:<br/>devolución| C
  C -->|correcta| D[Llegada<br/>encargo y figurita]
```

| Etapa | Qué hace el chico | Qué aprende |
| --- | --- | --- |
| Inicio | Ve el tipo de misión, escucha el objetivo, conoce la nave y toca DESPEGAR | Comprensión de consignas, vocabulario, naves reales |
| Pistas | En cada paso escucha una pista y elige entre 3 opciones; la nave avanza un tramo con cada acierto | Deducción, clasificación (color, tamaño, temperatura), datos del lugar |
| Llegada | Cumple el encargo con un toque (rescata, entrega, fotografía, repara); celebra y recibe una figurita con su palabra | Refuerzo de lo aprendido y de la palabra |

**Reglas de los pasos**

- Cada paso tiene una pista, 3 opciones y una sola opción correcta. Las opciones incorrectas son plausibles, pero ninguna cumple la pista.
- Cada opción trae su devolución. Si el chico elige una incorrecta, Bip le da un dato real sobre esa opción que la diferencia de la pista: el error también enseña. La opción elegida se pone gris, sin cruces ni sonidos de error, y el chico puede volver a elegir todas las veces que quiera. Nunca hay derrota.
- Al elegir bien, la nave avanza en la ruta y la vista se acerca despacio al destino.

**La ruta es la agenda visual.** Una sola línea, siempre en el mismo lugar de la pantalla: empieza en la plataforma de despegue (Inicio), tiene un punto por cada paso (Pistas) y termina en el pictograma del encargo (Llegada). El final muestra qué se va a hacer, nunca el destino, para no adelantar la respuesta.

**Estructura del contenido:** las misiones se agrupan en regiones (la Tierra y la Luna, los planetas rocosos, los gigantes gaseosos, más allá del Sistema Solar) y en misiones históricas (el Apolo 11, la Estación Espacial Internacional, los rovers en Marte, los satélites argentinos). Cada región se desbloquea al completar la anterior, pero las ya jugadas se pueden repetir siempre.

**Recompensas:** la recompensa es saber más y tener nuevas preguntas. Cada misión termina con una figurita que trae un dato y una historia real, y con una pregunta para seguir pensando (por ejemplo: *"¿Por qué Marte es rojo?"*). No hay monedas, tienda, puntajes ni premios por volver a jugar. El detalle está en la sección *Saber y preguntar*.

## Contenido educativo y dificultad

El contenido cubre cuatro ejes y se valida con docentes de nivel inicial, para alinearlo con los contenidos de Ciencias Naturales y Educación Digital del nivel.

| Eje | Contenidos |
| --- | --- |
| Sistema Solar | El Sol, los planetas (color, tamaño, frío o calor, si tienen anillos), la Luna y sus fases, el día y la noche |
| Universo | Qué es una estrella, las constelaciones, los cometas, la Vía Láctea |
| Programas espaciales | Los astronautas y su trabajo, los cohetes, el Apolo 11, la Estación Espacial Internacional, los rovers en Marte, los satélites argentinos (ARSAT, SAOCOM) y la CONAE |
| Tecnología | Secuencias, instrucciones, causa y efecto, repetición, corregir errores (depurar). *Fuera del MVP, junto con Programar la ruta.* |

**Criterio de contenido:** los datos son reales y se simplifican sin volverse falsos. Se evitan los temas que pueden angustiar, como accidentes o animales enviados al espacio.

**Progresión de dificultad**

| Nivel | Pista de cada paso | Opciones por paso | Lectura |
| --- | --- | --- | --- |
| 1 | 1 dato, con pictograma y voz | 3 | La palabra aparece debajo del pictograma |
| 2 | 2 datos | 3 | Pista por letra inicial ("empieza con M") |
| 3 | Datos combinados ("rojo" y "tiene un robot") | 3 | Reconocer una palabra entre dos |

Programar la nave con flechas o bloques salió del MVP (ver [ADR 0001](../docs/adr/0001-tres-etapas.md)).

El juego sugiere subir de nivel cuando el chico completa varias misiones sin ayuda, pero el adulto puede fijar el nivel a mano.

## Naves de cada misión

En el MVP, cada misión tiene una nave real ya asignada. En el Inicio, Bip presenta la nave: es lo que pone la misión en marcha. Así el chico conoce naves reales y su historia sin tener que tomar otra decisión.

Si explicar por qué se eligió esa nave adelanta el destino, el Inicio solo dice su nombre y el porqué se cuenta en la Llegada. Por ejemplo, en la Misión 1 el Falcon 9 "llevó al espacio a los satélites argentinos SAOCOM", y en la Misión 5 la Europa Clipper "viaja hacia Europa".

**Naves del MVP**

| Misión | Destino | Nave | Por qué esta nave |
| --- | --- | --- | --- |
| 1. Foto | La órbita de la Tierra, sobre Argentina | Falcon 9 | Es el cohete que llevó al espacio a los satélites argentinos SAOCOM. |
| 2. Entrega | La Estación Espacial Internacional | Crew Dragon | Lleva astronautas a la Estación Espacial y se engancha a ella. |
| 3. Rescate | El Mar de la Tranquilidad, en la Luna | Orion, del programa Artemis | Es la nave que hoy lleva personas de vuelta hacia la Luna; el Apolo 11 aparece como la historia de la misión. |
| 4. Reparación | Monte Olimpo, en Marte | Mars 2020 (llegó en 2021) | Fue la nave que llevó al rover Perseverance hasta Marte. |
| 5. Rescate | Europa, una luna de Júpiter | Europa Clipper | Está viajando de verdad hacia Europa para estudiar su hielo. |

Datos escritos de memoria: hay que verificarlos con fuentes oficiales (NASA, ESA, Roscosmos, CONAE) antes de producir los textos.

**Ficha de la nave**

- Ilustración, nombre escrito, año y pictograma del tipo (con astronautas, sin tripulación, cohete).
- La explicación se narra en 2 o 3 frases cortas y literales. Por ejemplo: *"Vamos a Marte en la nave Mars 2020. Esta nave llevó al rover Perseverance hasta Marte."*
- Si la nave nunca fue de verdad a ese lugar, la ficha lo dice de forma literal: *"En el juego, esta nave va a Saturno. En la vida real, fue a la Luna."*
- Las fichas cuentan logros y evitan los accidentes.
- Cada nave nueva se suma como figurita al álbum.

**Próximas fases:** un hangar donde el chico elige la nave entre las que ya conoce. Tendría una nave favorita que se elige con un toque y un desafío opcional: *"¿Qué nave fue de verdad a este lugar?"*. Naves candidatas para sumar: la Vostok 1, la Crew Dragon, el transbordador espacial, la Soyuz, la Voyager 1 y el cohete argentino Tronador II, que desarrolla la CONAE.

## Formato: pictogramas, lectura y voz

Toda instrucción y toda acción combinan tres elementos: **pictograma** (para que todos entiendan), **palabra escrita** (para que los chicos se familiaricen con las letras) y **voz** (que confirma lo escrito).

**Pictogramas**

- Un pictograma tiene siempre el mismo significado, color y lugar en la pantalla.
- Estilo simple: contorno marcado, fondo liso, sin detalles que distraigan.
- Colores por tipo de acción (verde para avanzar, azul para explorar, amarillo para escuchar o repetir), siempre con el pictograma incluido para no depender solo del color.
- Vocabulario cerrado de 20 a 30 acciones fijas: mirar, tocar, escuchar, elegir, viajar, pausa, álbum, ayuda.
- Referencia de estilo: ARASAAC, el banco de pictogramas más usado en español en comunicación aumentativa. Su licencia (CC BY-NC-SA) no permite uso comercial; si el juego fuera comercial, habría que diseñar pictogramas propios con el mismo estilo.

**Lectura temprana**

- Letra de imprenta mayúscula, grande, sin adornos y con buen espacio entre letras.
- Palabras cortas y significativas: SOL, LUNA, MARTE, NAVE, ROJO. Con los perfiles, también el nombre del chico.
- Cada palabra se ilumina cuando la voz la dice.
- Si el chico toca una palabra, la escucha. Leer nunca es un requisito para avanzar.
- Cada figurita del álbum trae su palabra escrita.

**Voz**

- Narración grabada por una persona, en español rioplatense con opción de español neutro, con ritmo pausado.
- Un botón para repetir la consigna, siempre en el mismo lugar.

**Ejemplo de pantalla de pista**

```
+-----------------------------------------+
|  [ruta: despegue * o (camara)]  [PAUSA] |
|                                         |
|        [pictograma: planeta rojo]       |
|                                         |
|           PLANETA   ROJO                |
|        (se ilumina al narrar)           |
|                                         |
|  [ESCUCHAR]     [ELEGIR]     [AYUDA]    |
+-----------------------------------------+
```

## Accesibilidad y espectro autista

La accesibilidad es un requisito de base, no un modo aparte: todo el juego se diseña y se prueba con chicos dentro del espectro desde el primer prototipo.

| Área | Requisitos |
| --- | --- |
| Previsibilidad | Agenda visual (la ruta) siempre visible; avisos antes de cada transición ("Tocá el botón DESPEGAR cuando quieras"); la interfaz no cambia entre misiones; la estructura de cada misión es fija |
| Cuidado sensorial | Sin destellos, sin sonidos fuertes repentinos, sin sustos; volúmenes separados para música, efectos y voz; modo con animaciones reducidas y colores suaves |
| Lenguaje | Frases literales y cortas, sin ironías, metáforas ni dobles sentidos; las emociones se muestran con la cara y se nombran |
| Sin presión | Sin tiempo límite ni derrota; el error recibe una devolución amable que enseña algo de la opción elegida; se puede pausar en cualquier momento y retomar en el mismo punto |
| Autorregulación | Botón de "rincón tranquilo" (una pantalla calma con estrellas y respiración guiada); aviso suave cuando se cumple el tiempo de juego que definió el adulto |
| Intereses especiales | Modo enciclopedia para profundizar cuanto quiera en cada planeta o misión |
| Motricidad | Botones grandes (mínimo 60 px) y separados; solo toques simples, sin gestos complejos ni arrastres obligatorios |
| Juego compartido | Pensado para jugar con un adulto al lado (ver Acompañamiento adulto) |

**Ajustes para el adulto** (detrás de un acceso protegido)

- Nivel de texto: solo pictogramas, pictogramas con palabras (predeterminado) o más texto.
- Tipo de letra: mayúscula o minúscula.
- Pictogramas propios: cargar los que el chico ya usa en su casa o en terapia.
- Nivel de dificultad, duración de la sesión y ajustes sensoriales.

**Validación:** revisión con una terapista ocupacional, una fonoaudióloga y docentes de educación especial, más pruebas con familias en cada fase.

## Acompañamiento adulto

El juego está pensado para jugarse con un adulto al lado: la madre, el padre, un docente o un terapeuta. El adulto no reemplaza al juego: lee con el chico, le pregunta e investiga con él.

**Leer juntos**

- **Modo "Leamos juntos":** antes de narrar una pista, el juego muestra la palabra y espera a que el adulto la lea con el chico, señalando las letras. Después la voz la confirma.
- Las palabras de cada misión aparecen marcadas para leer juntos, empezando por las más cortas.
- El adulto activa o desactiva este modo en cualquier momento.

**Guía para adultos por misión** (en pantalla y para imprimir, en una página)

- De qué se trata la misión y qué se aprende.
- Las palabras para leer juntos.
- Tres preguntas para conversar durante y después de la misión.
- Datos extra para responder las preguntas más comunes.
- Una actividad fuera de la pantalla. Por ejemplo, después de la misión de la Luna, mirar la Luna esa noche y dibujar su forma.
- Consejos para acompañar a chicos dentro del espectro: anticipar la sesión, usar la agenda visual y respetar los tiempos.

**Guía para empezar:** cómo presentar el juego, cómo usar los ajustes sensoriales y cómo cerrar una sesión. Ya hay una versión mínima junto a los ajustes, en "Para quien acompaña".

## Modos de juego: solo y en grupo

Al crear un perfil, el adulto elige si juega una persona sola o un grupo, por ejemplo una sala del jardín. En los dos casos el perfil tiene un nombre: el del chico (*Sofía*) o el del equipo (*Los Exploradores*, *Sala Verde*). El juego siempre llama a quien juega por ese nombre.

|  | Solo | En grupo |
| --- | --- | --- |
| Para quién | Un chico, con o sin un adulto al lado | Una sala o un grupo, con un docente o coordinador |
| Nombre | El del chico (solo el nombre de pila) | El del equipo, elegido por el grupo |
| Pantalla | Tablet | Pantalla grande (proyector, televisor o pizarra digital) o una tablet que se va pasando |
| Decisiones | Las toma el chico | El grupo vota levantando la mano y el docente toca la opción; el juego espera sin tiempo límite |
| Roles | Uno solo, que hace todo | Roles que rotan en cada misión |
| Cuaderno de preguntas | Del chico | Del equipo; cada pregunta puede llevar el nombre de quien la hizo |
| Álbum | Del chico, imprimible | Del equipo, más una página imprimible para que cada chico se lleve a su casa |
| Duración | Una misión, de 5 a 10 minutos | Una misión dentro de una clase de 30 a 40 minutos, con actividad antes y después |

**Roles del equipo** (con pictograma y tarjeta imprimible)

Como en las tripulaciones reales, donde cada astronauta tiene una tarea, en el modo grupal cada chico tiene un rol:

- **Piloto:** toca DESPEGAR en el Inicio y hace la acción final de la Llegada.
- **Lectora o lector:** lee las palabras junto al docente.
- **Exploradora o explorador:** toca la opción que eligió el grupo en cada paso.
- **Guardiana o guardián de preguntas:** anota las preguntas del grupo.

Los roles rotan en cada misión y la agenda visual muestra a quién le toca. A un chico dentro del espectro, el docente le puede asignar un rol fijo o el que le resulte más cómodo.

**Cómo habla el juego**

- Las frases cambian a singular o plural según el modo: *"Hola, Sofía. ¿Empezamos la misión?"* o *"Hola, Exploradores. ¿Empezamos la misión?"*
- El guion evita las marcas de género cuando se puede ("¿Empezamos?" en lugar de "¿Estás lista?"). Así es más inclusivo y hacen falta menos grabaciones.
- La voz grabada no puede decir cualquier nombre: dice siempre "astronauta". El globo muestra lo mismo que se escucha. Hasta que haya perfiles, el juego no pide el nombre: el juego se abre con una portada y el botón JUGAR (decisión de Facundo, diciembre de 2026). Que el adulto o el grupo graben el nombre queda como idea para más adelante.

**Guía para docentes:** una planificación por misión.

- **Inicio:** anticipar la actividad con la agenda visual y repartir los roles.
- **Desarrollo:** la misión.
- **Cierre:** una actividad grupal fuera de la pantalla y un repaso de las preguntas del cuaderno.

La guía incluye sugerencias para manejar los turnos y el ruido en la sala.

**Privacidad:** los perfiles guardan solo el nombre de pila o el nombre del equipo, y todo queda en el dispositivo.

## Uso saludable de la pantalla

El juego no busca que el chico pase más tiempo frente a la pantalla: busca que aprenda y después se desconecte. Cada sesión tiene un principio y un fin claros.

- **Una sesión, una misión:** al terminar una misión, el juego no empieza la siguiente solo. Muestra el cierre e invita a apagar: *"Misión cumplida. Ahora la pantalla descansa."*
- **Actividad para después:** cada cierre propone una actividad fuera de la pantalla, relacionada con la misión: mirar el cielo, dibujar, armar un cohete con cajas.
- **Límite de tiempo del adulto:** el adulto define cuánto dura la sesión. El juego avisa antes, espera a que termine el paso actual y cierra en un punto natural, sin cortar a la mitad.
- **Sin mecánicas de enganche:** no hay rachas diarias, notificaciones, premios por volver, cofres o sorpresas al azar, ni cuentas regresivas para volver a jugar.
- **Resumen para el adulto:** cuánto se jugó, qué misiones y qué preguntas quedaron anotadas.

## Saber y preguntar

La recompensa del juego es saber más y tener nuevas preguntas. Es un principio de diseño: ninguna recompensa se basa en puntos, monedas ni objetos para comprar.

**Álbum de la exploración**

- Cada figurita tiene una ilustración, la palabra escrita, un dato real y una historia corta real (por ejemplo, la del Apolo 11).
- El álbum se puede imprimir: el dispositivo genera un PDF con las figuritas, los datos, las historias, un espacio para dibujar y las preguntas del chico.
- El álbum impreso sirve como actividad fuera de la pantalla y para compartir en el jardín.

**Cuaderno de preguntas**

- Durante o después de una misión, el chico puede anotar una pregunta: la dice en voz alta, la arma con pictogramas o el adulto la escribe.
- Las preguntas quedan guardadas en el cuaderno, con la fecha y la misión donde surgieron.
- Bip celebra cada pregunta: *"¡Qué buena pregunta! Los científicos también se hacen preguntas."*

**Bip responde**

- Bip evalúa la pregunta (si es sobre el espacio y si la puede responder) y contesta en 2 o 3 frases cortas y literales, con un pictograma o una imagen cuando ayuda.
- Si no sabe la respuesta, lo dice: *"No lo sé. Podemos investigarlo con tu adulto."* La pregunta queda marcada para investigar juntos.
- Cada respuesta termina con una invitación a seguir preguntando o a observar algo en el mundo real.

Hay dos formas de implementarlo:

| Opción | Cómo funciona | Ventajas | Desventajas |
| --- | --- | --- | --- |
| Banco de respuestas | Bip reconoce la pregunta y busca la respuesta en un banco escrito y revisado por el equipo | Funciona sin internet; todas las respuestas están revisadas; no se envían datos | Solo responde lo previsto; el banco hay que ampliarlo con el tiempo |
| Inteligencia artificial | Un modelo de lenguaje genera la respuesta con reglas estrictas: lenguaje literal, nivel inicial, solo temas del espacio | Responde casi cualquier pregunta | Necesita internet, consentimiento del adulto, cuidado de la privacidad infantil y control de errores |

**Recomendación:** en el MVP, el banco de respuestas (unas 100 a 200 preguntas frecuentes); las preguntas sin respuesta quedan para investigar con el adulto. La inteligencia artificial se evalúa después, activada solo por el adulto y con un registro de preguntas y respuestas que el adulto puede revisar.

## Requerimientos y plataforma

**Plataforma:** tablet como dispositivo principal (Android e iPad), porque el uso táctil es más natural a esta edad. La versión web o de escritorio queda como secundaria. Un motor multiplataforma (Unity o Godot) permitiría publicar en todas desde un mismo código.

**Requerimientos funcionales**

| ID | Requerimiento | Prioridad |
| --- | --- | --- |
| RF1 | Perfiles individuales o de grupo (hasta 6 por dispositivo), con el nombre del chico o del equipo, grabado por el adulto o el grupo | Alta |
| RF2 | Misiones con la estructura fija de tres etapas (Inicio, Pistas, Llegada) y la ruta como agenda visual | Alta |
| RF3 | Pistas con pictograma, palabra y voz; 3 opciones por paso, cada una con su devolución; botón para repetir | Alta |
| RF4 | Minijuego de programación de la ruta con flechas y bloques (fuera del MVP, ver ADR 0001) | Baja |
| RF5 | Guardado automático y retomar en el mismo punto | Alta |
| RF6 | Álbum de figuritas con datos e historias reales, y enciclopedia | Alta |
| RF7 | Panel del adulto: ajustes, límite de tiempo, progreso y preguntas anotadas | Alta |
| RF8 | Nave asignada a cada misión, con ficha narrada y explicación de por qué es la indicada | Alta |
| RF9 | Modo "Leamos juntos" y guía para adultos por misión (en pantalla e imprimible) | Alta |
| RF10 | Modo grupal: roles que rotan, votación sin tiempo, pantalla grande y guía para docentes | Alta |
| RF11 | Cierre de sesión con actividad fuera de la pantalla; sin inicio automático de la misión siguiente | Alta |
| RF12 | Cuaderno de preguntas (por voz, con pictogramas o escritas por el adulto) | Alta |
| RF13 | Álbum imprimible en PDF, generado en el dispositivo (del chico o del equipo, con página individual) | Alta |
| RF14 | Bip responde preguntas con un banco de respuestas revisado | Media |
| RF15 | Rincón tranquilo | Media |
| RF16 | Carga de pictogramas propios | Media |
| RF17 | Bip responde con inteligencia artificial, activado por el adulto (a evaluar) | Baja |
| RF18 | Hangar con elección libre de nave (después del MVP) | Baja |

**Requerimientos no funcionales**

- Funciona completo sin internet. La única excepción sería Bip con inteligencia artificial, si se hace y solo si el adulto la activa.
- Privacidad infantil: no recolecta datos personales; no tiene publicidad, compras ni enlaces externos; las preguntas por voz se procesan en el dispositivo. Cumple COPPA y la Ley 25.326 de Protección de Datos Personales de Argentina.
- Diseño ético: ningún patrón que genere dependencia (ver *Uso saludable de la pantalla*).
- Rendimiento: carga de cada pantalla en menos de 2 segundos en tablets de gama media-baja.
- Accesibilidad: contraste mínimo 4.5:1, objetos táctiles de al menos 60 px y ningún destello de más de 3 por segundo.
- Idiomas: español primero; textos y audios preparados para traducirse.
- Contenido editable: misiones, pistas, palabras, guías y respuestas de Bip en archivos de datos, para sumar contenido sin reprogramar.

## MVP, roadmap, riesgos y preguntas abiertas

**Alcance del MVP:** 5 misiones en nivel 1, de lo más cercano a lo más lejano (la Tierra, la Estación Espacial, la Luna, Marte y Europa, una luna de Júpiter). Son de cinco tipos (foto, entrega, rescate, reparación y búsqueda) y cada una tiene una nave real asignada. Incluye los requerimientos RF1 a RF13, salvo RF4, con los modos solo y en grupo y la narración en español. Alcanza para validar la mecánica, la claridad de los pictogramas y la experiencia sensorial. El detalle de cada misión está en [Misiones del MVP](Misiones%20del%20MVP.md).

**Roadmap**

| Fase | Entregable | Validación |
| --- | --- | --- |
| 0. Descubrimiento | Entrevistas con familias, docentes y terapeutas; vocabulario de pictogramas | Lista de palabras y acciones aprobada |
| 1. Prototipo | Una misión ("Lumi en Marte") en papel o clickeable | Pruebas con 8 a 10 chicos, incluidos chicos del espectro |
| 2. MVP | Primera región jugable en tablet | Piloto en 2 o 3 jardines o centros durante 4 semanas |
| 3. Expansión | Niveles 2 y 3, revisar si vuelve Programar la ruta, planetas gigantes, misiones históricas, hangar con elección libre de nave, Bip con inteligencia artificial (a evaluar) | Métricas de éxito del piloto |
| 4. Escala | Más idiomas, pictogramas propios, modo aula | Adopción institucional |

**Riesgos**

| Riesgo | Mitigación |
| --- | --- |
| Los perfiles del espectro son muy diversos: lo que calma a un chico puede molestar a otro | Ajustes sensoriales amplios y pruebas con perfiles distintos |
| Los pictogramas no se entienden sin explicación | Probar el vocabulario antes de producir el arte final |
| La licencia de ARASAAC impide un uso comercial | Definir el modelo de negocio temprano; pictogramas propios si hace falta |
| El minijuego de programación es difícil para chicos de 4 años | Salió del MVP. Si vuelve, empezar con 1 a 3 flechas y ofrecer una ayuda visual paso a paso |
| Una opción incorrecta también cumple la pista (por ejemplo, Uruguay también tiene un sol en la bandera) | El divulgador cruza cada opción incorrecta contra la pista de su paso |
| Errores o simplificaciones excesivas en el contenido científico | Revisión por un divulgador o una institución científica |
| El reconocimiento de voz entiende mal a chicos pequeños | Pictogramas y escritura del adulto como alternativas; la voz nunca es la única forma |
| Bip da una respuesta incorrecta o confusa | Banco de respuestas revisado en el MVP; la inteligencia artificial solo después, con reglas y registro que el adulto puede revisar |
| El límite de tiempo frustra al cortar el juego | Aviso anticipado y cierre en un punto natural, nunca a mitad de un paso |
| La estética infantil aleja a jugadores más grandes | Ilustración simple pero no aniñada; probar con adolescentes y adultos del espectro |

**Preguntas abiertas**

- [ ] Elegir el nombre del juego. Opciones: *¿Adónde vamos, Bip?*, *Pistas Espaciales*, *Exploradores del Espacio*, *Base Estelar*, *Rumbo a las Estrellas*.
- [ ] ¿El proyecto es personal, educativo (escuelas) o comercial? Define la licencia de pictogramas y el modelo de negocio.
- [ ] ¿Qué equipo y presupuesto hay disponibles?
- [ ] El jugador se llama "astronauta" (decidido). Falta validarlo con chicos de 4 y 5 años en la fase de descubrimiento.
- [ ] ¿Qué variante de español se usa para la voz: rioplatense, neutro o ambas?
- [ ] ¿Hay instituciones aliadas para el piloto (jardines, escuelas especiales, la CONAE, planetarios)?
- [ ] ¿Bip con inteligencia artificial entra en alguna fase? ¿Con qué reglas y qué proveedor?
