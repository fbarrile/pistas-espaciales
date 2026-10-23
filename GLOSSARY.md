# Pistas Espaciales

Juego de deducción espacial para chicos desde los 4 años. El astronauta
llega a un destino respondiendo una cadena de preguntas, al estilo
Carmen Sandiego.

## Lenguaje

**Misión**:
Un encargo completo (fotografiar, entregar, rescatar, reparar) que
termina cuando el astronauta llega al destino y cumple el encargo.
_Evitar_: nivel, partida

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

**Catálogo de hechos**:
El registro de hechos científicos ya confirmados
(Doc/catalogo-de-hechos.md). Un hecho entra al contenido del juego solo
si está en el catálogo. Un hecho nuevo se verifica primero en las
fuentes oficiales y recién entonces se agrega.
_Evitar_: catálogo de fuentes, fuentes oficiales (es otra lista)
