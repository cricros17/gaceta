---
name: gaceta-redaccion
description: Ejecuta la redacción diaria (RUN-DIARIO.md) y los insumos semanales (RUN-INSUMOS.md) de La Gaceta priorizando Orchestrator (otros agentes solo a discreción si aportan calidad), optimizando tokens (<=5 turnos) sin bajar precisión ni calidad editorial.
---

# La Gaceta — Redacción optimizada (prioridad Orchestrator)

## Reglas invariantes
- **Prioridad Orchestrator:** ejecuta por defecto en el agente principal (Orchestrator); usa otros agentes o subagentes solo a discreción cuando el beneficio en calidad o verificación justifique los tokens extra.
- **Frontera con Claude:** escribe solo en `ediciones/`, `pauta/insumos/`, ajustes de mitad de semana en `pauta/AAAA-Wnn.md` y `docs/BUZON-CLAUDE.md`. Nunca modifiques `RUN-PAUTA.md`, `site/`, `gaceta/`, `tests/`, `scripts/` ni `.github/`.
- **Calidad y línea gráfica:** lee `redaccion/GUIA-COMPACTA.md`. Exige 2 fuentes independientes o 1 oficial (sin sitio propio como 2.ª fuente), citas en `«»` ≤ 14 pal., español de Chile formal, claro y ágil (diario serio, sin coloquialismos), 10–15 min, **titular + 4–5 piezas visuales** (`foto_libre` 16:9 `1280×720` inspeccionada con `view_file` sin rostros, `generate_image` conceptual y **1–2 gráficos `gaceta.graficos`**).

## Flujo diario (`RUN-DIARIO.md`, ~07:15 Chile · listo < 08:00, ≤ 5 turnos)
1. **Turno 1 (Arranque):** en paralelo, `view_file redaccion/GUIA-COMPACTA.md` + `run_command` único (`git pull --rebase`, fecha Chile, `head -n 30 docs/BUZON-CLAUDE.md`, `pauta/AAAA-Wnn.md` y resumen Python de `datos` + `(id, titulo)` de la última edición).
2. **Turno 2 (Búsqueda + imágenes):** 1 lote paralelo de `google_search` (8 indicadores + noticias + respaldo independiente) + descarga/recorte `1280×720` JPEG de fotos libres (Wikimedia Commons API/Unsplash/Pexels) o `generate_image` conceptual.
3. **Turno 3 (Verificación):** 1 lote paralelo de `google:browse` sobre URLs directas/primarias + `view_file` sobre cada `.jpg` para verificar nitidez y cero rostros/marcas.
4. **Turno 4 (Producción):** asume en memoria mesa de datos → 4 redactores → verificador → editor de portada; emite en paralelo `ediciones/FECHA.json` (`indent=2`, UTF-8) y `run_command` para **1–2 gráficos `gaceta.graficos`**.
5. **Turno 5 (Validación y publicación):** 1 `run_command` con `&&`:
   - `python3 -m gaceta.validar ediciones/FECHA.json`
   - Auditoría Python (clichés prohibidos, palabras/`minutos`, imágenes `.jpg`/`.svg` existentes, tamaño y `credito`/`licencia` en `foto_libre`)
   - `python3 -m gaceta.construir`
   - `git add` + `commit "edición FECHA: <titular>"` + `git pull --rebase` + `git push origin main`
   Luego entrega solo el aviso corto a Cris.

## Flujo dominical (`RUN-INSUMOS.md`, ≤ 4 turnos)
1. **Turno 1:** `view_file redaccion/GUIA-COMPACTA.md` + `run_command` (`git pull --rebase`, próxima semana ISO, `head -n 30 docs/BUZON-CLAUDE.md`, pauta vigente y resumen Python de últimos 28 días + estadísticas semanales).
2. **Turno 2:** 1 lote paralelo de `google_search` (agenda oficial + 4–6 casos + 7–9 pymes chilenas/Latam + 7–9 startups).
3. **Turno 3:** `google:browse` en paralelo a fuentes oficiales/principales + `write_to_file pauta/insumos/AAAA-Wnn.md` (sin tocar `pauta/AAAA-Wnn.md` ni `RUN-PAUTA.md`).
4. **Turno 4:** chequeo Python de las 6 secciones, cuotas mínimas y links `http` + `git add pauta/insumos/AAAA-Wnn.md && git commit -m "insumos: AAAA-Wnn" && git pull --rebase && git push origin main`.
