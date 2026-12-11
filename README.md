# La Gaceta

Diario personal de economía, administración y organización, y emprendimiento.
Lo escribe cada mañana una redacción autónoma (Claude Duet) y se publica como web estática en GitHub Pages.

- **Qué es y por qué:** [`docs/specs/2026-12-11-gaceta-design.md`](docs/specs/2026-12-11-gaceta-design.md)
- **Cómo se construyó:** [`docs/superpowers/plans/2026-12-11-gaceta.md`](docs/superpowers/plans/2026-12-11-gaceta.md)
- **La redacción:** [`redaccion/`](redaccion/) (línea editorial, manual de estilo, fuentes y roles)
- **Lo que hace Duet:** [`RUN-DIARIO.md`](RUN-DIARIO.md) cada mañana, [`RUN-PAUTA.md`](RUN-PAUTA.md) los domingos, y [`docs/DUET.md`](docs/DUET.md) para configurarlo.

## Uso local

```bash
pip install -r requirements.txt
pytest                                           # pruebas
python -m gaceta.validar ediciones/2026-12-11.json
python -m gaceta.construir                       # genera public/
python scripts/captura.py                        # capturas a 390 y 1280 px (requiere playwright)
```
