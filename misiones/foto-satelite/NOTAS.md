# Notas: La primera foto del satélite

El o la astronauta lleva al espacio un satélite que saca fotos, y la primera foto tiene que ser de nuestro país. Las dos ideas se combinan: el satélite es el motivo y la foto de Argentina es el lugar a encontrar.

**Duración estimada:** 5 a 7 minutos.

**Estado:** publicada. Facundo aprobó los datos el 28 de diciembre de 2026.

## De dónde sale cada texto

- **Inicio y Llegada:** de "Misiones del MVP". Hay tres cambios. El aviso del despegue ("Tocá el botón DESPEGAR cuando quieras.") no está acá, porque es igual en todas las misiones y lo agrega el motor después de presentar la nave. La frase de la acción ("Tocá la cámara para sacar la foto.") es nueva. Y el satélite de la misión ya no es un SAOCOM (ver Decisiones).
- **Textos actuales:** Claude los reescribió a partir de los comentarios de Facundo, para que suenen menos chatos y para que los errores también enseñen. Lo que sigue cuenta de dónde salieron los anteriores.
- **Pistas:** de una corrida del guionista, sin edición humana. Se hicieron seis corridas y se eligió una. Esta es la idea que recibió:

> La primera foto del satélite. Un satélite nuevo tiene que sacar su primera foto, y tiene que ser de nuestro país, Argentina. La misión tiene exactamente 2 pasos. Paso 1: en qué continente está nuestro país; opciones: Sudamérica (correcta), Europa y Asia. Paso 2: cuál es nuestro país, por su bandera; opciones: Argentina (correcta), Brasil y Colombia. La pista del paso 1 dice que nuestro país está en la parte de abajo de la Tierra, y que cerca hay mucho hielo y pingüinos. La pista del paso 2 dice que la bandera de nuestro país es celeste y blanca, con un sol en el medio. Las pistas no nombran la respuesta. Las devoluciones del paso 1 dicen si ese continente está en la parte de arriba o de abajo de la Tierra. Las devoluciones del paso 2 dicen los colores de esa bandera

- **Figurita:** "Misiones del MVP" proponía dos, el satélite SAOCOM y el cohete Falcon 9. El formato admite una, y quedó la del satélite, sin nombre propio.
- **Banderas:** las opciones del paso 2 muestran la bandera de cada país, porque la pista habla de la bandera. Son dibujos simplificados: las estrellas de Brasil y el sol de Argentina no tienen todos los detalles oficiales.
- **Dibujo del satélite:** `vista-satelite.svg` es un satélite inventado, no uno real. Se ve en el Inicio y al elegir misión, porque es lo que hay que ayudar a llevar.
- **Fotos reales:** las dos son de dominio público, y están recortadas y achicadas.
  - `foto-despegue-saocom-1b.jpg`: el Falcon 9 que llevó el SAOCOM 1B, el 30 de agosto de 2020. Foto de Joshua Conti, U.S. Space Force. [Original](https://commons.wikimedia.org/wiki/File:45th_Space_Wing_Supports_Successful_Falcon_9_SAOCOM_1B_Launch_02.jpg).
  - `foto-satelite-hubble.jpg`: el telescopio espacial Hubble, un satélite que saca fotos del espacio. Foto de la NASA, 2009. [Original](https://commons.wikimedia.org/wiki/File:Hubble_Space_Telescope_in_Earth_Orbit_(2024-025).jpg). No es el satélite de la misión, que no tiene nombre.
- **Primera foto (`foto-argentina.svg`):** imagen satelital real de la NASA, Blue Marble, tomada del servicio [Worldview Snapshots](https://wvs.earthdata.nasa.gov/). No es una sola foto: son muchas tomas unidas para que no haya nubes, y el azul del mar se agregó según la profundidad. El contorno de Argentina y el oscurecido de afuera son nuestros. La costa sale de la imagen; las fronteras son aproximadas y las tiene que revisar Facundo.
- **Imágenes:** las demás son provisorias. Las formas de los países son aproximadas. El Falcon 9 es un dibujo simplificado, un poco más ancho que el real para que se vea bien.

## Decisiones

- Hay un aviso antes del despegue. El sonido del cohete es suave y se puede silenciar; la cuenta regresiva es opcional.
- El porqué del Falcon 9 ("satélites argentinos") adelanta la respuesta del paso 2. Por eso se cuenta en la Llegada y no en el Inicio.
- Ninguna opción incorrecta cumple la pista de su paso. Por eso no se usan estas pistas: "montañas muy altas" (África, Europa y Colombia también tienen), "río muy ancho" (Egipto tiene el Nilo) y "hielo y pingüinos" como pista de país (Chile también). Uruguay no puede ser opción del paso 2: su bandera también es celeste y blanca, con un sol.
- El satélite que saca la foto no tiene nombre. Los SAOCOM usan un radar, no una cámara de fotos, así que aparecen solo en el porqué del Falcon 9, con lo que miden y para qué sirve.
- La vista del planeta muestra varios continentes, y la de Sudamérica no marca ningún país, para no adelantar las respuestas.
- "La tierra" se cambió por "el suelo", para no confundirla con la Tierra, el planeta.
- El país debería ser configurable si el juego se usa fuera de Argentina.
- El eclipse, el equinoccio y la salida del sol son difíciles de convertir en un lugar a encontrar y son abstractos a los 4 años. Quedan como figuritas o para misiones de niveles superiores.

## Para revisar

- "Arriba" y "abajo" de la Tierra se refieren a cómo se ve en la pantalla, con el norte arriba. Hay que revisar si es literal para un chico de 4 años.
- Las palabras nuevas están pendientes de validar.

## Ya revisado

Facundo aprobó estos datos el 28 de diciembre de 2026. El número es el de [Datos para revisar](../../Doc/Datos%20para%20revisar.md), donde están las fuentes.

- El Falcon 9 y los SAOCOM: 1.11 a 1.14.
- El hielo y los pingüinos cerca del sur de Argentina: 1.4.
- "Arriba" y "abajo", como dato de geografía: 1.3, 1.5 y 1.6. Los textos dicen "la punta de Sudamérica" y "casi toda Asia", porque una parte de cada una está en el otro hemisferio.

## Voces

- Los audios de `assets/voz/` son de ElevenLabs: Lumi es Jessica y Bip es Eric. Los eligió Facundo el 28 de diciembre de 2026.
- Se generaron con el plan gratis, que pide mencionar al servicio y no permite uso comercial. La mención está en la primera pantalla.
