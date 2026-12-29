# Pistas Espaciales

Juego de deducción espacial para chicos desde los 4 años. El astronauta
llega a un destino respondiendo una cadena de preguntas, al estilo
Carmen Sandiego.

## Lenguaje

**Misión**:
Un encargo completo (fotografiar, entregar, rescatar, reparar, buscar) que
termina cuando el astronauta llega al destino y cumple el encargo.
_Evitar_: nivel, partida

**Tipo de misión**:
La clase de encargo de una misión: foto, entrega, rescate, reparación
o búsqueda. Es una lista cerrada, y cada tipo tiene su pictograma.
_Evitar_: categoría, modo

**Etapa**:
Una de las tres partes fijas por las que pasa toda misión, siempre en
el mismo orden: Inicio, Pistas y Llegada.
_Evitar_: paso, fase, pantalla

**Inicio**:
La etapa en que el astronauta conoce el objetivo de la misión, conoce
la nave y despega.
_Evitar_: tarjeta de misión (es solo una parte del Inicio)

**Pistas**:
La etapa en que el astronauta responde la cadena de pasos que lo lleva
al destino.
_Evitar_: explorar, elegir destino

**Llegada**:
La etapa en que el astronauta llega al destino y cumple el encargo con
una acción propia.
_Evitar_: cierre (es el fin de la sesión), resolución

**Ruta**:
El camino de la nave hacia el destino. Avanza un tramo con cada paso
bien respondido. Es también la agenda visual de la misión.
_Evitar_: programar la ruta (salió del MVP), mapa, barra de progreso

**Vista**:
La imagen de lo que se ve desde la nave en un momento de la misión.
Cambia con cada paso bien respondido; por ejemplo, la Tierra se acerca
de planeta a Sudamérica y de Sudamérica a Argentina.
_Evitar_: fondo, escena, zoom

**Paso**:
Una pregunta de la cadena de deducción: una pista narrada, sus opciones
y una sola opción correcta. Elegir bien acerca al astronauta al destino
y revela el paso siguiente.
_Evitar_: pista (cuando se habla del paso entero), etapa

**Pista**:
El texto narrado de un paso, que da la información para elegir la
opción correcta.
_Evitar_: dato, ayuda

**Opción**:
Una de las 3 respuestas posibles de un paso. Solo una es correcta; las
otras son plausibles, pero ninguna cumple la pista.
_Evitar_: alternativa, respuesta

**Devolución**:
Lo que Bip dice después de que el astronauta elige una opción. Si la
opción es incorrecta, da un dato real sobre esa opción que la
diferencia de la pista: el error también enseña.
_Evitar_: mensaje de error, pista extra, corrección

**Paquete de misión**:
La carpeta con todo lo de una misión: el archivo de misión, los hechos
de la misión y sus visuales. Es la fuente de verdad de la misión. Se
identifica por un id que no cambia nunca después de publicado y que no
incluye el número ni el orden de la misión.
_Evitar_: guion, nivel, contenido

**Archivo de misión**:
La parte del paquete que el motor reproduce: la identificación de la
misión y sus tres etapas (Inicio, Pistas y Llegada). Declara la versión
de formato en la que está escrito.
_Evitar_: guion (es solo un borrador de las Pistas)

**Guion**:
El borrador que devuelve el guionista a partir de una idea suelta: los
pasos de las Pistas y textos de apoyo. No es una misión: sirve de
materia prima para escribir el archivo de misión.
_Evitar_: misión, archivo de misión

**Hechos de la misión**:
Las afirmaciones verificables que aparecen en una misión, cada una con
su estado: pendiente o verificado. Un hecho está verificado solo si
está en el catálogo de hechos.
_Evitar_: catálogo (el catálogo es uno solo, para todas las misiones)

**Versión de formato**:
El número del contrato del archivo de misión. Cambia solo cuando un
motor que ya existe no podría reproducir el archivo nuevo. El motor
rechaza los formatos que no conoce.
_Evitar_: versión de la misión

**Pipeline editorial**:
El proceso que lleva una idea a un paquete de misión revisado: el
guionista escribe, el divulgador y el juez de estilo revisan, y
Facundo decide. Termina en la publicación.
_Evitar_: Etapa 1, etapa de contenido, contenido (como nombre del
proceso)

**Motor**:
El juego que reproduce cualquier paquete de misión válido. No contiene
misiones: las recibe.
_Evitar_: app, juego (cuando se habla solo del reproductor)

**Índice de misiones**:
La lista ordenada de las misiones del juego. Dice qué número tiene cada
una y cuáles todavía no tienen paquete.
_Evitar_: menú, catálogo

**Avance**:
Las misiones que ya se completaron en un dispositivo. Es uno solo por
dispositivo y nunca incluye el nombre de quien juega.
_Evitar_: progreso, partida guardada, perfil

**Misión disponible**:
Una misión que se puede jugar: tiene paquete y la anterior ya está
completada. La primera está siempre disponible.
_Evitar_: desbloqueada, activa

**Borrador**:
Un paquete de misión que todavía tiene hechos pendientes o revisiones
abiertas. Se puede jugar en el prototipo, pero no mostrar a chicos
fuera de una prueba.
_Evitar_: provisional, en revisión

**Publicada**:
Un paquete de misión con todos sus hechos verificados y aprobado por
revisión humana. La publicación es el merge que pasa un paquete de
borrador a publicada.
_Evitar_: lanzada, terminada, aprobada

**Catálogo de hechos**:
El registro de hechos científicos ya confirmados
(Doc/catalogo-de-hechos.md). Un hecho entra al contenido del juego solo
si está en el catálogo. Un hecho nuevo se verifica primero en las
fuentes oficiales y recién entonces se agrega.
_Evitar_: catálogo de fuentes, fuentes oficiales (es otra lista)
