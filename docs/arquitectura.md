# Arquitectura

Dos fotos: cómo funciona hoy (según `main.py`) y adónde vamos (ver [ADR 0002](adr/0002-paquetes-de-mision-y-dos-repos.md) y [ADR 0003](adr/0003-un-solo-repo-y-juego-en-la-web.md)).

## Actual

El motor, en `juego/`, lee `misiones/indice.json` y reproduce los paquetes. `python -m publicar` arma el sitio con las misiones publicadas, y Cloudflare Pages lo publica con cada merge a `main`: [pistas-espaciales.pages.dev/juego/](https://pistas-espaciales.pages.dev/juego/). Hay cinco paquetes en `misiones/`, tres publicados y dos en borrador, y `python -m validador` los revisa. Aparte, en el pipeline editorial, `main.py` genera un guion en el momento, lo valida, lo recorre por consola y lo pasa al divulgador. El juez de estilo y los evals corren aparte, a mano.

```mermaid
flowchart LR
    idea(["Idea suelta<br/>(input por consola)"])

    subgraph repo["pistas-espaciales"]
        direction LR
        cliente["agents/client.py<br/>cliente Gemini + MODEL"]
        guionista["Guionista<br/>agents/guionista.py"]
        guion[/"guion (JSON en memoria)"/]
        validador["Validador de forma<br/>validador/guion.py"]
        consola["Recorrido por consola<br/>main.py · jugar_pasos"]
        divulgador["Divulgador científico<br/>agents/divulgador.py"]
        fuentes["agents/fuentes.py"]
        catalogo[("Doc/catalogo-de-hechos.md")]
        oficiales[("Doc/fuentes-oficiales-universo.md")]
        veredictos[/"veredictos"/]

        juez["Juez de estilo<br/>evals/estilo.py (a mano)"]
        evals["evals/run_guionista.py<br/>evals/run_divulgador.py (a mano)"]
    end

    gemini{{"API de Gemini"}}

    idea --> guionista --> guion --> validador
    validador -- "sin errores" --> consola --> divulgador --> veredictos
    validador -- "con errores" --> fin(["exit 1"])
    catalogo --> fuentes
    oficiales --> fuentes
    fuentes --> divulgador
    guionista -.-> cliente
    divulgador -.-> cliente
    juez -.-> cliente
    cliente -.-> gemini
    guion -. "guion guardado" .-> juez
    evals -.-> validador
```

## Objetivo

Un solo repo, dividido por carpetas. El pipeline editorial produce y revisa los paquetes de `misiones/`; el motor, en `juego/`, reproduce cualquier paquete válido que reciba por URL. El juego y las misiones publicadas salen juntos a la web.

```mermaid
flowchart LR
    subgraph misiones["Misiones y pipeline editorial"]
        direction TB

        subgraph editorial["Pipeline editorial"]
            direction LR
            idea(["Idea suelta"]) --> guionista["Guionista"]
            guionista --> guion[/"guion (borrador de las Pistas)"/]
            divulgador["Divulgador científico"]
            juez["Juez de estilo"]
            humano["Facundo<br/>(autismo · nivel inicial)"]
        end

        subgraph fuentesbox["Fuentes"]
            catalogo[("Doc/catalogo-de-hechos.md<br/>con columna Id")]
            oficiales[("Doc/fuentes-oficiales-universo.md")]
        end

        subgraph paquete["misiones/{id}/ · paquete de misión"]
            mision["mision.json<br/>formato · id · estado · tipo<br/>Inicio · Pistas · Llegada"]
            hechos["hechos.json<br/>pendiente | verificado → Id"]
            assets["assets/<br/>vistas · foto · figurita"]
            notas["NOTAS.md"]
        end

        validador["validador/<br/>guion.py · paquete.py · svg.py · foto.py<br/>python -m validador"]
        ci{{"GitHub Actions<br/>pytest + validador en cada PR"}}
        main[("main<br/>merge a 'publicada' = publicación")]
    end

    subgraph juego["juego/ · Motor"]
        direction TB
        motor["Motor (HTML/CSS/JS estático)<br/>chequea formato y campos<br/>pictogramas de tipo · ruta · nave"]
        portada["Portada<br/>JUGAR + aviso de BORRADOR"]
        adulto["Para quien acompaña<br/>guía rápida + ajustes"]
    end

    sitio{{"Cloudflare Pages<br/>juego/ + paquetes publicados"}}
    tablet(["Tablet del chico"])

    guion -- "materia prima" --> humano
    humano -- "escribe y edita en un PR" --> paquete
    paquete --> divulgador
    paquete --> juez
    catalogo --> divulgador
    oficiales --> divulgador
    divulgador -- "veredictos (no escribe hechos.json)" --> humano
    juez -- "problemas de estilo" --> humano
    humano -- "verifica y agrega al catálogo" --> catalogo
    guion -.-> validador
    paquete --> ci
    validador --> ci
    catalogo -. "ids válidos" .-> validador
    ci -- "verde" --> main

    paquete -- "?paquete=../misiones/{id}/" --> motor
    motor --> portada --> adulto
    main -- "publica" --> sitio
    juego --> sitio --> tablet
```

Fuera de alcance por ahora (la puerta queda abierta): descargar paquetes desde otro sitio, paquetes escritos por otras personas y la protección real de `main`, que necesita un repo público o GitHub Pro.
