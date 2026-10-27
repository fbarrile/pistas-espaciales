title:	Validador fuera de evals/ y CI en cada PR
state:	OPEN
author:	fbarrile (Facundo)
labels:	ready-for-agent
comments:	1
assignees:	
projects:	
milestone:	
issue-type:	
parent:	fbarrile/pistas-espaciales#1
sub-issues:	
sub-issues-completed:	
blocked-by:	
blocking:	fbarrile/pistas-espaciales#3
number:	9
--
## Parent

#1

## What to build

El validador de forma sale de `evals/` y pasa a ser un módulo propio, `validador/`, en la raíz del repo, y cada PR corre los tests y el validador en GitHub Actions (ADR 0002). Es un refactor sin cambio de comportamiento: `validar_guion` sigue devolviendo exactamente los mismos errores. Prepara el terreno para el validador de paquete del #3.

## Acceptance criteria

- [ ] `evals/validacion.py` se mueve a `validador/guion.py`, sin cambios de comportamiento. `evals/validacion.py` deja de existir.
- [ ] Se actualizan los imports de `main.py`, `evals/run_guionista.py`, `evals/run_divulgador.py` (si lo usa) y los tests.
- [ ] Existe `python -m validador <ruta>`: valida un guion guardado (`.json`), muestra los errores y sale con código distinto de 0 si hay alguno. Cuando exista el validador de paquete (#3), la misma entrada recibe una carpeta `misiones/<id>/`.
- [ ] Hay un workflow de GitHub Actions que corre en cada PR a `main`: instala dependencias, corre `pytest` y corre `python -m validador` sobre cada carpeta de `misiones/` (si todavía no hay ninguna, el paso pasa).
- [ ] El workflow no usa red al modelo ni secretos: los evals no corren en CI.
- [ ] CLAUDE.md:
  - el validador vive en `validador/`, no en `evals/`;
  - hay dos repos: Misiones (este, con el pipeline editorial y los paquetes) y Motor (`pistas-espaciales-motor`, ADR 0002);
  - regla nueva: no se pushea directo a `main` ni se mergea un PR con el CI en rojo. La rama no se puede proteger en la cuenta Free con repo privado; antes de aceptar misiones de otras personas hay que activar la protección real.
- [ ] README: estructura del proyecto, arquitectura y cómo correr el validador, alineados con lo de arriba. Enlaza a `docs/arquitectura.md`.
- [ ] La spec del guionista apunta a `validador/guion.py::validar_guion`.
- [ ] Todos los tests pasan.

## Blocked by

Ninguno.

author:	fbarrile
association:	owner
edited:	false
status:	none
--
Aclaración antes de implementar: el workflow usa Python 3.9 (igual que la Mac de Facundo). Si actions/setup-python no la ofrece, usar la versión más baja disponible y anotarlo en el resumen.
--
