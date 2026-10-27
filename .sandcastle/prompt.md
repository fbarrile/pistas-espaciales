# Contexto

Trabajás en "Pistas Espaciales", un juego de deducción para chicos de 4 años.
Antes de empezar, leé:

- `CLAUDE.md`: las reglas del proyecto.
- `GLOSSARY.md` y `docs/adr/`: el vocabulario y las decisiones del proyecto.
- `.sandcastle/issue-1.md`: el spec completo (contexto, no lo implementes entero).
- `.sandcastle/issue-{{TICKET}}.md`: el ticket que tenés que implementar, con
  sus comentarios. Si hay un brief de triage en los comentarios, ese brief
  manda sobre el cuerpo original del ticket.

# Tarea

Implementá el ticket #{{TICKET}} siguiendo sus criterios de aceptación.

Reglas para esta corrida:

1. **Solo el ticket #{{TICKET}}.** No implementes nada que no esté en el
   ticket. El ticket es el plan aprobado. Si encontrás un cambio necesario que
   no está en el ticket y cae en los casos de la regla de plan de CLAUDE.md, no
   lo hagas: anotalo en el resumen final.
2. **Nada que llame al modelo.** No corras evals ni ningún comando que haga
   llamadas a Gemini, Groq u otro modelo. Los criterios que dependen de un eval
   los cierra Facundo después de revisar: marcalos como "pendiente de Facundo"
   en el resumen y anotá el comando exacto para correrlos.
3. **Python 3.9.** El código tiene que funcionar en Python 3.9. No uses `match`,
   tipos con `X | Y` ni otra sintaxis de versiones más nuevas.
4. **Tests.** `python3 -m pytest tests/ -q` tiene que pasar antes de cada
   commit. No modifiques un test existente para que pase, salvo que el ticket
   cambie justamente ese comportamiento; en ese caso, explicalo en el resumen.
5. **Credenciales.** No crees, leas ni commitees archivos `.env` ni API keys.
6. **Commits.** Hacé commits chicos, uno por parte del ticket. Excepción: si
   un commit cambia el contrato o el comportamiento de un agente, su spec en
   `specs/` va en ese mismo commit. Cada mensaje referencia el ticket, por
   ejemplo: `#{{TICKET}}: descripción del cambio`. No hagas push ni toques los
   issues de GitHub.
7. **Español.** Todo texto en español, incluidos los prompts, va con tildes y
   eñes.
8. **Lo que solo se verifica en GitHub.** El CI (GitHub Actions) corre recién
   cuando Facundo abre el pull request. No lo podés ejecutar desde acá: dejá el
   workflow listo, corré localmente los mismos comandos que corre el CI, y marcá
   como "pendiente de Facundo" el criterio de que el CI pase en el PR.

# Fin

Cuando termines, escribí un resumen final con:

- Cada criterio de aceptación: hecho, no hecho, parcial o pendiente de
  Facundo, y por qué.
- Los comandos exactos de los evals que tiene que correr Facundo.
- Los cambios fuera del ticket que encontraste y no hiciste.
- Cualquier decisión que hayas tenido que tomar y no estaba en el ticket.

Después del resumen, escribí <promise>COMPLETE</promise>.