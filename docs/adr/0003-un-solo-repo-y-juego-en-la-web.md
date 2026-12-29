# Un solo repo, y el juego publicado en la web

El ADR 0002 separaba las misiones y el motor en dos repos. Decidimos que todo viva en un solo repo, `pistas-espaciales`, dividido por carpetas. El repo del motor nunca se llegó a crear, así que no hay nada que migrar. También decidimos que el juego se pueda jugar desde internet con un enlace, y no solo con un servidor local.

Este ADR reemplaza la separación en dos repos del ADR 0002. El resto del ADR 0002 sigue vigente: el paquete de misión, el validador, los estados y las reglas de los hechos.

## Las carpetas

```
juego/        ← el motor (HTML, CSS y JS estáticos)
misiones/     ← un paquete por misión
agents/, validador/, evals/, Doc/   ← pipeline editorial
```

- **`juego/` no contiene misiones** ni usa código del pipeline editorial. Lo único que comparten es el formato del paquete.
- **El motor sigue recibiendo el paquete por URL.** En desarrollo se sirve el repo y se abre `juego/?paquete=../misiones/<id>/`.

## Por qué

- El motor y el formato del paquete van a cambiar juntos durante el MVP. Con dos repos, muchos de esos cambios pedirían dos PR coordinados.
- Hoy trabaja una sola persona, así que no hacen falta permisos distintos para cada parte.
- El juego y las misiones se publican juntos, desde el mismo merge.

## La publicación en la web

- Se publica solo `juego/` y, de cada paquete `publicada`, `mision.json` y `assets/`. Los borradores, los hechos, las notas y el pipeline editorial no salen del repo.
- Los borradores se pueden probar en una versión aparte, con acceso restringido.
- El merge que pasa un paquete a `publicada` sigue siendo la publicación, y ahora también lo lleva al sitio.
- Se publica en Cloudflare Pages (#11), que admite un repo privado: [pistas-espaciales.pages.dev/juego/](https://pistas-espaciales.pages.dev/juego/). GitHub Pages pide un repo público en la cuenta Free.

## Consecuencias

- El CI de este repo cubre las dos partes.
- Servir la raíz del repo expone todos sus archivos, incluido `.env`. En desarrollo, el servidor tiene que ser accesible solo desde la propia computadora (`python3 -m http.server --bind 127.0.0.1`). Para probar en una tablet se usa la versión de prueba.
- Conviene volver a separar los repos si otras personas escriben misiones con permisos distintos, o si el motor se usa en otro proyecto. La división por carpetas deja esa puerta abierta.
