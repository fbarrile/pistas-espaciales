title:	Paso con 3 opciones y devolución, en todo el pipeline del guionista
state:	OPEN
author:	fbarrile (Facundo)
labels:	ready-for-agent
comments:	0
assignees:	
projects:	
milestone:	
issue-type:	
parent:	fbarrile/pistas-espaciales#1
sub-issues:	
sub-issues-completed:	
blocked-by:	
blocking:	fbarrile/pistas-espaciales#3
number:	2
--
## Parent

#1

## What to build

El guionista genera **pasos** con el contrato nuevo, y todo el pipeline que ya existe lo entiende. Cada paso tiene una **pista** y exactamente 3 **opciones**, con una sola correcta. Cada opción trae su texto y su **devolución**. Desaparecen el mensaje de acierto y el mensaje de error del paso: su lugar lo ocupa la devolución de cada opción (ver GLOSSARY y ADR 0001).

Cuando el ticket esté terminado, el autor de contenido puede pedir un guion nuevo y recorrerlo por consola. Al elegir una opción, ve su devolución; si la opción es incorrecta, el paso se repite.

## Acceptance criteria

- [ ] El prompt del guionista pide exactamente 3 opciones por paso, una sola correcta, y que ninguna opción incorrecta cumpla la pista.
- [ ] El prompt pide, para cada opción incorrecta, una devolución con un dato real sobre esa opción que la diferencie de la pista. Para la correcta, una devolución que confirme por qué es correcta.
- [ ] El validador de guion exige 3 opciones exactas por paso, cada una con un texto y una devolución no vacíos. También exige que el índice correcto sea entero y esté en rango, y no acepta el formato viejo (mensaje de acierto o de error).
- [ ] El recorrido por consola muestra la devolución de la opción elegida y, si es incorrecta, vuelve a pedir una opción en el mismo paso.
- [ ] El juez de estilo incluye las devoluciones entre los textos que revisa.
- [ ] Los guiones de prueba del eval del divulgador usan el formato nuevo y pasan el validador.
- [ ] Existe la spec del guionista: contrato de input/output y reglas de comportamiento con el formato nuevo.
- [ ] El README describe el formato nuevo del paso.
- [ ] Los tests unitarios cubren las reglas nuevas del validador (2 o 4 opciones, devolución vacía, formato viejo) y pasan.
- [ ] El eval del guionista se corrió a mano con el formato nuevo y su resultado queda en el resumen final.

## Blocked by

None (can start immediately).

