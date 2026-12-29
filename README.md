# Pistas Espaciales

**[▶ Play the demo](https://pistas-espaciales.pages.dev/juego/)** · [Leer en español](README.es.md)

[![Mission 2: Bip the robot asks which planet the Space Station travels around, with three illustrated answers](docs/capturas/mision-2-paso-1.png)](https://pistas-espaciales.pages.dev/juego/)

*Pistas Espaciales* ("Space Clues") is a deduction game about space for children aged 4 and up, designed to be inclusive.

- **The game is in Spanish**, both text and voices.
- **Three missions are playable today.** Two more are drafts.
- It runs in the browser with nothing to install. On a phone or tablet, hold the device sideways.

## How it plays

Each mission is a chain of two or three steps, in the style of *Carmen Sandiego*. In each step, Bip the robot reads a clue aloud and the child picks one of three answers. The right answer opens the next step. A wrong answer gets a real fact about that option, and the child chooses again.

To include as many children as possible, the design is predictable and calm:

- Every mission follows the same structure, and nothing moves forward without a tap.
- There is no time limit, no score and no way to lose.
- The language is short and literal, without metaphors.
- Lumi, a little star, and Bip read everything aloud, so children do not need to know how to read.
- The launch sound is soft and can be turned off.

The game asks for no personal data and has no ads or analytics. Progress stays on the device.

## Missions

| # | Mission | Status |
| --- | --- | --- |
| 1 | La primera foto del satélite (The satellite's first photo) | Playable |
| 2 | Viaje a la Estación Espacial (Trip to the Space Station) | Playable |
| 3 | La cámara del Apolo 11 (The Apollo 11 camera) | Playable |
| 4 | Las ruedas de Curiosity (Curiosity's wheels) | Draft |
| 5 | ¿Dónde está Lumi? (Where is Lumi?) | Draft |

Finishing a mission unlocks the next one.

Draft missions are work in progress and have not been fully reviewed. They are in this repo, but not on the public site.

## How it works

```mermaid
flowchart LR
    subgraph editorial["Editorial pipeline"]
        writer["Writer agent<br/>drafts a script"]
        checks["Fact and style agents<br/>flag problems"]
        human["Human<br/>edits and approves"]
        writer --> human
        checks --> human
    end

    package["Mission package<br/>misiones/{id}/"]
    validator["Validator<br/>validador/"]
    build["Site build<br/>publicar/"]
    engine["Game engine<br/>juego/"]
    cloudflare{{"Cloudflare Pages"}}
    player(["Player's browser"])

    human --> package --> validator
    validator -- "valid packages" --> build
    engine --> build
    build -- "published missions only" --> cloudflare --> player
```

- **Mission package:** a folder with the mission's text, images, audio and facts. The engine contains no missions, so a new mission of an existing type needs no engine changes.
- **Validator:** checks each package without using the network. It looks at structure, file paths, unsafe SVG content and photo metadata, and requires every fact in a published mission to be verified. It runs on every pull request and again during the site build.
- **Site build:** copies only what is on an allowlist: the engine and the missions marked `publicada` (published). Drafts, internal notes and fact lists stay out. It also writes the security headers.
- **Cloudflare Pages:** publishes the site on every merge to `main`.
- **Agents:** Python scripts that call Gemini. They help write and review scripts, and are not part of the game. Facts are checked against a [catalog with sources](Doc/catalogo-de-hechos.md).

The engine is plain HTML, CSS and JavaScript, with no build step and no dependencies.

## How I built it

I worked from a [spec](https://github.com/fbarrile/pistas-espaciales/issues/1) split into issues. Claude Code agents did most of the coding on branches. CI ran the tests and the validator on each pull request, and I decided what to merge.

**What AI did:** Claude co-wrote most commits and wrote most mission scripts. Gemini drafted the first mission's original clues. ElevenLabs generated the voices.

**What I decided:** the ideas behind missions 2, 3 and 4, the photos in missions 2 to 5, and the voices. I also approved all [84 facts](Doc/Datos%20para%20revisar.md) used in the five missions.

Three decisions and their trade-offs:

- **Checks without a model before publishing.** They are repeatable and free, but cannot judge tone or meaning.
- **Facts approved by a person.** An AI verdict is never enough to publish, but each mission takes longer.
- **Missions separate from the engine.** Most new missions need no code, but a new mission type changes both the format and the engine.

**A real limit:** no specialist in inclusion or early childhood education has reviewed the game yet.

## Run it locally

You need Python 3. From the repo folder:

```bash
SITIO="$(mktemp -d)" && python3 -m publicar "$SITIO" && python3 -m http.server 8123 --bind 127.0.0.1 --directory "$SITIO"
```

Then open [http://127.0.0.1:8123/juego/](http://127.0.0.1:8123/juego/). Add `--con-borradores` after `"$SITIO"` in the first command to include the drafts.

To run the tests, which make no model calls:

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && pytest
```

The [Spanish README](README.es.md) covers the editorial pipeline, audio generation and adding photos.

## Learn more

These documents are in Spanish.

- [Architecture](docs/arquitectura.md)
- [Product requirements](Doc/PRD.md)
- [Decision records](docs/adr/)
- [Security review](docs/seguridad/informe-2026-12-28.md)

## Credits

- **Photos:** NASA and the U.S. Space Force. Each mission's `NOTAS.md` file lists its photos, credits and original links.
- **Voices:** generated with [ElevenLabs](https://elevenlabs.io) on its free plan. The audio files may not be used commercially.
