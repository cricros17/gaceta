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
| `redaccion/` | **Antigravity** (bajo pedido de Cris) | Lectura | Línea editorial, manual de estilo, fuentes y roles |
| `site/` | **Claude** | Lectura (`ESTILO-VISUAL.md`, plantilla SVG) | Plantillas Jinja2, `gaceta.css`, fuentes, guía visual |
| `gaceta/` | **Claude** | Ejecución (`validar`, `graficos`, `construir`) | Validador, generador de sitio y gráficos |
| `tests/`, `scripts/` | **Claude** | Ejecución (`pytest`) | Pruebas automatizadas y capturas |
| `.github/workflows/` | **Claude** | Solo lectura | Validación y publicación automática |
| `RUN-DIARIO.md`, `RUN-INSUMOS.md` | Compartido | Actualizar si cambia el esquema o el flujo | Manual operativo de Antigravity |
| `RUN-PAUTA.md` | **Claude** | Lectura | Manual del director (domingo) |
| `CLAUDE.md`, `docs/WORKFLOW.md` | Compartido | Mantener sincronizado | Contexto y reglas de convivencia |

---

## 2. El contrato entre Redacción y Diseño

La interfaz única entre ambos agentes es el esquema JSON de `ediciones/AAAA-MM-DD.json`, definido y verificado por `gaceta/validar.py`:

1. **Antigravity** genera `ediciones/AAAA-MM-DD.json` y sus SVG en `ediciones/img/AAAA-MM-DD/`, ejecuta `python -m gaceta.validar ediciones/AAAA-MM-DD.json`, y solo hace commit y push si el validador devuelve `OK`.
2. **Claude** diseña las plantillas (`site/plantillas/`) y estilos (`site/estatico/gaceta.css`) consumiendo exactamente ese contrato. Antes de hacer push, corre `pytest` y `python -m gaceta.construir` contra las ediciones existentes.
3. **Si Claude cambia el esquema JSON** (por ejemplo, agrega un campo nuevo o una sección):
   - Actualiza `gaceta/validar.py`, `gaceta/construir.py`, `tests/` y la sección 6 de `RUN-DIARIO.md` en el mismo commit/PR.
   - Si el campo es obligatorio, migra las ediciones existentes o lo hace opcional con valor por defecto para no romper ediciones pasadas.
4. **Si Antigravity necesita algo de diseño** (por ejemplo, un nuevo tipo de bloque, un ajuste de tipografía o un nuevo gráfico):
   - No edita `site/` ni `gaceta/`.
   - Lo deja anotado en un Issue de GitHub con etiqueta `diseño` (o en un pedido directo para que Cris se lo pase a Claude).

---

## 3. Flujo operativo paso a paso

### Flujo de Redacción (Antigravity)
- **Domingos (~14:00 Chile):** sigue `RUN-INSUMOS.md` → genera `pauta/insumos/AAAA-Wnn.md` → commit `insumos: AAAA-Wnn` → `git pull --rebase` → push a `main`.
- **Diario (~06:30 Chile):** sigue `RUN-DIARIO.md` → genera `ediciones/AAAA-MM-DD.json` + `ediciones/img/AAAA-MM-DD/` → valida con `python -m gaceta.validar` → commit `edición AAAA-MM-DD: <titular>` → `git pull --rebase` → push a `main`.

### Flujo de Dirección (Claude, tarea programada)
- **Domingos (~17:45 Chile):** sigue `RUN-PAUTA.md` → lee los insumos y la semana publicada → escribe `pauta/AAAA-Wnn.md` y la nota del director en `docs/BUZON-CLAUDE.md` → commit `pauta: AAAA-Wnn` → push a `main`.

### Flujo de Diseño (Claude, bajo pedido de Cris)
- Abre el repo, lee `CLAUDE.md` y revisa la última edición en `ediciones/` para diseñar con contenido real.
- Edita `site/` y/o `gaceta/`, verifica con `pytest`, `python -m gaceta.construir` y (si aplica) `python scripts/captura.py`.
- Commit con prefijo claro (`diseño: ...`, `feat: ...`, `fix: ...`) → `git pull --rebase` → push a `main` (o PR si es un rediseño grande).

---

## 4. Reglas de sincronización en Git

- **Rama principal:** ambos trabajan sobre `main` (con `git pull --rebase` antes de cada `git push`). Como escriben en carpetas disjuntas, los cambios no generan conflictos entre sí.
- **Publicación automática:** cada push a `main` dispara `.github/workflows/publicar.yml`, que corre `pytest`, valida la última edición, construye `public/` y publica la web.
- **Aislamiento de fallos:** si una edición nueva no valida, el generador salta la edición inválida y la web mantiene publicada la última edición válida mientras CI avisa en rojo.

---

## 5. Tareas programadas en Antigravity

Para que Antigravity ejecute la redacción de forma automática, crea dos tareas programadas en Antigravity (usando `/schedule` o el panel de automatizaciones sobre este proyecto con el repo `cricros17/gaceta` conectado):

### Tarea 1 — Insumos de la semana (domingos, 14:00 hora de Chile)

> Abre el repositorio `cricros17/gaceta` (rama `main`), ejecuta `git pull --rebase`, lee `RUN-INSUMOS.md` y síguelo al pie de la letra de principio a fin. Escribe solo en `pauta/insumos/`. La pauta la arma Claude a las 17:45 con tus insumos. No toques `site/` ni `gaceta/`. Si algo falla, no dejes nada a medias y avísame exactamente qué falló.

### Tarea 2 — Edición diaria (todos los días, 06:30 hora de Chile)

> Abre el repositorio `cricros17/gaceta` (rama `main`), ejecuta `git pull --rebase`, lee `RUN-DIARIO.md` y síguelo al pie de la letra de principio a fin. Escribe solo en `ediciones/` y `pauta/` (nunca toques `site/` ni `gaceta/`, que son de Claude). Valida con `python3 -m gaceta.validar ediciones/FECHA.json` antes de hacer commit y push. Al terminar, respóndeme con el titular, los minutos de lectura y el link de la edición. Si después de 2 intentos no pasa el validador o falla el push, no publiques nada y avísame exactamente qué falló.
