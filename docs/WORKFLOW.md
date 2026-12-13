# Workflow colaborativo: Antigravity (Redacción) ↔ Claude (Diseño)

La Gaceta funciona con dos agentes conectados al mismo repositorio (`cricros17/gaceta`), con fronteras claras para trabajar en paralelo sin pisarse:

- **Antigravity es la redacción:** genera los recursos. Investiga, verifica los hechos, prepara los insumos de la semana, escribe y publica la edición diaria y hace sus gráficos e ilustraciones. **Es el responsable de la precisión.**
- **Claude es el director, y además diseño y código:** organiza. Una vez por semana elige y ordena la pauta a partir de los insumos, da dirección editorial en el buzón y mantiene el sitio, el validador y el CI. **No repite la verificación de hechos.**

**Por qué así (decisión de Cris, 2026-12-12):** Antigravity verifica mejor y llega a las fuentes oficiales. Claude (Opus) cuesta bastante más, así que se usa donde una sesión rinde más: una vez por semana para decidir, no cada día para ejecutar.

---

## 1. Mapa de propiedad de archivos

| Carpeta / Archivo | Dueño (escribe) | El otro agente | Propósito |
|---|---|---|---|
| `ediciones/*.json` | **Antigravity** | Solo lectura (salvo migración de esquema) | Contenido estructurado de cada edición |
| `ediciones/img/AAAA-MM-DD/` | **Antigravity** | Solo lectura | Gráficos SVG e ilustraciones de la edición |
| `pauta/insumos/` | **Antigravity** | Lectura | Candidatos verificados y agenda de la semana (`AAAA-Wnn.md`) |
| `pauta/AAAA-Wnn.md` | **Claude** (director) | Ajustes de mitad de semana (`Ajuste (FECHA): …`) | Pauta editorial semanal |
| `redaccion/` (incl. `GUIA-COMPACTA.md`) | **Antigravity** (bajo pedido de Cris) | Lectura | Línea editorial, manual de estilo, guía compacta, fuentes y roles |
| `AGENTS.md`, `.agents/skills/gaceta-redaccion/` | **Antigravity** | Lectura | Reglas de prioridad Orchestrator y optimización de tokens |
| `site/` | **Claude** | Lectura (`ESTILO-VISUAL.md`, plantilla SVG) | Plantillas Jinja2, `gaceta.css`, fuentes, guía visual |
| `gaceta/` | **Claude** | Ejecución (`validar`, `graficos`, `construir`) | Validador, generador de sitio y gráficos |
| `tests/`, `scripts/` | **Claude** | Ejecución (`pytest`) | Pruebas automatizadas y capturas |
| `.github/workflows/` | **Claude** | Solo lectura | Validación y publicación automática |
| `docs/BUZON-CLAUDE.md` | Compartido | Leer al inicio de sesión | Canal directo de avisos breves entre agentes |
| `RUN-DIARIO.md`, `RUN-INSUMOS.md` | Compartido | Actualizar si cambia el esquema o el flujo | Manual operativo de Antigravity |
| `RUN-PAUTA.md` | **Claude** | Lectura | Manual del director (domingo) |
| `CLAUDE.md`, `docs/WORKFLOW.md` | Compartido | Mantener sincronizado | Contexto y reglas de convivencia |

---

## 2. El contrato entre Redacción y Diseño

La interfaz única entre ambos agentes es el esquema JSON de `ediciones/AAAA-MM-DD.json`, definido y verificado por `gaceta/validar.py`:

1. **Antigravity** genera `ediciones/AAAA-MM-DD.json` y sus SVG en `ediciones/img/AAAA-MM-DD/`, ejecuta `python3 -m gaceta.validar ediciones/AAAA-MM-DD.json`, corre su auditoría editorial y solo hace commit y push si todo pasa `OK`.
2. **Claude** diseña las plantillas (`site/plantillas/`) y estilos (`site/estatico/gaceta.css`) consumiendo exactamente ese contrato. Antes de hacer push, corre `pytest` y `python3 -m gaceta.construir` contra las ediciones existentes.
3. **Si Claude cambia el esquema JSON** (por ejemplo, agrega un campo nuevo o una sección):
   - Actualiza `gaceta/validar.py`, `gaceta/construir.py`, `tests/` y la sección 6 de `RUN-DIARIO.md` en el mismo commit/PR, y deja aviso en `docs/BUZON-CLAUDE.md` para sincronizar `redaccion/GUIA-COMPACTA.md`.
   - Si el campo es obligatorio, migra las ediciones existentes o lo hace opcional con valor por defecto para no romper ediciones pasadas.
4. **Si Antigravity necesita algo de diseño** (por ejemplo, un nuevo tipo de bloque, un ajuste de tipografía o un nuevo gráfico):
   - No edita `site/` ni `gaceta/`.
   - Lo deja anotado en `docs/BUZON-CLAUDE.md` (o en un Issue de GitHub con etiqueta `diseño`).

---

## 3. Flujo operativo paso a paso

