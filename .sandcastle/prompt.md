# Contexto

Trabajás en "Pistas Espaciales", un juego de deducción para chicos de 4 años.
Antes de empezar, leé:

- `CLAUDE.md`: las reglas del proyecto.
- `GLOSSARY.md` y `docs/adr/`: el vocabulario y las decisiones del proyecto.
- `.sandcastle/issue-1.md`: el spec completo (contexto, no lo implementes entero).
- `.sandcastle/issue-2.md`: el ticket que tenés que implementar.

# Tarea

Implementá el ticket #2, "Paso con 3 opciones y devolución, en todo el
pipeline del guionista", siguiendo sus criterios de aceptación.

Reglas para esta corrida:

1. **Solo el ticket #2.** No implementes nada de los tickets #3 a #6 ni del
   spec que no esté en el #2. El ticket es el plan aprobado. Si encontrás un
   cambio necesario que no está en el ticket y cae en los casos de la regla de
   plan de CLAUDE.md, no lo hagas: anotalo en el resumen final.
2. **Nada que llame al modelo.** No corras el eval del guionista ni ningún
   comando que haga llamadas a Gemini, Groq u otro modelo. El último criterio
   de aceptación del ticket ("el eval del guionista se corrió a mano") lo
   cierra Facundo después de revisar: marcalo como "pendiente de Facundo" en
   el resumen y anotá el comando exacto para correrlo.
3. **Python 3.9.** El código tiene que funcionar en Python 3.9. No uses `match`,
   tipos con `X | Y` ni otra sintaxis de versiones más nuevas.
4. **Tests.** `pytest tests/ -q` tiene que pasar antes de cada commit. No
   modifiques un test existente para que pase, salvo que el ticket cambie
   justamente ese comportamiento; en ese caso, explicalo en el resumen.
5. **Credenciales.** No crees, leas ni commitees archivos `.env` ni API keys.
6. **Commits.** Hacé commits chicos, uno por parte del ticket. Cada mensaje
   referencia el ticket, por ejemplo: `#2: validador exige 3 opciones`. No
   hagas push ni toques los issues de GitHub.

# Fin

Cuando termines, escribí un resumen final con:

- Cada criterio de aceptación del ticket #2: hecho, no hecho o parcial, y por qué.
- El comando exacto para correr el eval del guionista.
- Los cambios fuera del ticket que encontraste y no hiciste.
- Cualquier decisión que hayas tenido que tomar y no estaba en el ticket.

Después del resumen, escribí <promise>COMPLETE</promise>.