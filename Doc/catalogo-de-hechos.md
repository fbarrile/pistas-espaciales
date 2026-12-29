# Catálogo de fuentes — Divulgador científico

Primera pasada de scraping sobre las 12 fuentes oficiales listadas en *fuentes-oficiales-universo.md*: qué tipo de dato buscar en cada una, y un primer lote de datos ya verificados para no repetir la búsqueda.

## Fuentes → qué tipo de dato buscar ahí

| Fuente | Qué tipo de dato buscar ahí |
| --- | --- |
| NASA (nasa.gov / science.nasa.gov) | Referencia general, noticias, imágenes oficiales, explicaciones divulgativas |
| NASA NSSDCA | Datos numéricos de planetas (Planetary Fact Sheets: masa, radio, gravedad, lunas) y catálogo histórico de misiones desde 1957 |
| JPL Solar System Dynamics | Parámetros orbitales de alta precisión de lunas y cuerpos menores (radio, período orbital, gravedad de superficie) |
| ESA | Misiones europeas, definiciones generales (tipos de órbita) |
| IAU | Nombres oficiales de cuerpos y definiciones (qué es un planeta, un planeta enano) |
| NASA History Office | Fechas y hechos históricos (Apolo, transbordador, carrera espacial) |
| NASA ADS | Papers científicos originales, para casos que necesiten la fuente primaria |
| SIMBAD | Datos profesionales de estrellas, galaxias y nebulosas — fuera de alcance del MVP por ahora |
| NASA Exoplanet Archive | Exoplanetas confirmados — fuera de alcance del MVP por ahora |
| UNOOSA | Registro oficial de objetos lanzados al espacio por país |
| CONAE | Satélites y lanzadores argentinos (SAC, SAOCOM, Tronador) |
| ARSAT | Satélites argentinos de telecomunicaciones (ARSAT-1, ARSAT-2) |

**Nota de la revisión inicial:** SIMBAD y el NASA Exoplanet Archive no tienen uso previsto en el MVP (5 misiones: Tierra, ISS, Luna, Marte, Europa). Quedan en la lista para cuando el contenido crezca hacia estrellas o exoplanetas.

## Catálogo de datos validados (primer lote)

Datos ya verificados contra la fuente correspondiente, para las misiones del MVP. Primera pasada, no exhaustiva: sirve para no repetir la búsqueda, pero conviene una segunda revisión antes de darlos por cerrados.

El **Id** identifica el hecho. Lo usan los `hechos.json` de las misiones, así que no se cambia ni se reutiliza.

