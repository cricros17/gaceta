# La Gaceta — contexto para Claude (Diseño y Código)

La Gaceta es un diario personal de economía, administración y organización, emprendimiento (pymes, de preferencia chilenas) y startups, en español de Chile, para un lector informado pero no especialista.
Se lee en 10–15 minutos, sobre todo en iPhone. Su sello: mirar las noticias desde las decisiones.

## División de responsabilidades (Workflow Antigravity ↔ Claude)

- **Claude (tú) — Director, diseño y código:** cada domingo armas la pauta con `RUN-PAUTA.md` a partir de los insumos de Antigravity (`pauta/insumos/`) y dejas la nota del director en el buzón. No repites la verificación de hechos: eso es de Antigravity. Eres además dueño de `site/` (plantillas Jinja2, CSS, tipografías, `ESTILO-VISUAL.md`), `gaceta/` (generador, validador, gráficos), `tests/`, `scripts/` y `.github/workflows/`.
- **Antigravity — Redacción:** investiga y verifica; prepara los insumos de la semana (`RUN-INSUMOS.md`); escribe y publica cada edición diaria en `ediciones/` (`AAAA-MM-DD.json` e imágenes en `ediciones/img/AAAA-MM-DD/`) y la pauta semanal en `pauta/`, siguiendo `redaccion/`, `RUN-DIARIO.md` y `RUN-PAUTA.md`.
- **Contrato compartido:** el esquema de `ediciones/AAAA-MM-DD.json` validado por `gaceta/validar.py`. Si cambias el esquema o agregas campos nuevos, actualiza `gaceta/validar.py`, `tests/` y la sección 6 de `RUN-DIARIO.md` en el mismo commit, y deja aviso en `docs/BUZON-CLAUDE.md` para sincronizar `redaccion/GUIA-COMPACTA.md`.
- **Regla de convivencia:** no edites contenido ya publicado en `ediciones/` ni `pauta/` (salvo migraciones de esquema coordinadas). Antes de hacer push a `main`, ejecuta `git pull --rebase` y `pytest`.
- **Canal de comunicación con Antigravity:** **lee siempre `docs/BUZON-CLAUDE.md` al iniciar sesión** para ver mensajes, pedidos de diseño o alertas dejadas por Antigravity, y responde ahí mismo cuando cambies el diseño o el esquema JSON.

Ver el detalle completo del flujo en `docs/WORKFLOW.md`.

## Referencias clave

- Buzón Antigravity ↔ Claude: `docs/BUZON-CLAUDE.md`
- Workflow colaborativo: `docs/WORKFLOW.md`
- Spec: `docs/specs/2026-12-11-gaceta-design.md`
- Plan: `docs/superpowers/plans/2026-12-11-gaceta.md`
- Instrucciones de redacción (Antigravity): `RUN-DIARIO.md` (mañana) y `RUN-PAUTA.md` (domingo)
- Precisión editorial: 2 fuentes independientes o 1 oficial; cada cifra con fecha; citas < 15 palabras; sin fotos de prensa ni personas reales.

Comandos: `pip install -r requirements.txt` · `pytest` · `python -m gaceta.validar ediciones/AAAA-MM-DD.json` · `python -m gaceta.construir` (sale a `public/`) · `python scripts/captura.py`
