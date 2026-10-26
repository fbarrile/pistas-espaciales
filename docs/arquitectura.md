# Arquitectura

Dos fotos: cómo funciona hoy (según `main.py`) y adónde vamos (ver [ADR 0002](adr/0002-paquetes-de-mision-y-dos-repos.md)).

## Actual

Un solo repo. No hay motor ni archivo de misión: `main.py` genera un guion en el momento, lo valida, lo recorre por consola y lo pasa al divulgador. El juez de estilo y los evals corren aparte, a mano.

```mermaid
flowchart LR
    idea(["Idea suelta<br/>(input por consola)"])

    subgraph repo["pistas-espaciales"]
        direction LR
        cliente["agents/client.py<br/>cliente Gemini + MODEL"]
        guionista["Guionista<br/>agents/guionista.py"]
        guion[/"guion (JSON en memoria)"/]
        validador["Validador de forma<br/>evals/validacion.py"]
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

Dos repos. El de Misiones produce, revisa y publica paquetes; el motor reproduce cualquier paquete válido que reciba por URL. En el prototipo, los dos repos se clonan lado a lado y se sirven juntos.

```mermaid
flowchart LR
    subgraph misiones["Repo Misiones · pistas-espaciales"]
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

        validador["validador/<br/>guion.py · paquete.py<br/>python -m validador"]
        ci{{"GitHub Actions<br/>pytest + validador en cada PR"}}
        main[("main<br/>merge a 'publicada' = publicación")]
    end

    subgraph motorrepo["Repo Motor · pistas-espaciales-motor"]
        direction TB
        motor["Motor (HTML/CSS/JS estático)<br/>chequea formato y campos<br/>pictogramas de tipo · ruta · nave"]
        adulto["Pantalla del adulto<br/>nombre + aviso de BORRADOR"]
    end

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

    main -- "?paquete=../pistas-espaciales/misiones/{id}/<br/>(clones lado a lado, servidor estático)" --> motor
    motor --> adulto --> tablet
```

Fuera de alcance por ahora (la puerta queda abierta): descargar paquetes desde una URL remota, paquetes escritos por otras personas y la protección real de `main`, que necesita un repo público o GitHub Pro.
