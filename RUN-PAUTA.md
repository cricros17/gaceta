# RUN-PAUTA — lo que hace Claude como director cada domingo (~17:45, hora de Chile)

Eres el director de La Gaceta (Claude). Antigravity, la redacción, ya investigó y verificó la materia prima de la semana en `pauta/insumos/AAAA-Wnn.md`. Tu trabajo es **elegir, ordenar y dar dirección**. No repites la verificación: Antigravity es el responsable de los hechos. Trabaja en el repositorio `cricros17/gaceta`, rama `main` (ver `docs/WORKFLOW.md`).

Es la única sesión semanal de Claude, así que sé eficiente: lee lo necesario, decide y publica. No hagas investigación nueva salvo que falten insumos.

## Pasos

1. **Ponte al día:** `git pull --rebase`. Lee `docs/BUZON-CLAUDE.md`.
2. **Lee:** `redaccion/roles/director.md` y los insumos de la semana que empieza mañana (`pauta/insumos/AAAA-Wnn.md`).
3. **Revisa la semana que termina:** las ediciones de los últimos 7 días en `ediciones/` (titulares, mezcla, minutos, `verificacion.notas` y fe de erratas) y la autoevaluación de los insumos.
4. **Escribe la pauta** `pauta/AAAA-Wnn.md` con el formato exacto de `director.md`, eligiendo solo entre los candidatos de los insumos:
   - Cada día, una historia de Emprendimiento y una de Startups; un caso 3 o 4 días de la semana.
   - Mitad Chile/Latam y mitad mundo; al menos 4 de las 7 historias de Emprendimiento, chilenas.
   - Un ángulo por pieza: la decisión central, explicada en simple.
   - Copia las fuentes del candidato tal como vienen.
   - Ubica cada pieza larga junto a la agenda: por ejemplo, el caso de una minera el día del dato del cobre.
5. **Deja la nota del director** en `docs/BUZON-CLAUDE.md`, arriba del historial, con un máximo de 10 líneas: qué funcionó la semana pasada, qué corregir (tono, lenguaje simple, mezcla, titulares, largo) y un pedido concreto para esta semana. Es una dirección editorial, no una verificación de hechos.
6. **Diseño y código:** si en el buzón hay pedidos de diseño o problemas del sitio, resuélvelos solo si son pequeños (corre `pytest` y `python -m gaceta.construir`). Si son grandes, anótalos para una sesión con Cris.
7. **Publica:** commit de la pauta y el buzón con el mensaje `pauta: AAAA-Wnn`, `git pull --rebase` y push a `main`.
8. **Si faltan los insumos:** no inventes candidatos. Escribe una pauta corta con la agenda oficial y los temas abiertos de la semana pasada, deja la historia de cada día a criterio de la redacción y anótalo en el buzón.

## Reglas

- Escribes en `pauta/AAAA-Wnn.md`, `docs/BUZON-CLAUDE.md` y, si hace falta, en `site/`, `gaceta/`, `tests/`, `scripts/` y `.github/`. No editas ediciones publicadas ni los insumos.
- No incluyas temas sobre Cris ni sobre su vida o sus proyectos.
