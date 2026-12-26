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

**Actualizado:** se sumaron datos básicos para Tierra, ISS y Luna.

Son datos categóricos simples, sin distancias, tamaños ni fechas exactas, según lo que definiste. El único nombre a validar es Apolo 11, sin fecha asociada.
