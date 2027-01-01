# Pistas Espaciales

**[▶ Jugar](https://pistas-espaciales.pages.dev/juego/)** · [Read in English](README.md)

Juego de deducción espacial para chicos desde los 4 años, pensado para ser inclusivo. Los textos los narran **Lumi** y **Bip**.

Se pueden jugar tres misiones. Las misiones en borrador son trabajo en curso y no están revisadas: están en este repo, pero no en el sitio público.

Este repositorio contiene el juego, las misiones y el prototipo del **pipeline editorial**: agentes que generan y validan los guiones de las misiones.

## Cómo funciona el juego

- Cada misión es una cadena de 2-3 **pasos**.
- Cada paso trae una **pista** narrada y exactamente **3 opciones** de elección múltiple, estilo Carmen Sandiego. Una sola opción es la correcta.
- Elegir bien revela el paso siguiente. No se juntan pistas para elegir al final: cada paso es una decisión.

### Formato del paso

Cada paso tiene una `pista_narrada`, exactamente 3 `opciones` y el `indice_correcto` (la posición, empezando en 0, de la única opción correcta). Cada opción es un objeto con su `texto` y su `devolucion`:

```json
{
  "pista_narrada": "...",
  "opciones": [
    {"texto": "opción A", "devolucion": "lo que dice Bip si eligen A"},
    {"texto": "opción B", "devolucion": "lo que dice Bip si eligen B"},
    {"texto": "opción C", "devolucion": "lo que dice Bip si eligen C"}
  ],
  "indice_correcto": 0
}
```

La **devolución** es lo que dice Bip después de elegir una opción. Para la correcta, confirma por qué lo es; para una incorrecta, da un dato real sobre esa opción que la diferencia de la pista: el error también enseña. El contrato completo del guionista está en [`specs/guionista.md`](specs/guionista.md).

## Reglas de contenido

- Lenguaje literal y simple, sin dobles sentidos ni metáforas.
- Frases cortas, tono calmo y amable.
- Nunca usar "perdido" ni "muerto". Preferir "apagado" o "jugando a las escondidas".

## Arquitectura (pipeline editorial)

Flujo de `main.py`:

```
idea suelta → Guionista → guion → Validador de forma → recorrido por consola → Divulgador científico → veredictos
                                                                                        ↑
                                                                    Doc/catalogo-de-hechos.md
                                                                    Doc/fuentes-oficiales-universo.md
```

Aparte, a mano:

```
guion guardado → Juez de estilo → problemas de estilo
```

- **Guionista** (agente, produce): devuelve tarjeta de misión, pasos (cada uno con su pista y 3 opciones con devolución), resolución, bitácora y lista de hechos categóricos. Contrato completo en [`specs/guionista.md`](specs/guionista.md).
- **Validador de forma** ([`validador/guion.py`](validador/guion.py), sin red): revisa que el JSON del guion tenga la forma esperada antes de recorrerlo. Si falla, muestra los errores y el guion no se recorre. Vive en `validador/` (no en `evals/`): no consume cuota y lo corre el CI. Se puede correr suelto con `python -m validador <guion.json>`.
- **Divulgador científico** (agente, evalúa): valida cada hecho contra el catálogo de hechos confirmados (`Doc/catalogo-de-hechos.md`) y usa `Doc/fuentes-oficiales-universo.md` como lista de fuentes. Los dos se leen en [`agents/fuentes.py`](agents/fuentes.py). Hecho simple → `aprobado` o `no_verificable`. Superlativo o comparación → revisión humana.
- **Juez de estilo** (agente, evalúa): chequeo aparte, independiente del guionista y del divulgador. Marca metáforas, dobles sentidos y palabras prohibidas en el texto narrado; no opina de precisión científica. No corre dentro de `main.py`: se corre a mano sobre un guion guardado con `python -m evals.estilo <guion.json>`.
- **Revisión humana**: una persona revisa que la misión sea inclusiva y adecuada para nivel inicial. No se automatiza porque todavía no hay una fuente documentada real.

## Instalación

Para jugar en tu computadora alcanza con Python 3: pasá directo a [Jugar](#jugar). Esta sección y la siguiente son para el pipeline editorial y los tests.

El pipeline requiere Python 3 y una API key gratuita de Gemini ([aistudio.google.com/apikey](https://aistudio.google.com/apikey)).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuración

El código lee `GEMINI_API_KEY` desde las variables de entorno, no directamente desde el archivo `.env`. Guardá la key en `.env`:

```
GEMINI_API_KEY=tu-key-aca
```

y cargala en cada terminal nueva:

```bash
set -a; source .env; set +a
```

> No subas `.env` a ningún repositorio.

## Jugar

El juego está en `juego/` y es una web estática. Desde la carpeta del repo, armá una copia del sitio en una carpeta temporal nueva y servila:

```bash
SITIO="$(mktemp -d)" && python3 -m publicar "$SITIO" --con-borradores && python3 -m http.server 8123 --bind 127.0.0.1 --directory "$SITIO"
```

Después abrí [http://127.0.0.1:8123/juego/](http://127.0.0.1:8123/juego/). Para ver un cambio, cortá el servidor con Ctrl+C y corré el comando de nuevo.

No sirvas la carpeta del repo: una misión con código malicioso podría leer `.env`. Tampoco saques `--bind 127.0.0.1`: sin eso, cualquiera en tu red podría abrir los borradores.

- El orden de las misiones está en `misiones/indice.json`. Una misión con `"id": null` todavía no tiene paquete y se ve en gris.
- Para probar una misión sin pasar por las anteriores: `juego/?paquete=../misiones/<id>/`. No cambia el avance.
- Cada frase suena con su audio, si la misión lo trae en el campo `audios`. Si no, la dice la voz del navegador. Se elige primero una del dispositivo, y Lumi y Bip tienen cada uno la suya. El adulto puede cambiarlas en "Para quien acompaña", que se abre manteniendo apretado el botón de la portada. Esa opción aparece solo si alguna misión no trae audios.

## Generar los audios

Las voces son de ElevenLabs. Los audios se generan una vez y se guardan en el repo: jugar no usa ElevenLabs ni gasta créditos. Agregá `ELEVENLABS_API_KEY=...` a tu `.env` y cargalo como en Configuración.

```bash
python -m voces misiones/foto-satelite
```

Eso cuenta cuántos caracteres faltan, sin costo. Con `--generar` los pide, y solo los que faltan o cambiaron. Las frases del motor se generan con `python -m voces juego`. Las voces elegidas están en `voces/frases.py`.

## Sumar una foto

Las fotos se publican tal cual, y pueden traer datos como el lugar donde se sacaron o un correo. El validador rechaza las que tienen metadatos. Para quitarlos, sin perder calidad:

```bash
python -m validador.foto misiones/<id>/assets/<foto>.jpg
```

Reemplaza el archivo. Antes, anotá en `NOTAS.md` de dónde salió la foto y quién la sacó.

## Armar el sitio web

```bash
python -m publicar sitio
```

Crea la carpeta `sitio/` con el motor y las misiones en estado `publicada`, y nada más. Las que están en borrador figuran como todavía no listas. Con `--con-borradores` las incluye: es solo para un sitio de prueba con acceso restringido. También escribe `404.html`, la pantalla para las direcciones que no existen, y `_headers`, con las cabeceras de seguridad que aplica Cloudflare Pages. Si cambia la política de `juego/index.html`, hay que cambiarla también en `publicar/sitio.py`: un test avisa si no coinciden.

### Cómo se publica

El sitio está en [pistas-espaciales.pages.dev/juego/](https://pistas-espaciales.pages.dev/juego/). Lo publica Cloudflare Pages, que está conectado a este repo:

- **Cada merge a `main` actualiza el sitio público.** Cloudflare no espera al CI: por eso no se mergea un PR con el CI en rojo.
- **Cada push a otra rama crea una vista previa** con su propia dirección. Para abrirla hay que iniciar sesión con Cloudflare Access.
- **Para publicar una misión**, su `mision.json` pasa a `"estado": "publicada"` y se mergea a `main`.

## Uso del pipeline editorial

Generar y validar el guion de una misión (el guionista genera el guion, se recorre por consola para revisarlo y el divulgador valida los hechos). Es una herramienta de producción de contenido, no el juego final:

```bash
python main.py
```

Correr el eval del guionista (5 ideas de prueba, valida la forma del JSON):

```bash
python -m evals.run_guionista                        # solo valida
python -m evals.run_guionista --salida evals/resultados   # guarda cada guion
```

Validar la forma de un guion guardado (sin red, no consume cuota):

```bash
python -m validador evals/resultados/la_Luna.json
```

Muestra los errores de forma y sale con código distinto de 0 si hay alguno. La misma entrada valida un paquete de misión:

```bash
python -m validador misiones/foto-satelite
```

El formato del paquete está en el [ADR 0002](docs/adr/0002-paquetes-de-mision-y-dos-repos.md).

Tests (no llaman a Gemini):

```bash
pytest
```

## Integración continua

Hay un workflow de GitHub Actions ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) que corre en cada pull request a `main`: instala las dependencias, corre `pytest` y corre `python -m validador` sobre cada carpeta de `misiones/`. No llama al modelo ni usa secretos (los evals no corren en CI).

No se pushea directo a `main` ni se mergea un PR con el CI en rojo. La rama todavía no se puede proteger (cuenta Free con repo privado); antes de aceptar misiones de otras personas hay que activar la protección real.

## Estructura del proyecto

```
main.py            Flujo interactivo de contenido: guionista → revisión del guion → divulgador
agents/
  client.py        Cliente de Gemini y modelo usado
  prompts.py       Prompts del guionista y del divulgador
  guionista.py     Genera el guion
  divulgador.py    Valida los hechos del guion
  fuentes.py       Arma el catálogo leyendo los .md de Doc/
validador/
  guion.py         Validador de forma del guion (función pura, sin red)
  paquete.py       Validador del paquete de misión
  svg.py           Revisa que un SVG sea solo un dibujo, sin código
  foto.py          Detecta y quita los metadatos de las fotos
  audios.py        Avisa si faltan o sobran audios en una misión
  __main__.py      Entrada python -m validador
publicar/          Arma la carpeta del sitio web
voces/             Genera los audios con ElevenLabs; se corre a mano
juego/             El motor: la web que reproduce las misiones
misiones/          Un paquete por misión, y el índice con el orden
evals/             Evals con red (guionista, divulgador, juez de estilo); no corren solos
tests/             Tests unitarios (sin red)
.github/workflows/ CI: pytest + validador en cada PR
specs/             Contrato de cada agente
Doc/               Documentos de diseño y fuentes
docs/              Arquitectura, decisiones (ADR) e informe de seguridad
```

El juego y las misiones viven en este mismo repo. `misiones/` tiene un paquete por misión y `juego/` tiene el **Motor**, una web estática que reproduce cualquier paquete válido. El detalle está en el [ADR 0003](docs/adr/0003-un-solo-repo-y-juego-en-la-web.md) y en la [arquitectura](docs/arquitectura.md).

## Fuentes de datos

`Doc/fuentes-oficiales-universo.md` son las únicas fuentes válidas para el divulgador. No se inventan datos, aunque suenen razonables: lo que no está en el catálogo se marca `no_verificable`. El catálogo se lee directamente de los `.md` de `Doc/`, que son la fuente de verdad.

## Documentación de diseño

- [Arquitectura](docs/arquitectura.md)
- [ADR 0002 — Paquetes de misión](docs/adr/0002-paquetes-de-mision-y-dos-repos.md)
- [ADR 0003 — Un solo repo y el juego en la web](docs/adr/0003-un-solo-repo-y-juego-en-la-web.md)
- [PRD](Doc/PRD.md)
- [Misiones del MVP](Doc/Misiones%20del%20MVP.md)
- [Sistema multi-agente (pipeline editorial)](Doc/sistema-multi-agente.md)
- [Fuentes oficiales del universo](Doc/fuentes-oficiales-universo.md)
- [Catálogo de hechos](Doc/catalogo-de-hechos.md)

## Problemas frecuentes

- **"Falta la variable de entorno GEMINI_API_KEY"**: falta cargar el `.env` en esa terminal (ver Configuración).
- **Modelo no encontrado**: indicá otro con `GEMINI_MODEL=otro-modelo python main.py`, o cambiá el que viene por defecto en [agents/client.py](agents/client.py). Los nombres vigentes están en [ai.google.dev/gemini-api/docs/models](https://ai.google.dev/gemini-api/docs/models).
- **Error 429 o de cuota**: es el límite del plan gratuito. Esperá un rato y reintentá.

## Licencias

El código usa la licencia [MIT](LICENSE). Los textos de las misiones, los documentos y los dibujos propios usan [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.es), sin uso comercial. Las fotos y las voces tienen sus propias condiciones. El detalle está en [LICENCIAS.md](LICENCIAS.md).
