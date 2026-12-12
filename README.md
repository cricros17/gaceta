# La Gaceta

Diario personal de economía, administración y organización, emprendimiento (pymes) y startups.
Funciona en colaboración entre **Antigravity** (redacción: investiga, verifica y publica) y **Claude** (director semanal, diseño y código), y se publica como web estática.

- **Workflow Antigravity ↔ Claude:** [`docs/WORKFLOW.md`](docs/WORKFLOW.md)
- **Qué es y por qué:** [`docs/specs/2026-12-11-gaceta-design.md`](docs/specs/2026-12-11-gaceta-design.md)
- **Cómo se construyó:** [`docs/superpowers/plans/2026-12-11-gaceta.md`](docs/superpowers/plans/2026-12-11-gaceta.md)
- **La redacción:** [`redaccion/`](redaccion/) (línea editorial, manual de estilo, fuentes y roles)
- **Operación:** Antigravity sigue [`RUN-DIARIO.md`](RUN-DIARIO.md) cada mañana y [`RUN-INSUMOS.md`](RUN-INSUMOS.md) los domingos; Claude, como director, sigue [`RUN-PAUTA.md`](RUN-PAUTA.md) los domingos.
- **Contexto de Claude (diseño y código):** [`CLAUDE.md`](CLAUDE.md)

## Uso local

```bash
pip install -r requirements.txt
pytest                                           # pruebas
python -m gaceta.validar ediciones/2026-12-11.json
python -m gaceta.construir                       # genera public/
python scripts/captura.py                        # capturas a 390 y 1280 px (requiere playwright)
```
