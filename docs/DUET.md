# Conectar Duet a La Gaceta

Duet escribe la gaceta con dos encargos que se repiten. Este documento trae **los textos exactos para pegar en Duet**, la prueba que hay que hacer antes y qué hacer si algo falla.

- Repositorio: `cricros17/gaceta`, rama `main`
- Web: https://cricros17.github.io/gaceta/

---

## 1. Antes de todo: prueba de escritura

Duet necesita poder hacer commit en el repositorio, por ejemplo con el conector de GitHub de tu cuenta de Claude con permiso sobre `cricros17/gaceta`. Pídele a Duet esto, tal cual:

> En el repositorio de GitHub `cricros17/gaceta`, rama `main`, crea el archivo `pauta/PRUEBA.md` (o agrégale una línea si ya existe) con la fecha y hora de hoy y el texto "Duet puede escribir en La Gaceta". Haz commit con el mensaje `prueba: Duet puede escribir` y push. Después mándame el link del commit.

- **Si te manda el link del commit:** funciona. Sigue con el punto 2.
- **Si no puede:** revisa el punto 4 (plan B).

## 2. Los dos encargos recurrentes

### Encargo 1: la pauta, todos los domingos a las 18:00 (hora de Chile)

> Todos los domingos a las 18:00, hora de Chile: abre el repositorio de GitHub `cricros17/gaceta` (rama `main`), lee el archivo `RUN-PAUTA.md` y síguelo al pie de la letra, de principio a fin. Escribe solo en la carpeta `pauta/`. Si algo falla, no dejes nada a medias y avísame qué falló.

### Encargo 2: la edición, todos los días a las 06:30 (hora de Chile)

> Todos los días a las 06:30, hora de Chile: abre el repositorio de GitHub `cricros17/gaceta` (rama `main`), lee el archivo `RUN-DIARIO.md` y síguelo al pie de la letra, de principio a fin. Escribe solo en las carpetas `ediciones/` y `pauta/`. Cuando termines, mándame el titular y el link https://cricros17.github.io/gaceta/. Si después de 2 intentos la edición no pasa el validador o no puedes publicar, no publiques nada y avísame exactamente qué falló.

## 3. Cómo verificar que funcionó (primera edición de Duet)

1. Te llega el mensaje de Duet con el titular y el link.
2. En GitHub, en la pestaña **Actions** del repositorio, el último "Publicar La Gaceta" está en verde.
3. La web muestra la fecha de hoy arriba de "La Gaceta".

Si la Action queda en **rojo** con el aviso "La edición más reciente no pasó el validador", la web sigue mostrando la edición anterior. Revisa el mensaje del paso "Validar la edición más reciente" para ver qué falló, o pídele a Claude Code que lo revise.

## 4. Plan B, si Duet no puede hacer commit

En orden de preferencia:

1. **Dar acceso al conector.** Revisa en la configuración de conectores de Claude que GitHub esté conectado y que tenga acceso a `cricros17/gaceta`. Si el repositorio es privado, el acceso tiene que incluirlo explícitamente.
2. **Entregar el JSON por otra vía.** Duet deja `AAAA-MM-DD.json` en una carpeta de Google Drive o como issue en el repositorio, y una GitHub Action lo copia a `ediciones/`. Esto requiere un workflow adicional que se arma en Claude Code en unos minutos, una vez elegida la vía.
3. **Último recurso: Notion.** Duet publica la edición como página de Notion. Se pierde el diseño propio de la web, pero la gaceta sigue llegando.

## 5. Para cambiar la gaceta

- **El contenido** (tono, secciones, reglas): edita los archivos de `redaccion/` en Claude Code. Duet los lee cada mañana, así que el cambio corre desde la edición siguiente.
- **El diseño:** edita `site/` en Claude Code. Duet nunca lo toca.
- **Los horarios:** edítalos en los encargos de Duet.
