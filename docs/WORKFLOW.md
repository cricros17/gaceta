# Workflow colaborativo: Antigravity (Redacción) ↔ Claude (Diseño)

La Gaceta funciona con dos agentes conectados al mismo repositorio (`cricros17/gaceta`), con fronteras claras para trabajar en paralelo sin pisarse:

- **Antigravity** se encarga de **la redacción**: investigación, pauta semanal, redacción diaria, verificación, gráficos/ilustraciones de cada edición y publicación del contenido.
- **Claude** se encarga de **el diseño y el código**: arquitectura visual, CSS, plantillas HTML, generador estático, validador, pruebas y automatización CI/CD.

---

## 1. Mapa de propiedad de archivos

| Carpeta / Archivo | Dueño (escribe) | El otro agente | Propósito |
|---|---|---|---|
| `ediciones/*.json` | **Antigravity** | Solo lectura (salvo migración de esquema) | Contenido estructurado de cada edición |
| `ediciones/img/AAAA-MM-DD/` | **Antigravity** | Solo lectura | Gráficos SVG e ilustraciones de la edición |
| `pauta/` | **Antigravity** | Solo lectura | Pauta editorial semanal (`AAAA-Wnn.md`) |
| `redaccion/` | **Antigravity** (bajo pedido de Cris) | Lectura | Línea editorial, manual de estilo, fuentes y roles |
| `site/` | **Claude** | Lectura (`ESTILO-VISUAL.md`, plantilla SVG) | Plantillas Jinja2, `gaceta.css`, fuentes, guía visual |
| `gaceta/` | **Claude** | Ejecución (`validar`, `graficos`, `construir`) | Validador, generador de sitio y gráficos |
| `tests/`, `scripts/` | **Claude** | Ejecución (`pytest`) | Pruebas automatizadas y capturas |
| `.github/workflows/` | **Claude** | Solo lectura | Validación y publicación automática |
| `RUN-DIARIO.md`, `RUN-PAUTA.md` | Compartido | Actualizar si cambia el esquema o el flujo | Manual operativo de Antigravity |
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
- **Domingos (~18:00 Chile):** sigue `RUN-PAUTA.md` → genera `pauta/AAAA-Wnn.md` → commit `pauta: AAAA-Wnn` → `git pull --rebase` → push a `main`.
- **Diario (~06:30 Chile):** sigue `RUN-DIARIO.md` → genera `ediciones/AAAA-MM-DD.json` + `ediciones/img/AAAA-MM-DD/` → valida con `python -m gaceta.validar` → commit `edición AAAA-MM-DD: <titular>` → `git pull --rebase` → push a `main`.

### Flujo de Diseño (Claude)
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

### Tarea 1 — Pauta semanal (domingos, 18:00 hora de Chile)

> Abre el repositorio `cricros17/gaceta` (rama `main`), ejecuta `git pull --rebase`, lee `RUN-PAUTA.md` y síguelo al pie de la letra de principio a fin. Escribe solo en `pauta/`. No toques `site/` ni `gaceta/` (son de Claude). Si algo falla, no dejes nada a medias y avísame exactamente qué falló.

### Tarea 2 — Edición diaria (todos los días, 06:30 hora de Chile)

> Abre el repositorio `cricros17/gaceta` (rama `main`), ejecuta `git pull --rebase`, lee `RUN-DIARIO.md` y síguelo al pie de la letra de principio a fin. Escribe solo en `ediciones/` y `pauta/` (nunca toques `site/` ni `gaceta/`, que son de Claude). Valida con `python3 -m gaceta.validar ediciones/FECHA.json` antes de hacer commit y push. Al terminar, respóndeme con el titular, los minutos de lectura y el link de la edición. Si después de 2 intentos no pasa el validador o falla el push, no publiques nada y avísame exactamente qué falló.
