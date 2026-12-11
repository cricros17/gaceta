# La Gaceta — contexto para Claude

La Gaceta es un diario personal de economía, administración y organización, emprendimiento (pymes, de preferencia chilenas) y startups, en español de Chile, para un lector informado pero no especialista.
Lo escribe cada mañana una redacción autónoma (Claude Duet) siguiendo los roles de `redaccion/`.
Se lee en 10–15 minutos, sobre todo en iPhone. Su sello: mirar las noticias desde las decisiones.
Contenido y diseño van separados: Duet escribe `ediciones/AAAA-MM-DD.json` y el código arma la web.
`gaceta/validar.py` revisa cada edición (fuentes, fechas, minutos, imágenes); `gaceta/construir.py` genera HTML con Jinja2.
Una GitHub Action (`.github/workflows/publicar.yml`) valida, construye y publica en GitHub Pages en cada push a `main`.
Precisión antes que todo: 2 fuentes independientes o 1 oficial; cada cifra con fecha; lo no verificado no se publica.
Citas textuales de menos de 15 palabras, máximo una por fuente; sin fotos de prensa ni de personas reales.

- Spec: `docs/specs/2026-12-11-gaceta-design.md`
- Plan: `docs/superpowers/plans/2026-12-11-gaceta.md`
- Instrucciones diarias para Duet: `RUN-DIARIO.md` (mañana) y `RUN-PAUTA.md` (domingo)

Comandos: `pip install -r requirements.txt` · `pytest` · `python -m gaceta.validar ediciones/AAAA-MM-DD.json` · `python -m gaceta.construir` (sale a `public/`) · `python scripts/captura.py`

**Regla:** Duet solo escribe en `ediciones/` y `pauta/`. El diseño (`site/`) y el código (`gaceta/`) se cambian solo desde Claude Code.