| Id | Tema | Dato | Valor | Fuente |
| --- | --- | --- | --- | --- |
| marte-radio | Marte | Radio ecuatorial | 3.396,2 km | [NSSDCA Mars Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html) |
| marte-lunas | Marte | Lunas | Dos: Fobos y Deimos | [NSSDCA Mars Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html) |
| marte-gravedad | Marte | Gravedad de superficie | 3,73 m/s² (0,38 de la terrestre) | [NSSDCA Mars Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html) |
| monte-olimpo-altura | Marte — Monte Olimpo | Altura | 21,9 km sobre el nivel de referencia marciano; el volcán más alto del sistema solar | [NASA — Olympus Mons](https://science.nasa.gov/photojournal/pj-olympus-mons-26/) |
| europa-radio | Europa (luna de Júpiter) | Radio medio | ≈1.560,8 km | JPL Solar System Dynamics |
| europa-periodo-orbital | Europa (luna de Júpiter) | Período orbital alrededor de Júpiter | ≈3,55 días terrestres | JPL Solar System Dynamics |
| europa-hielo | Europa (luna de Júpiter) | Rasgo distintivo | Superficie de hielo con probable océano subterráneo | NASA / JPL |
| argentina-satelites-conae | Argentina desde el espacio | Programa relevante | CONAE opera satélites de observación terrestre propios (serie SAC, SAOCOM) que fotografían el territorio argentino | [CONAE](https://www.conae.gov.ar) |
| tierra-vida | Tierra | Dato categórico | Es el único planeta conocido con vida | NASA |
| iss-laboratorio | ISS | Dato categórico | Es un laboratorio espacial construido entre varios países, donde astronautas viven y trabajan | NASA |
| iss-orbita | ISS | Escala aproximada | Orbita la Tierra a unos pocos cientos de kilómetros de altura, dando la vuelta al planeta varias veces por día | NASA |
| luna-satelite-natural | Luna | Dato categórico | Es el único satélite natural de la Tierra | NASA NSSDCA |
| luna-apolo-11 | Luna | Nombre a validar | Apolo 11 fue la misión que llevó a los primeros astronautas a caminar sobre la Luna | NASA History Office |
| bandera-colombia-colores | Colombia | Significado de los colores de la bandera | Amarillo, la riqueza del suelo; azul, el mar; rojo, el amor y la fuerza (versión de la Cancillería) | [Cancillería de Colombia](https://www.cancilleria.gov.co/politica-exterior/simbolos-patrios-y-otros-datos-de-interes) |
| bandera-argentina-sol | Argentina | Significado del sol de la bandera | Representa el nacimiento del país | [Casa Rosada](https://www.casarosada.gob.ar/informacion/actividad-oficial/9-noticias/51034-20-de-julio-la-bandera-nacional-es-adoptada-como-simbolo-patrio) |
| apolo-11-lugar | Luna — Apolo 11 | Lugar donde bajó | El Mar de la Tranquilidad, una zona oscura y bastante plana para lo que es la Luna | [NASA](https://science.nasa.gov/svs/a-new-look-at-the-apollo-11-landing-site/) |
| armstrong-primera-persona | Luna — Apolo 11 | Primera persona en caminar en la Luna | Neil Armstrong | [NASA](https://www.nasa.gov/mission/apollo-11/) |
| armstrong-frase | Luna — Apolo 11 | Frase de Neil Armstrong al pisar la Luna | Un pequeño paso para un hombre y un gran salto para la humanidad | [NASA](https://www.nasa.gov/history/apollo-11-mission-overview/) |
| curiosity-sin-personas | Marte — Curiosity | Tripulación del viaje a Marte | Viajó sin personas | [NASA/JPL](https://www.jpl.nasa.gov/news/nasa-launches-most-capable-and-robust-rover-to-mars/) |
| europa-aspecto | Europa (luna de Júpiter) | Aspecto | Más brillante que nuestra Luna, con muchas rayas marrones | [NASA](https://science.nasa.gov/jupiter/jupiter-moons/europa/europa-facts/) |
| europa-clipper-sonda | Europa Clipper | Tipo de nave | Sonda espacial: una nave que viaja sin personas | [NASA](https://ciencia.nasa.gov/mission/europaclipper/) |
| europa-clipper-cohete | Europa Clipper | Cohete que la llevó al espacio | Falcon Heavy | [NASA](https://science.nasa.gov/mission/europa-clipper/) |
| satelite-orbita | Satélites | Dato categórico | Un satélite es una máquina que da vueltas alrededor de la Tierra. | [NASA](https://spaceplace.nasa.gov/satellite/en/) |
| cohete-uso | Cohetes | Dato categórico | Un cohete sirve para enviar cosas al espacio. | Conocimiento general, aprobado por Facundo |
| sudamerica-sur | Tierra | Dato categórico | La punta de Sudamérica está en la parte de abajo de la Tierra (hemisferio sur). | Conocimiento general, aprobado por Facundo |
| argentina-antartida | Argentina | Dato categórico | El sur de Argentina está cerca de la Antártida, donde hay mucho hielo y pingüinos. | [Argentina.gob.ar](https://www.argentina.gob.ar/viaja-por-argentina/que-hacer/navegar-por-los-canales-antarticos) |
| europa-continente-norte | Tierra | Dato categórico | Europa está en la parte de arriba de la Tierra (hemisferio norte). | Conocimiento general, aprobado por Facundo |
| asia-norte | Tierra | Dato categórico | Casi toda Asia está en la parte de arriba de la Tierra (hemisferio norte). | Conocimiento general, aprobado por Facundo |
| argentina-sudamerica | Argentina | Dato categórico | Argentina está en Sudamérica. | [Argentina.gob.ar](https://www.argentina.gob.ar/pais) |
| bandera-argentina | Banderas | Dato categórico | La bandera de Argentina es celeste y blanca, con un sol en el medio. | [Argentina.gob.ar](https://www.argentina.gob.ar/pais/simbolos/bandera) |
| bandera-brasil | Banderas | Dato categórico | La bandera de Brasil es verde y amarilla, con un círculo azul. | [Ley 5.700 de Brasil](https://www.planalto.gov.br/ccivil_03/leis/l5700.htm) |
| bandera-colombia | Banderas | Dato categórico | La bandera de Colombia es amarilla, azul y roja. | [Presidencia de Colombia](https://wsp.presidencia.gov.co/asiescolombia/bandera_origenes.html) |
| saocom-falcon-9 | Satélites SAOCOM | Dato categórico | Un cohete Falcon 9 llevó al espacio el satélite argentino SAOCOM 1B. | [Argentina.gob.ar](https://www.argentina.gob.ar/noticias/se-lanzo-con-exito-el-satelite-argentino-saocom-1b) |
| saocom-argentinos | Satélites SAOCOM | Dato categórico | Los satélites SAOCOM son argentinos. | [Argentina.gob.ar](https://www.argentina.gob.ar/ciencia/conae/misiones-espaciales/saocom) |
| saocom-agua-suelo | Satélites SAOCOM | Dato categórico | Los satélites SAOCOM miden el agua que hay en el suelo. | [Argentina.gob.ar](https://www.argentina.gob.ar/ciencia/conae/misiones-espaciales/saocom) |
| saocom-agricultura | Satélites SAOCOM | Dato categórico | Los datos de los SAOCOM ayudan a las personas que cultivan alimentos. | [ESA](https://earth.esa.int/eogateway/missions/saocom) |
| satelites-fotos | Satélites | Dato categórico | Algunos satélites sacan fotos de la Tierra. | [NASA](https://spaceplace.nasa.gov/satellite/en/) |
| pinguinos-europa | Animales | Dato categórico | En Europa no viven pingüinos en la naturaleza. | [Programa Antártico Australiano](https://www.antarctica.gov.au/about-antarctica/animals/penguins/) |
| osos-panda-asia | Animales | Dato categórico | Los osos panda viven en Asia. | [Smithsonian](https://nationalzoo.si.edu/animals/giant-panda) |
| bandera-brasil-cielo | Banderas | Dato categórico | El círculo azul de la bandera de Brasil representa el cielo, con sus estrellas. | [Ley 5.700 de Brasil](https://www.planalto.gov.br/ccivil_03/leis/l5700.htm) |
| iss-gira-tierra | ISS | Dato categórico | La Estación Espacial da vueltas alrededor de la Tierra. | [NASA](https://www.nasa.gov/reference/international-space-station/) |
| iss-astronautas | ISS | Dato categórico | En la Estación Espacial viven y trabajan astronautas. | [NASA](https://www.nasa.gov/international-space-station/space-station-overview/) |
| crew-dragon-personas | Crew Dragon | Dato categórico | En la nave Crew Dragon viajan personas a la Estación Espacial. | [NASA](https://www.nasa.gov/humans-in-space/commercial-space/commercial-crew-program/) |
| crew-dragon-cohete | Crew Dragon | Dato categórico | Un cohete sube la Crew Dragon al espacio. | [NASA](https://www.nasa.gov/humans-in-space/commercial-space/commercial-crew-program/) |
| crew-dragon-falcon-9 | Crew Dragon | Dato categórico | Un cohete Falcon 9 lleva la Crew Dragon al espacio. | [NASA](https://www.nasa.gov/humans-in-space/commercial-space/commercial-crew-program/commercial-crew-program-overview/) |
| tierra-aspecto | Tierra | Dato categórico | La Tierra, vista desde el espacio, es azul y tiene nubes blancas. | [NASA](https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-earth/) |
| marte-rojo | Marte | Dato categórico | Marte es rojo. | [NASA](https://science.nasa.gov/mars/facts/) |
| jupiter-rayas | Júpiter | Dato categórico | Júpiter tiene rayas naranjas y blancas. | [NASA](https://science.nasa.gov/jupiter/jupiter-facts/) |
| iss-paneles | ISS | Dato categórico | La Estación Espacial tiene paneles solares afuera, que reciben la luz del Sol y dan energía. | [NASA](https://www.nasa.gov/reference/international-space-station/) |
| iss-lamparas | ISS | Dato categórico | Con la energía de los paneles se prenden las lámparas de la Estación Espacial. | [NASA](https://nasa.gov/johnson/HWHAP/station-solar-arrays) |
| iss-dormir | ISS | Dato categórico | Los astronautas duermen adentro de la Estación Espacial. | [NASA](https://www.nasa.gov/international-space-station/space-station-overview/) |
| iss-ventanas | ISS | Dato categórico | La Estación Espacial tiene ventanas para mirar afuera. | [NASA](https://www.nasa.gov/international-space-station/space-station-overview/) |
| iss-plantas | ISS | Dato categórico | En la Estación Espacial se estudia cómo crecen las plantas. | [NASA](https://science.nasa.gov/mission/veggie/) |
| semillas-plantas | Plantas | Dato categórico | De las semillas crecen plantas. | [NASA](https://www.nasa.gov/missions/station/nasa-teams-persevere-through-plant-challenges-in-space/) |
| iss-cientificos | ISS | Dato categórico | Algunos científicos viajan a la Estación Espacial. | [NASA](https://www.nasa.gov/missions/station/human-research-studying-astronaut-physiology/) |
| iss-flotar | ISS | Dato categórico | En la Estación Espacial las cosas y los astronautas flotan. | [NASA](https://www.nasa.gov/missions/station/human-research-studying-astronaut-physiology/) |
| iss-fuego | ISS | Dato categórico | En la Estación Espacial se estudia el fuego. | [NASA](https://www.nasa.gov/missions/station/iss-research/studying-combustion-and-fire-safety/) |
| iss-cuerpo | ISS | Dato categórico | En la Estación Espacial se estudia el cuerpo de los astronautas. | [NASA](https://www.nasa.gov/missions/station/human-research-studying-astronaut-physiology/) |
| luna-fases | Luna | Dato categórico | Desde la Tierra, algunas noches se ve la Luna entera y otras noches se ve solo una parte. | [NASA](https://science.nasa.gov/moon/moon-phases/) |
| iss-construida | ISS | Dato categórico | La Estación Espacial da vueltas alrededor de la Tierra y la construyeron las personas. | [NASA](https://www.nasa.gov/reference/international-space-station/) |
| luna-mares-sin-agua | Luna | Dato categórico | Los mares de la Luna no tienen agua líquida. | [NASA](https://science.nasa.gov/moon/facts/) |
| luna-tycho | Luna | Dato categórico | Tycho es un cráter de la Luna. | [NASA](https://science.nasa.gov/moon/lunar-craters/) |
| crateres-formacion | Cráteres | Dato categórico | Los cráteres se forman cuando una roca del espacio choca contra el suelo. | [NASA](https://science.nasa.gov/moon/lunar-craters/) |
| luna-apeninos | Luna | Dato categórico | Los Apeninos son montañas de la Luna y el Apolo 15 bajó cerca de ahí. | [NASA](https://www.nasa.gov/mission/apollo-15/) |
| apolo-11-huellas | Luna — Apolo | Dato categórico | Las marcas de las botas de los astronautas del Apolo 11 quedaron en la Luna. | [NASA](https://science.nasa.gov/svs/a-new-look-at-the-apollo-11-landing-site/) |
| apolo-15-auto | Luna — Apolo | Dato categórico | Los astronautas del Apolo 15 manejaron un auto en la Luna, después del viaje del Apolo 11. | [NASA](https://www.nasa.gov/mission/apollo-15/) |
| apolo-11-aguila | Luna — Apolo | Dato categórico | Los astronautas del Apolo 11 bajaron en la nave Águila y una parte de esa nave quedó en la Luna. | [NASA](https://science.nasa.gov/resource/apollo-11-landing-site/) |
| apolo-11-camara | Luna — Apolo | Dato categórico | Los astronautas del Apolo 11 dejaron una cámara de fotos en la Luna. | [NASA](https://www.nasa.gov/history/astronaut-still-photography-during-apollo/) |
| orion-luna | Orion | Dato categórico | Cuatro astronautas viajaron en la nave Orion alrededor de la Luna. | [NASA](https://www.nasa.gov/humans-in-space/orion-spacecraft/) |
| orion-sls | Orion | Dato categórico | Un cohete SLS lleva la nave Orion al espacio. | [NASA](https://www.nasa.gov/humans-in-space/space-launch-system/) |
| curiosity-robot | Marte — Curiosity | Dato categórico | Curiosity es un robot con ruedas que explora Marte. | [NASA](https://science.nasa.gov/mission/msl-curiosity/) |
| marte-rocoso | Marte | Dato categórico | Marte es un planeta de roca. | [NASA](https://science.nasa.gov/mars/facts/) |
| marte-hierro | Marte | Dato categórico | Marte se ve rojo porque su suelo tiene hierro oxidado. | [NASA](https://science.nasa.gov/mars/facts/) |
| venus-nubes | Venus | Dato categórico | Venus es un planeta de roca cubierto de nubes claras. | [NASA](https://science.nasa.gov/venus/venus-facts/) |
| jupiter-gigante | Júpiter | Dato categórico | Júpiter es un planeta gigante y tiene rayas. | [NASA](https://science.nasa.gov/jupiter/jupiter-facts/) |
| curiosity-gale | Marte — Curiosity | Dato categórico | Curiosity está en el cráter Gale. | [NASA](https://science.nasa.gov/mission/msl-curiosity/location-map/) |
| gale-formacion | Marte — Cráter Gale | Dato categórico | El cráter Gale se formó cuando una roca del espacio chocó contra Marte. | [NASA](https://science.nasa.gov/3d-resources/mars-trek-inside-gale-crater/) |
| monte-olimpo-volcan | Marte — Monte Olimpo | Dato categórico | El Monte Olimpo es un volcán de Marte. | [NASA](https://science.nasa.gov/mars/facts/) |
| marte-hielo-polos | Marte | Dato categórico | En los polos de Marte hay hielo. | [NASA](https://science.nasa.gov/mars/facts/) |
| luna-crateres | Luna | Dato categórico | En la Luna hay cráteres. | [NASA](https://science.nasa.gov/moon/lunar-craters/) |
| curiosity-ruedas | Marte — Curiosity | Dato categórico | Las piedras con punta gastaron las ruedas de Curiosity. | [NASA](https://science.nasa.gov/mission/mars-2020-perseverance/rover-components/) |
| curiosity-camara | Marte — Curiosity | Dato categórico | Curiosity tiene una cámara que saca fotos de Marte. | [NASA](https://science.nasa.gov/mission/msl-curiosity/science-instruments/) |
| curiosity-antena | Marte — Curiosity | Dato categórico | Curiosity tiene una antena que manda mensajes a la Tierra. | [NASA](https://mars.nasa.gov/multimedia/interactives/learncuriosity/index-2.html) |
| curiosity-cohete | Marte — Curiosity | Dato categórico | Un cohete Atlas V llevó a Curiosity al espacio. | [NASA](https://www.jpl.nasa.gov/news/nasa-launches-most-capable-and-robust-rover-to-mars/) |
| rover-definicion | Marte — Rovers | Dato categórico | Un rover es un robot con ruedas que explora el suelo de otro planeta. | [NASA](https://spaceplace.nasa.gov/mars-rovers/en/) |
| jupiter-mancha | Júpiter | Dato categórico | Júpiter tiene rayas y una mancha roja. | [NASA](https://science.nasa.gov/jupiter/jupiter-facts/) |
| jupiter-tormenta | Júpiter | Dato categórico | La mancha roja de Júpiter es una tormenta muy grande. | [NASA](https://science.nasa.gov/jupiter/jupiter-facts/) |
| saturno-anillos | Saturno | Dato categórico | Saturno tiene anillos grandes. | [NASA](https://science.nasa.gov/saturn/facts/) |
| neptuno-azul | Neptuno | Dato categórico | Neptuno es azul. | [NASA](https://science.nasa.gov/neptune/neptune-facts/) |
| europa-luna-jupiter | Europa (luna de Júpiter) | Dato categórico | Europa es una luna de Júpiter. | [NASA](https://science.nasa.gov/jupiter/jupiter-moons/europa/europa-facts/) |
| io-volcanes | Ío (luna de Júpiter) | Dato categórico | Ío es una luna de Júpiter y tiene cientos de volcanes. | [NASA](https://science.nasa.gov/jupiter/jupiter-moons/io/) |
| ganimedes-aspecto | Ganimedes (luna de Júpiter) | Dato categórico | Ganimedes es una luna de Júpiter y tiene partes claras y partes oscuras. | [NASA](https://science.nasa.gov/jupiter/jupiter-moons/ganymede/) |
| nubes-agua | Tierra | Dato categórico | Las nubes están hechas de gotitas de agua. | [NASA](https://science.nasa.gov/eclips/videos/what-are-clouds-are-made-of/) |
| hielo-agua | Agua | Dato categórico | El hielo es agua congelada. | Conocimiento general, aprobado por Facundo |
| europa-clipper-viaje | Europa Clipper | Dato categórico | La nave Europa Clipper está viajando hacia Júpiter. | [NASA](https://science.nasa.gov/mission/europa-clipper/) |

**Actualizado:** se sumaron datos básicos para Tierra, ISS y Luna.

Son datos categóricos simples, sin distancias, tamaños ni fechas exactas, según lo que definiste. El único nombre a validar es Apolo 11, sin fecha asociada.
