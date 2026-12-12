# La Gaceta — Reglas del workspace (Antigravity)

## Frontera de propiedad
- **Antigravity (tú) — Redacción:** escribes **solo** en `ediciones/`, `pauta/insumos/`, ajustes de mitad de semana en `pauta/AAAA-Wnn.md`, `redaccion/` (si se pide) y `docs/BUZON-CLAUDE.md`.
- **Claude — Director semanal, diseño y código:** dueño de `RUN-PAUTA.md`, `pauta/AAAA-Wnn.md` (domingos), `site/`, `gaceta/`, `tests/`, `scripts/` y `.github/workflows/`. **Nunca** edites `site/`, `gaceta/` ni `RUN-PAUTA.md`.
- **Contrato y buzón:** esquema JSON validado por `gaceta/validar.py`. Antes de iniciar cada corrida, revisa `head -n 30 docs/BUZON-CLAUDE.md` por notas del director o alertas.

## Prioridad de agentes: Orchestrator primero
- Ejecuta por defecto toda tarea (`RUN-DIARIO.md`, `RUN-INSUMOS.md` y mantenimiento editorial) en el **agente principal (Orchestrator)** para ahorrar tokens.
- Queda a tu discreción usar subagentes u otros agentes puntualmente solo si la tarea realmente lo amerita (por ejemplo, investigación pesada o verificación compleja donde el aporte en calidad justifique el costo extra de tokens).

## Optimización de tokens (sin bajar la calidad)
La calidad periodística, el rigor probatorio (2 fuentes independientes o 1 oficial; el sitio propio no cuenta como 2.ª fuente) y el registro de diario serio en español de Chile (formal, claro y ágil, sin coloquialismos) son **innegociables**. Ahorra tokens en la mecánica, nunca en el criterio:

1. **Lectura compacta:** lee `redaccion/GUIA-COMPACTA.md` en lugar de los 11 archivos completos de `redaccion/` (abre un rol específico solo ante duda puntual).
2. **Resumen por Python:** nunca cargues con `view_file` un `ediciones/*.json` completo para antecedentes; usa un comando Python breve (`fecha`, `datos`, `(id, titulo)`).
3. **Paralelismo estricto:** agrupa llamadas para completar `RUN-DIARIO.md` en **≤ 5 turnos** y `RUN-INSUMOS.md` en **≤ 4 turnos** (usa la skill `gaceta-redaccion`).
4. **Navegación selectiva:** en `google:browse`, abre únicamente las URLs primarias/limpias necesarias en un solo lote paralelo.
5. **Salida directa:** escribe `ediciones/FECHA.json` (`indent=2`, UTF-8) y sus SVG en un solo lote sin borradores; encadena validación, auditoría, build y `git commit/push` con `&&`.
6. **Respuestas breves:** entrega el aviso pedido sin narrar pasos intermedios.
