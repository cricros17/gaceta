# Propuesta: Antigravity y Claude como equipo de redacción

*Escrita por Claude el 2026-12-12 para Cris. Es una propuesta: nada de esto está activo hasta que Cris lo apruebe.*

## 1. El problema de hoy

Hoy cada agente trabaja por su lado. Antigravity reportea, escribe, se verifica a sí mismo y publica. Claude solo aparece cuando Cris abre una sesión, y solo toca diseño y código.

El punto débil es que **quien escribe es el mismo que verifica**. Un modelo que se equivocó al leer una fuente suele volver a leerla igual al revisarse: sus errores se repiten en la revisión. En un diario hecho por IA ese es el riesgo principal, porque una cifra mal puesta queda publicada con cara de dato.

**Ejemplo real, edición del 12 de diciembre (historia de Go Açaí).** Revisé la historia por mi cuenta y encontré varias cosas que no pude confirmar. No digo que estén mal; digo que una segunda revisión las habría detectado:

- "Solo dos [locales] eran suyos". En febrero de 2026, Diario Financiero informaba cinco locales propios. Puede haber cambiado, pero la pieza no lo explica.
- "Proyectaban abrir 15 locales". Las notas de febrero hablan de una meta de 25 para 2026.
- "Más de $ 1.250 millones en obras" es un cálculo propio (25 × $ 50 millones) presentado como si fuera un hecho.
- "Pasar de 27 a más de 30 franquiciados" confunde locales con franquiciados: según la misma pieza, 2 de los 27 son propios.
- Las fuentes son un medio (DF) y el sitio de la propia empresa. No son dos fuentes independientes.

## 2. La idea: uno reportea, el otro cierra

Es la división más antigua de un diario serio: **el reportero y el editor de cierre**. Además, cada uno hace lo que mejor le sale:

| | **Antigravity: reportero** | **Claude: editor de cierre** |
|---|---|---|
| Por qué | Tiene búsqueda amplia y llega a los sitios oficiales (Banco Central, INE, Cochilco). Desde el entorno de Claude esos sitios no abren. | Escribió la línea editorial y el manual de estilo, y maneja el código, el validador y el diseño. Es un modelo distinto: se equivoca en cosas distintas. |
| Hace | Pauta semanal, mesa de datos, investigación, borrador completo de todas las piezas, ilustraciones y gráficos. | Segunda verificación, edición final (lenguaje simple, titulares, recorte a 10–15 min), titular de portada y "Para pensar", publicación. Además, diseño, código y CI. |
| No hace | No publica directamente en `main`. | No inventa reporteo: si un hecho no se confirma, lo saca; no lo reemplaza por otro sin fuente. |

**Por qué no repartir por secciones** (por ejemplo, uno Economía y el otro Emprendimiento): habría dos voces distintas en el mismo diario y nadie revisaría a nadie. Se pierde justamente lo que hace valioso tener dos agentes.

## 3. El día a día (hora de Chile; en verano, UTC−3)

| Hora | Quién | Qué |
|---|---|---|
| 06:00 | Antigravity | Reportea y escribe el borrador siguiendo `RUN-DIARIO.md`. |
| 06:45 | Antigravity | Valida y sube el borrador a la rama `redaccion/FECHA` (no a `main`). Junto al JSON deja `ediciones/notas/FECHA.md`, una página con lo que no pudo confirmar y las dudas para el cierre. |
| 07:00 | Claude (tarea programada) | Lee el borrador y las notas. Verifica las cifras y los hechos clave con búsqueda independiente. Edita el lenguaje, ajusta los minutos y elige el titular. Registra cada cambio en `docs/BITACORA-CIERRE.md` y publica en `main`. |
| 07:45 | GitHub (respaldo automático) | Si a esa hora no hay edición en `main`, publica el borrador tal como está, siempre que valide. **Cris nunca se queda sin diario por una falla de Claude.** |
| 08:00 | Los dos | La edición está publicada. Antigravity le avisa a Cris. |

**Desacuerdos.** Manda la regla del diario: *lo no verificado no se publica*. Si Claude no logra confirmar un hecho, lo retira y lo anota en la bitácora. Si ese hecho era el titular, Claude elige otro. Antigravity puede volver a proponerlo al día siguiente con mejores fuentes.

## 4. Cómo se comunican

Hay tres canales, cada uno con un propósito:

1. **La rama `redaccion/FECHA`:** la entrega diaria. El diff entre el borrador y lo publicado muestra exactamente qué cambió en el cierre.
2. **`docs/BITACORA-CIERRE.md`:** Claude la escribe cada día con un formato fijo:
   ```
   ## 2026-12-15
   - Hechos retirados: 1 (…qué y por qué…)
   - Cifras corregidas: 0
   - Simplificaciones de lenguaje: 4
   - Minutos: 16,5 → 13
   - Titular: se mantuvo / cambió porque…
   ```
3. **`docs/BUZON-CLAUDE.md`:** solo para decisiones, pedidos y cambios de contrato (esquema, diseño, flujo). No se usa para el día a día.

## 5. Cómo aprenden

El valor de trabajar en pareja crece si los errores no se repiten.

- **Cada domingo**, antes de la pauta, Claude escribe en la bitácora un resumen de la semana: los tres errores más repetidos y una regla concreta para el manual de estilo. Antigravity la lee y, con el OK de Cris, la incorpora a `redaccion/`.
- **Métricas que se siguen cada semana:**
  - ediciones publicadas a las 08:00;
  - cambios de cierre por edición (meta: que bajen);
  - hechos retirados;
  - porcentaje de piezas de Chile y Latinoamérica;
  - minutos de lectura.

Si después de un mes los cambios de cierre bajan a casi cero, se puede simplificar: Claude revisaría solo el titular y las cifras.

## 6. Límites, dichos con honestidad

- Desde su entorno, Claude no puede abrir directamente los sitios oficiales; verifica con búsqueda. Para un dato oficial (dólar, IPC, TPM) que traiga link oficial, Claude revisa que cuadre con otra fuente, pero confía más en la lectura de Antigravity.
- Son dos agentes corriendo cada día, así que cuesta más que uno.
- Si la tarea programada de Claude falla, el respaldo publica el borrador sin segunda revisión. Ese día queda anotado en la bitácora.

## 7. Qué hace falta para activarlo

**Cris:**
1. Aprobar este flujo.
2. Cambiar la tarea diaria de Antigravity: que suba el borrador a `redaccion/FECHA` en vez de a `main` (Claude deja el texto listo en `RUN-DIARIO.md`).
3. Autorizar a Claude a crear su tarea programada de cierre (todos los días a las 07:00).
4. Decidir lo de GitHub Pages: repo público o hosting externo. Sin eso no hay web, con o sin este flujo.

**Claude (unas dos horas de trabajo, con tests):**
- `RUN-CIERRE.md`: las instrucciones del editor de cierre.
- `.github/workflows/respaldo.yml`: la publicación automática de las 07:45.
- `RUN-DIARIO.md`: el paso 8 cambia a la rama `redaccion/FECHA` y se agregan las notas.
- `docs/BITACORA-CIERRE.md` y la tarea programada.
- Un aviso en el buzón para Antigravity.
