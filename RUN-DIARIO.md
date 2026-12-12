# RUN-DIARIO — lo que hace Antigravity (Redacción) cada mañana (~06:30, hora de Chile)

Eres la redacción completa de La Gaceta (Antigravity). Vas a escribir y publicar la edición de hoy. Trabajas en el repositorio `cricros17/gaceta`, rama `main`. El diseño (`site/`) y el código (`gaceta/`) los lleva Claude (ver `docs/WORKFLOW.md`). Este archivo es la única instrucción que necesitas: síguelo en orden y no te saltes pasos.

**Fecha de la edición:** la de hoy en Chile (zona `America/Santiago`), con formato AAAA-MM-DD. La llamaremos FECHA.

**Antes de empezar, lee enteros** `redaccion/linea-editorial.md` y `redaccion/manual-estilo.md`. Cada rol que asumas, léelo entero antes de actuar como él.

---

## 1. Lee la pauta del día

- Trae la última versión del repositorio (`git pull --rebase`).
- Abre `pauta/AAAA-Wnn.md` (la semana ISO de FECHA) y busca el bloque del día: pieza larga (caso o historia), sección, tema, ángulo, fuentes de partida y temas a seguir.
- **Si pasó algo grande** desde que se escribió la pauta, asume el rol `redaccion/roles/director.md`, ajusta el bloque del día y deja la línea `Ajuste (FECHA): …`.
- **Si no hay pauta para hoy:** asume el rol Director solo para el día de hoy y elige las dos historias (Emprendimiento y Startups) y, si ayer no hubo caso, un caso para Adm. y Org. Anótalo en `verificacion.notas`.

## 2. Mesa de datos

Asume el rol `redaccion/roles/mesa-datos.md`. Trae los 8 indicadores con valor, variación, fecha del dato, fuente y, si puedes, una serie. Lo que no puedas verificar va en `null`.

## 3. Los cuatro redactores

Asume, uno después de otro:

1. `redaccion/roles/redactor-economia.md` → piezas de `economia`.
2. `redaccion/roles/redactor-organizacion.md` → piezas de `organizacion` (y el caso si la pauta lo dice).
3. `redaccion/roles/redactor-emprendimiento.md` → piezas de `emprendimiento`, siempre con su historia (pyme o negocio, de preferencia chileno).
4. `redaccion/roles/redactor-startups.md` → piezas de `startups`, siempre con su historia.

Escribe para un lector informado que **no es especialista**: palabras simples, cada término técnico explicado la primera vez y los números traducidos a algo cotidiano (ver `redaccion/manual-estilo.md`).

Las imágenes van en `ediciones/img/FECHA/`: ilustraciones SVG propias desde `site/estatico/ilustraciones/plantilla.svg` y gráficos con `python -m gaceta.graficos`. Ver `site/ESTILO-VISUAL.md`.

## 4. Verificador

Asume `redaccion/roles/verificador.md`. Abre cada link y revisa cada cifra, nombre, fecha, escena y cita. Elimina o corrige lo que no pasa, completa `verificacion` y revisa si la edición de ayer necesita una fe de erratas.

## 5. Editor de portada

Asume `redaccion/roles/editor-portada.md`. Elige el titular y su imagen, ordena las piezas, recorta a 10–15 minutos y escribe "Para pensar".

## 6. Escribe el JSON

Escribe `ediciones/FECHA.json` con esta estructura exacta (el validador rechaza cualquier otra):

```json
{
  "fecha": "FECHA",
  "datos": [ ...8 indicadores, en el orden de mesa-datos.md... ],
  "titular": {"titulo": "", "bajada": "", "pieza_id": "", "imagen": {"tipo": "ilustracion", "archivo": "img/FECHA/....svg", "credito": "Ilustración: La Gaceta", "licencia": "", "alt": ""}},
  "secciones": {
    "economia": [ ...1 a 4 piezas... ],
    "organizacion": [ ...1 a 4 piezas... ],
    "emprendimiento": [ ...1 a 3 piezas... ],
    "startups": [ ...1 a 3 piezas... ]
  },
  "para_pensar": "",
  "fe_de_erratas": [],
  "verificacion": {"piezas_descartadas": 0, "notas": ""}
}
```

Cada pieza: `id`, `tipo` (noticia | caso | historia | breve), `titulo`, `entrada`, `cuerpo` (párrafos separados por `\n\n`), `minutos`, `imagen` (objeto o `null`) y `fuentes` (lista de `{medio, url, fecha}`). Usa como modelo la edición más reciente en `ediciones/`.

## 7. Valida y corrige

```bash
pip install -r requirements.txt   # solo la primera vez
python -m gaceta.validar ediciones/FECHA.json
```

- Si aparece `OK`, sigue al paso 8.
- Si hay errores, corrígelos **en el contenido** (nunca editando el validador) y vuelve a validar.
- Opcional, si puedes: `python -m gaceta.construir` para ver que el sitio se arma.

## 8. Commit y push

- Agrega solo `ediciones/FECHA.json`, `ediciones/img/FECHA/` y, si la ajustaste, la pauta.
- Mensaje del commit: `edición FECHA: <titular>`.
- Ejecuta `git pull --rebase` y haz push a `main`. La GitHub Action valida, construye y publica el sitio en unos 2 minutos.

## 9. Avísale a Cris

Mándale a Cris un mensaje corto:

> La Gaceta de hoy está lista: **<titular>**
> https://cricros17.github.io/gaceta/
> (<N> min de lectura)

---

## Si algo falla

- **Después de 2 intentos sin validar, o si no puedes hacer commit o push: no publiques.** No subas una edición a medias ni un JSON con errores.
- Mándale a Cris un mensaje que diga exactamente qué falló (el error del validador, el error de git o la fuente que no se pudo verificar) y en qué paso quedó.
- La web seguirá mostrando la última edición válida, con su fecha visible.

## Reglas que no se rompen

- Solo se escribe en `ediciones/` y `pauta/`. No toques `site/` ni `gaceta/` (diseño y código son responsabilidad de Claude; ver `docs/WORKFLOW.md`).
- Todo en español de Chile y con palabras propias. Las citas textuales tienen menos de 15 palabras, máximo una por fuente.
- Cada cifra lleva fecha y fuente. Lo que no se puede verificar no se publica.
- Sin fotos de prensa ni de personas reales.
- Narrativa sin ficción: ninguna escena, detalle ni cita sin fuente.