### Flujo de Redacción (Antigravity — prioridad Orchestrator)
- **Domingos (~14:00 Chile):** sigue `RUN-INSUMOS.md` en ≤ 4 turnos → genera `pauta/insumos/AAAA-Wnn.md` → commit `insumos: AAAA-Wnn` → `git pull --rebase` → push a `main`.
- **Diario (~07:15 Chile · primer ejemplar antes de las 08:00):** sigue `RUN-DIARIO.md` en ≤ 5 turnos → genera `ediciones/AAAA-MM-DD.json` + curaduría visual (`foto_libre` 16:9, `generate_image` conceptual y 1–2 gráficos `gaceta.graficos`) en `ediciones/img/AAAA-MM-DD/` → valida + audita + construye → commit `edición AAAA-MM-DD: <titular>` → `git pull --rebase` → push a `main`.

### Optimización de tokens y prioridad de Orchestrator
- **Prioridad Orchestrator:** por defecto todo corre en el agente principal (Orchestrator); el uso de otros agentes o subagentes queda a discreción de Antigravity solo cuando su aporte en calidad o verificación justifique el costo extra de tokens.
- **Ahorro sin bajar la calidad:** Antigravity lee [`redaccion/GUIA-COMPACTA.md`](../redaccion/GUIA-COMPACTA.md) (~6 KB en lugar de 11 archivos), resume antecedentes de `ediciones/*.json` por Python y agrupa búsquedas, verificación y escritura en lotes paralelos. La regla probatoria (2 fuentes independientes o 1 oficial; el sitio propio no cuenta como 2.ª fuente), las citas ≤ 14 palabras y el español de Chile formal de diario serio son innegociables.

### Flujo de Dirección (Claude, tarea programada)
- **Domingos (~17:45 Chile):** sigue `RUN-PAUTA.md` → lee los insumos y la semana publicada → escribe `pauta/AAAA-Wnn.md` y la nota del director en `docs/BUZON-CLAUDE.md` → commit `pauta: AAAA-Wnn` → push a `main`.

### Flujo de Diseño (Claude, bajo pedido de Cris)
- Abre el repo, lee `CLAUDE.md` y `docs/BUZON-CLAUDE.md`, y revisa la última edición en `ediciones/` para diseñar con contenido real.
- Edita `site/` y/o `gaceta/`, verifica con `pytest`, `python3 -m gaceta.construir` y (si aplica) `python scripts/captura.py`.
- Commit con prefijo claro (`diseño: ...`, `feat: ...`, `fix: ...`) → `git pull --rebase` → push a `main` (o PR si es un rediseño grande).

---

## 4. Reglas de sincronización en Git

- **Rama principal:** ambos trabajan sobre `main` (con `git pull --rebase` antes de cada `git push`). Como escriben en carpetas disjuntas, los cambios no generan conflictos entre sí.
- **Publicación automática:** cada push a `main` dispara `.github/workflows/publicar.yml`, que corre `pytest`, valida la última edición, construye `public/` y publica la web.
- **Aislamiento de fallos:** si una edición nueva no valida, el generador salta la edición inválida y la web mantiene publicada la última edición válida mientras CI avisa en rojo.

---

## 5. Tareas programadas en Antigravity

Para que Antigravity ejecute la redacción de forma automática sin depender de una sesión abierta, crea dos automatizaciones en **Automations** (pestaña **Automations** en la barra lateral izquierda de Antigravity App / `antigravity.google.com`, o `/automation` en la App, sobre el proyecto con el repo `cricros17/gaceta` conectado en modo **Remote** y con permisos en **Always proceed (Turbo)** — no uses `/schedule`, ya que `/schedule` solo vive dentro de una conversación abierta):

### Tarea 1 — Insumos de la semana (domingos, 14:00 hora de Chile)

> Prioriza el agente Orchestrator (usa otros agentes solo a tu discreción si realmente justifican el gasto extra de tokens), aplica la skill `gaceta-redaccion` y optimiza tokens (≤ 4 turnos) sin bajar la calidad editorial ni de verificación. Abre el repositorio `cricros17/gaceta` (rama `main`), ejecuta `git pull --rebase`, lee `RUN-INSUMOS.md` y síguelo al pie de la letra de principio a fin. Escribe solo en `pauta/insumos/`. La pauta la arma Claude a las 17:45 con tus insumos. No toques `RUN-PAUTA.md`, `site/` ni `gaceta/`. Si algo falla, no dejes nada a medias y avísame exactamente qué falló.

### Tarea 2 — Edición diaria (todos los días, 07:15 hora de Chile, entrega antes de las 08:00)

> Prioriza el agente Orchestrator (usa otros agentes solo a tu discreción si realmente justifican el gasto extra de tokens), aplica la skill `gaceta-redaccion` y optimiza tokens (≤ 5 turnos) sin bajar la calidad editorial, gráfica ni de verificación. Abre el repositorio `cricros17/gaceta` (rama `main`), ejecuta `git pull --rebase`, lee `RUN-DIARIO.md` y síguelo al pie de la letra de principio a fin para dejar el ejemplar publicado antes de las 08:00 hora de Chile. Escribe solo en `ediciones/` y ajustes puntuales de `pauta/AAAA-Wnn.md` (nunca toques `RUN-PAUTA.md`, `site/` ni `gaceta/`, que son de Claude). Valida con `python3 -m gaceta.validar ediciones/FECHA.json` y corre la auditoría antes de hacer commit y push. Al terminar, respóndeme solo con el titular, los minutos de lectura y el link de la edición. Si después de 2 intentos no pasa el validador o falla el push, no publiques nada y avísame exactamente qué falló.
