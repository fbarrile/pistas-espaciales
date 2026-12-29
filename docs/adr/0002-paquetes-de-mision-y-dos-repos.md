# Misiones como paquetes, en un repo separado del motor

> **Reemplazado en parte por el [ADR 0003](0003-un-solo-repo-y-juego-en-la-web.md):** el motor y las misiones viven en un solo repo. El resto sigue vigente.

Hasta ahora la misión vivía como texto en "Misiones del MVP.md" y el único recorrido posible era el de `main.py` por consola, sobre un guion recién generado. Decidimos que cada misión sea un **paquete de misión** (una carpeta autocontenida) y que el juego sea un **motor** que reproduce cualquier paquete válido. Los paquetes y todo el pipeline editorial (guionista, divulgador, juez de estilo, validador, catálogo de hechos y fuentes) viven en el repo de Misiones (`pistas-espaciales`); el motor vive en un repo nuevo (`pistas-espaciales-motor`). Así lo que llega a los chicos se controla con pull requests: el validador corre en cada PR y el merge que pasa un paquete a `publicada` es la publicación.

Las descargas de misiones nuevas y las misiones escritas por otras personas quedan fuera de alcance. Las decisiones de abajo son las que les dejan la puerta abierta.

## El paquete

```
misiones/<id>/
  mision.json   ← lo que el motor reproduce: identificación, Inicio, Pistas, Llegada
  hechos.json   ← hechos de la misión, con estado y referencia al catálogo
  assets/       ← vistas, foto del encargo, figurita
  NOTAS.md      ← por qué el contenido es así; lo lee quien revisa el PR
```

- **El paquete es la fuente de verdad** de la misión. "Misiones del MVP.md" solo enlaza al paquete; las Misiones 2 a 5 siguen ahí como borradores de diseño hasta tener el suyo.
- **`formato`** es un entero. Sube solo cuando un motor que ya existe no podría reproducir el archivo nuevo. El motor rechaza los formatos que no conoce. *Actualización: el formato 2 suma el tipo `busqueda`. Las misiones del formato 1 siguen siendo válidas.*
- **`id`** es un slug ASCII en minúscula, igual al nombre de la carpeta, que no cambia nunca después de publicado. No lleva el número ni el orden de la misión: el orden, cuando haga falta, va en un índice del repo, fuera del paquete.
- **`estado`** es `borrador` o `publicada`. Un paquete `publicada` no puede tener hechos pendientes.
- **`tipo`** es una lista cerrada (`foto`, `entrega`, `rescate`, `reparacion` y, desde el formato 2, `busqueda`). Lo que es igual en todas las misiones (pictograma del tipo, plataforma de la ruta, nave genérica, botones) lo pone el motor. Lo que cuenta esta misión (vistas, foto del encargo, figurita) lo pone el paquete. *Actualización: el paquete también puede traer `nave_imagen`, el dibujo de su nave real, en proporción 1:7. Si no está, el motor usa la nave genérica. Cada opción puede traer `imagen`: en un paso, la tienen todas las opciones o ninguna. `llegada.foto_nave` es una foto real de la nave, para cuando se cuenta por qué se eligió.*
- **Rutas de assets**: siempre relativas a la carpeta del paquete, sin `..`, sin rutas absolutas ni URL. Solo `svg`, `png`, `jpg`, `webp`, `mp3` y `ogg`; nunca código.
- **`audios`** (actualización, opcional): lista de `{personaje, texto, archivo}` con el audio de cada frase. El motor lo busca por personaje y texto exacto, y si falta usa la voz del dispositivo. Por eso no sube `formato`: un motor anterior ignora el campo y la misión se juega igual.
- **Hechos**: cada hecho es `pendiente` o `verificado`. Un hecho `verificado` apunta al id de una fila del catálogo de hechos, que suma esa columna. Ningún agente marca un hecho como verificado: el divulgador reporta y Facundo edita en un PR.

## El validador

Sale de `evals/` (no es un eval: no tiene red ni consume cuota) y pasa a ser un módulo propio, `validador/`, en el repo de Misiones: `guion.py` (lo que hoy es `validar_guion`) y `paquete.py` (que reutiliza las reglas de paso). Lo usan `main.py`, los evals, los tests y el CI (`python -m validador misiones/<id>`).

El motor no reimplementa el validador: solo chequea `formato` y los campos que va a leer, y si algo falla muestra un mensaje calmo para el adulto. Dos validadores completos en dos lenguajes se desincronizarían.

## Consideradas y descartadas

- **Tres repos** (motor, paquetes, pipeline): el CI de Misiones dependería de otro repo y cada cambio de formato pediría dos PR.
- **Pipeline en el repo del motor**: el catálogo y los agentes son editoriales, no del juego.
- **Hechos dentro de `mision.json`** (como pedía el #3): el motor nunca los lee, y verificar un hecho tocaría el archivo que se juega.
- **Solo paquetes verificados en `main`**: el prototipo tendría que leer la Misión 1 desde una rama sin mergear mientras el dato de los SAOCOM sigue pendiente.
- **Submodule o copia del paquete dentro del motor**: suman un paso de sincronización. El parámetro `?paquete=<url>` es la misma puerta que van a usar las descargas.

## Consecuencias

- En el prototipo se clonan los dos repos lado a lado, se sirve la carpeta que los contiene y el motor recibe `?paquete=../pistas-espaciales/misiones/<id>/`. El motor reproduce también borradores, y lo avisa solo en la pantalla del adulto.
- La cuenta de GitHub es Free y el repo es privado, así que la rama principal **no se puede proteger** hoy. El CI corre igual en cada PR y la regla de no mergear en rojo ni pushear a `main` queda escrita en CLAUDE.md. **Antes de aceptar misiones de otras personas hay que activar la protección real** (repo público o GitHub Pro).
- Agregar un tipo de misión cambia el motor y sube la versión de formato.
- Las issues de los dos repos siguen en el tracker de `pistas-espaciales` durante el MVP.
