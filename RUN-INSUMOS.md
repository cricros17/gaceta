# RUN-INSUMOS — Antigravity (Redacción) cada domingo (~14:00 Chile)

Eres la redacción de La Gaceta (`cricros17/gaceta`, rama `main`). Hoy preparas **los insumos verificados de la semana**, con los que el director (Claude) arma la pauta a las 17:45 (`RUN-PAUTA.md`). **Priorizas el agente Orchestrator por defecto** (usa otros agentes o subagentes solo a discreción si realmente aportan a la calidad o verificación sin disparar tokens) y **optimizas tokens sin bajar la calidad** (`AGENTS.md`, skill `gaceta-redaccion`). **Meta:** ≤ 4 turnos.

---

## Turno 1 — Arranque compacto (1 lote paralelo)

Ejecuta en paralelo:
1. `view_file` de `redaccion/GUIA-COMPACTA.md` (abre `redaccion/roles/director.md` o `redaccion/fuentes.md` solo ante duda puntual).
2. Un solo `run_command` que sincroniza Git, calcula la semana ISO siguiente (lunes a domingo), lee `docs/BUZON-CLAUDE.md` (pedidos del director) y extrae por Python los títulos de los últimos 28 días más las métricas semanales para la autoevaluación:

```bash
git pull --rebase && python3 -c '
import json, datetime as dt
from zoneinfo import ZoneInfo
from pathlib import Path
hoy = dt.datetime.now(ZoneInfo("America/Santiago")).date()
lunes = hoy + dt.timedelta(days=(7 - hoy.weekday()) % 7 or 7)
iso = lunes.isocalendar()
print("PROXIMA SEMANA:", f"{iso.year}-W{iso.week:02d}", "lunes", lunes, "a domingo", lunes + dt.timedelta(days=6))
print("--- BUZON (tope) ---")
print("\n".join(Path("docs/BUZON-CLAUDE.md").read_text(encoding="utf-8").splitlines()[:30]))
pautas = sorted(Path("pauta").glob("*.md"))
if pautas:
    print("--- PAUTA VIGENTE:", pautas[-1].name, "---")
    print(pautas[-1].read_text(encoding="utf-8"))
corte28, corte7 = (hoy - dt.timedelta(days=28)).isoformat(), (hoy - dt.timedelta(days=7)).isoformat()
print("--- ULTIMOS 28 DIAS (titulos) + METRICAS 7D ---")
n7 = desc7 = 0; fe7 = []
for f in sorted(Path("ediciones").glob("*.json")):
    if f.stem < corte28: continue
    d = json.loads(f.read_text(encoding="utf-8"))
    print(d["fecha"], {s: [p["titulo"] for p in ps] for s, ps in d["secciones"].items()})
    if f.stem >= corte7:
        n7 += 1; desc7 += d["verificacion"]["piezas_descartadas"]; fe7.extend(d["fe_de_erratas"])
print(f"7D: ediciones={n7}, descartes={desc7}, erratas={len(fe7)} {fe7}")
'
```

## Turno 2 — Búsqueda paralela (1 lote)

Lanza todas las `google_search` necesarias en paralelo:
- Calendario oficial de la semana que empieza mañana (BCCh, INE, Fed, BCE, BoE, BoJ, Hacienda, resultados corporativos).
- Candidatos nuevos (sin repetir empresas de últimos 28 días): **4 a 6 casos** (Adm./Org.), **7 a 9 historias de Emprendimiento** (> 50% pymes chilenas) y **7 a 9 historias de Startups**.

## Turno 3 — Verificación y escritura (`pauta/insumos/AAAA-Wnn.md`)

- Abre con `google:browse` en paralelo las fuentes oficiales/primarias para confirmar fechas exactas y respaldo de candidatos. **Solo entran candidatos verificados** (2 fuentes independientes o 1 oficial, con link y fecha; **el sitio de la propia empresa NO cuenta como fuente independiente de su propia historia**).
- Escribe `pauta/insumos/AAAA-Wnn.md` con `write_to_file` usando **este formato exacto**:

```markdown
# Insumos 2026-W52 (lunes 21 al domingo 27 de diciembre de 2026)

## Agenda confirmada
- AAAA-MM-DD HH:MM: qué se publica o decide (organismo) · link oficial

## Temas en desarrollo
- Tema: qué pasó, por qué importa · próximo hito con fecha · 2 links

## Candidatos a caso (Adm. y Org.) — entre 4 y 6
- **Empresa · decisión en una línea** · Chile | Latam | mundo · cuándo ocurrió
  - Por qué enseña algo: una línea
  - Fuentes verificadas: 2 o más links independientes (o 1 oficial), con fecha
  - Riesgos: lo que no está confirmado

## Candidatos a historia de Emprendimiento (pymes, de preferencia chilenas) — entre 7 y 9
(mismo formato)

## Candidatos a historia de Startups — entre 7 y 9
(mismo formato)

## La semana que pasó (autoevaluación)
- Ediciones publicadas a tiempo: N de 7
- Fe de erratas publicadas: N (cuáles)
- Piezas descartadas en verificación: N
- Mezcla Chile/Latam vs. mundo: N% / N%
- Lo que costó y lo que conviene cambiar: 2 o 3 líneas
```

## Turno 4 — Chequeo de cuotas y publicación (1 comando)

Verifica en Python las 6 secciones, cuotas mínimas (`>= 4` casos, `>= 7` Emprendimiento, `>= 7` Startups) y links `http`, y publica reemplazando `AAAA-Wnn`:

```bash
python3 -c '
from pathlib import Path
t = Path("pauta/insumos/AAAA-Wnn.md").read_text(encoding="utf-8")
secs = {s.splitlines()[0].split(" — ")[0].strip(): [l for l in s.splitlines() if l.startswith("- **")] for s in t.split("\n## ")[1:]}
for req in ("Agenda confirmada", "Temas en desarrollo", "Candidatos a caso (Adm. y Org.)", "Candidatos a historia de Emprendimiento (pymes, de preferencia chilenas)", "Candidatos a historia de Startups", "La semana que pasó (autoevaluación)"):
    assert req in secs, f"Falta sección: {req}"
c, e, st = len(secs["Candidatos a caso (Adm. y Org.)"]), len(secs["Candidatos a historia de Emprendimiento (pymes, de preferencia chilenas)"]), len(secs["Candidatos a historia de Startups"])
assert c >= 4 and e >= 7 and st >= 7 and "http" in t, f"Cuotas insuficientes: casos={c}, emp={e}, sta={st}"
print(f"INSUMOS OK: casos={c}, emp={e}, sta={st}")
' && git add pauta/insumos/AAAA-Wnn.md && git commit -m "insumos: AAAA-Wnn" && git pull --rebase && git push origin main
```

---

## Si algo falla

- Avísale a Cris qué falló. El director puede armar una pauta corta con lo que haya, y la edición diaria funciona sin pauta (`RUN-DIARIO.md`).

## Reglas

- Escribe solo en `pauta/insumos/`. **La pauta (`pauta/AAAA-Wnn.md`) la escribe el director (Claude)**, salvo ajustes de mitad de semana en `RUN-DIARIO.md`.
- No toques `RUN-PAUTA.md`, `site/`, `gaceta/`, `redaccion/` ni `tests/`.
- **Prioridad Orchestrator:** usa Orchestrator por defecto; otros agentes quedan a tu discreción solo si realmente aportan a la calidad o verificación sin disparar tokens.
