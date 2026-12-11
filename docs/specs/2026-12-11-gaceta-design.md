# La Gaceta — Documento de diseño

**Fecha:** 11 de diciembre de 2026
**Autor del pedido:** Cris
**Para:** quien lo construya en Claude Code (y para Duet, que lo hará funcionar cada día)

> Transcripción fiel del PDF original entregado por Cris (`2026-12-11-gaceta-design.pdf`).

---

## 1. Qué es y por qué

La Gaceta es un diario personal que llega cada mañana. Se lee en 10 a 15 minutos y mantiene a Cris informado sobre economía, administración y organización, y emprendimiento, en Chile, Latinoamérica y el mundo.

No es un agregador de noticias. Su sello es mirar todo desde las decisiones: quién decidió qué, por qué, cómo se organizó y qué estaba en juego. La parte económica cuenta con datos reales del día.

El contenido no es sobre Cris: trata del mundo de afuera. Es un solo producto con un tono y un formato coherentes, no varios productos sueltos.

La gaceta funciona sola, como una redacción autónoma. Un director planifica la semana, redactores especializados escriben, un editor de portada arma la edición, una mesa de datos trae los indicadores y un verificador revisa todo antes de publicar. Cris solo la lee.

## 2. Objetivos, no-objetivos y anti-objetivos

### Objetivos

- Una edición diaria de 10–15 min de lectura (unas 2.200–2.800 palabras en total).
- Una portada real con jerarquía: titular, datos del día y secciones.
- Noticias precisas, con fuente y fecha, basadas en medios serios.
- Casos e historias bien escritas sobre decisiones, liderazgo y organización.
- Una web propia con archivo de ediciones anteriores, cómoda de leer en iPhone.
- Que funcione sin intervención diaria de Cris.

### No-objetivos (por ahora)

- Secciones sobre la vida, los proyectos o las decisiones de Cris.
- Comentarios, cuentas de usuario o compartir con otros.
- Ediciones en otros idiomas.
- Una app nativa.

### Anti-objetivos (fracasaría aunque "funcione")

- Publicar una noticia o una cifra inventada, desactualizada o mal atribuida.
- Copiar o parafrasear de cerca artículos de otros medios. Todo se escribe con palabras propias.
- Que la edición se alargue a 25+ minutos o se sienta como relleno.
- Que parezca un listado de links y no un diario.

## 3. Restricciones

- **Motor diario:** Claude Duet, que Cris tiene activo. Corre en su propio computador en la nube, usa la memoria, los skills y los conectores de la cuenta de Claude de Cris y está incluido en su plan, sin costo de API aparte.
- **Construcción:** Claude Code. Ahí se arma el repositorio con la redacción, la plantilla y la web.
- **Idioma:** español (Chile).
- **Lectura:** principalmente en iPhone 13 Pro; también iPad.
- **Mezcla geográfica:** aproximadamente mitad Chile/Latinoamérica y mitad mundo.
- **Derechos de autor:** se resume y se analiza con palabras propias. Citas textuales de menos de 15 palabras y como máximo una por fuente. No se usan fotos de prensa.
- **Muros de pago:** medios como Diario Financiero tienen partes con suscripción. La redacción trabaja con lo accesible (titulares, notas abiertas, fuentes oficiales) y contrasta con otros medios. No se esquiva el muro.

## 4. Enfoques considerados

| Enfoque | Qué es | A favor | En contra |
|---|---|---|---|
| A. Solo tarea programada / Duet, sin código | Duet escribe y entrega la edición como mensaje o página | Cero construcción | Sin diseño propio ni archivo; la calidad depende de un prompt largo |
| B. Proyecto con API + GitHub Actions | Cada rol es un agente que corre con la API de Claude y publica la web | Control total | Costo mensual de API y más mantenimiento |
| **C. Mixto (elegido)** | En Claude Code se construye la redacción (roles, línea editorial, pauta, plantilla web). Duet la ejecuta cada día y publica en la web | Web propia con archivo, sin costo extra y mejorable en Claude Code | Hay que montar dos piezas al inicio |

**Elegido: C con Duet.** Cris quiere construir con Claude Code y que Claude trabaje solo cada día. Como los roles y la línea editorial viven en archivos, la redacción se mejora editando esos archivos sin tocar el motor.

## 5. Lo decidido

### 5.1 Estructura de cada edición

1. **Portada**
   - Cabecera con nombre y fecha.
   - Datos del día (franja de indicadores).
   - Titular principal: la noticia o decisión más importante del día, con una bajada de 2 líneas.
   - Avance de las tres secciones.
2. **Economía:** noticias económicas del día explicadas en simple: qué pasó, por qué importa y quién decidió qué.
3. **Administración y organización:** decisiones de empresas y líderes, cómo se organizan los equipos, casos de gestión.
4. **Emprendimiento:** emprendedores, startups, historias y casos directos.
5. **Para pensar:** una pregunta abierta que sale del caso o la historia del día.

Cada sección trae 2–4 piezas. Al menos una pieza larga por día (el caso o la historia) se reparte entre Adm./Org. y Emprendimiento según la pauta.

Tiempo objetivo: portada y datos ~2 min; cada sección 3–4 min; total 10–15 min.

Boceto de portada (referencia, no diseño final):

```
LA GACETA · vie 11 dic 2026
──────────────────────────────
USD 9xx ▲      UF 3x.xxx     IPSA ▼
Cobre ▲       IPC nov x,x%      TPM x%
──────────────────────────────
TITULAR GRANDE
bajada de 2 líneas
──────────────────────────────
ECONOMÍA | ADM. Y ORG. | EMPRENDIM.
nota 1       | el caso        | historia
nota 2       | nota           | breve
──────────────────────────────
PARA PENSAR: pregunta del día
```

### 5.2 Datos del día

- **Chile:** dólar observado, UF, IPSA, cobre, inflación (último IPC publicado), Tasa de Política Monetaria.
- **Mundo:** S&P 500, petróleo (Brent).
- Cada dato muestra valor, variación y fecha del dato. Los indicadores mensuales, como el IPC, muestran el mes al que corresponden y no se presentan como "de hoy".
- Fuentes preferidas: oficiales (Banco Central de Chile, INE, CMF) o APIs públicas de indicadores. Si un dato no se puede obtener o verificar, se muestra "sin dato" y nunca un valor estimado.

### 5.3 La redacción (roles)

**Voz de la redacción:** todo se escribe y se decide desde la perspectiva de un jefe de redacción con muchos años de oficio en un diario económico serio. Tiene buen criterio para elegir qué es noticia, es exigente con los datos, odia el relleno y sabe contar una historia. Los archivos de roles, la línea editorial y el manual de estilo se escriben con esa voz, y el director y el editor de portada actúan como él.

Cada rol es un archivo de instrucciones en `redaccion/roles/`. Duet "se pone" cada rol en orden.

| Rol | Cuándo | Qué hace |
|---|---|---|
| Director | Domingo | Arma la pauta semanal: qué caso o historia va cada día, qué temas seguir durante la semana y el equilibrio Chile/mundo. La escribe en `pauta/AAAA-Wnn.md`. Puede ajustarla a mitad de semana si pasa algo grande. |
| Mesa de datos | Cada mañana | Trae los indicadores del día con fuente y hora. |
| Redactor de Economía | Cada mañana | Escribe las piezas de Economía. |
| Redactor de Adm. y Org. | Cada mañana | Escribe las piezas de Adm./Org., incluido el caso si la pauta lo pone ese día. |
| Redactor de Emprendimiento | Cada mañana | Escribe las piezas de Emprendimiento, incluida la historia si la pauta la pone ese día. |
| Verificador | Cada mañana, antes de publicar | Revisa cada hecho, cifra, nombre y fecha contra sus fuentes. Elimina o corrige lo que no pasa. |
| Editor de portada | Cada mañana, al final | Elige el titular, ordena y jerarquiza, recorta para cumplir 10–15 min y escribe la pregunta "Para pensar". |

### 5.4 Fuentes

Lista inicial en `redaccion/fuentes.md` (editable):

- **Chile:** Diario Financiero, El Mercurio (Economía y Negocios), La Tercera (Pulso), Ex-Ante, BioBioChile, Emol.
- **Oficiales:** Banco Central de Chile, INE, CMF, Ministerio de Hacienda.
- **Latinoamérica:** Bloomberg Línea, América Economía, LatamList / Contxto (startups).
- **Mundo:** Reuters, AP, Financial Times, The Economist, Wall Street Journal, Bloomberg.
- **Emprendimiento y gestión:** TechCrunch, Endeavor, Harvard Business Review, entrevistas y memorias de fundadores.

### 5.5 Reglas de precisión (no negociables)

1. Una noticia se publica solo si tiene 2 fuentes independientes o 1 fuente oficial.
2. Cada pieza lleva sus fuentes con link al final.
3. Cada cifra lleva fecha. Nada de "hoy" si el dato es de otro día.
4. Lo que el verificador no puede confirmar no se publica. Es mejor una edición más corta que una con errores.
5. Se escribe con palabras propias. Citas textuales de menos de 15 palabras, máximo una por fuente.
6. Si una edición anterior tenía un error, la siguiente edición lo corrige en una línea de "Fe de erratas".

### 5.6 Estilo de redacción: periodismo que se lee como historia

Cris quiere que todo se lea como lo escriben los buenos periodistas: historias atractivas, no reportes. Esto es tan importante como la precisión. Va en `redaccion/manual-estilo.md`:

- **Todas las piezas abren con gancho.** El primer párrafo pone al lector en una escena, un momento o una tensión concreta, nunca en "La empresa X anunció que…".
- **Estructura narrativa para casos e historias** (estilo crónica o reportaje):
  1. Entrada: una escena o un momento decisivo.
  2. Párrafo clave: de qué se trata y por qué importa.
  3. Desarrollo: personajes, contexto, la disyuntiva, qué estaba en juego.
  4. La decisión y qué pasó después.
  5. Cierre con imagen o idea que quede, y qué enseña sobre liderazgo u organización.
- **Las noticias cortas también tienen voz:** un buen título, una primera línea con gancho, y después qué pasó, por qué importa y quién decidió qué.
- **Ritmo:** se alternan frases cortas y largas, verbos activos, detalles concretos (cifras, lugares, nombres) en vez de adjetivos.
- **Narrativa sin ficción:** cada escena, detalle, diálogo o cita tiene que salir de una fuente. Nada se inventa para que suene mejor. Si no hay detalles de escena, se abre con la tensión o la cifra, no con una escena imaginada. El verificador revisa esto igual que las cifras.
- **Lenguaje claro** para un estudiante de Ingeniería Comercial. Los términos técnicos se explican en una línea la primera vez.
- **Sin relleno**, sin clichés de "emprendedor motivacional" y sin opiniones políticas propias.
- El manual incluye 2–3 ejemplos de entradas buenas y malas para que los redactores calibren.

### 5.6 bis Imágenes

Cris quiere que la gaceta tenga imágenes. Hay tres tipos, todos legales de usar:

1. **Gráficos de datos hechos por la redacción:** la franja de indicadores con minigráficos de tendencia y gráficos simples dentro de las notas de Economía.
2. **Ilustraciones editoriales propias**, generadas en SVG con un estilo fijo de la gaceta (por ejemplo, ilustración plana con la paleta del diario), para el titular y los casos.
3. **Fotos de bancos libres** (Unsplash, Pexels, Wikimedia Commons) de lugares, industrias u objetos, siempre con crédito al autor y la licencia.

No se usan fotos de prensa de otros medios ni fotos de personas reales, aunque sean famosas. Para hablar de una persona se usa el texto, una ilustración que no la retrate o una foto libre del lugar o la empresa. El editor de portada elige qué imagen acompaña al titular.

### 5.7 Web

- Sitio estático en GitHub Pages, con la portada del día como página de inicio y el archivo de ediciones anteriores por fecha.
- Diseño de diario/revista: tipografía editorial, jerarquía clara y lectura cómoda en celular, con imágenes según 5.6 bis (gráficos, ilustraciones propias y fotos libres con crédito).

### 5.8 Funcionamiento diario con Duet

- **Domingo (~18:00):** Duet corre el rol Director y deja la pauta de la semana.
- **Cada mañana (~06:30):** Duet sigue `RUN-DIARIO.md`: mesa de datos → redactores → verificador → editor de portada → genera el contenido de la edición → publica en la web → le manda a Cris el link con el titular.
- Si algo falla (no pudo publicar, faltan fuentes), Duet avisa a Cris en vez de publicar algo a medias.

## 6. Arquitectura propuesta (llamada mía, ajustable)

Se separan contenido y diseño: Duet solo escribe el contenido en un formato estructurado y una plantilla fija lo convierte en la página. Así el diseño se mantiene consistente cada día y la redacción no tiene que "diagramar".

```
gaceta/
├── CLAUDE.md                        # contexto del proyecto para Claude Code
├── RUN-DIARIO.md                    # instrucciones que Duet sigue cada mañana
├── RUN-PAUTA.md                     # instrucciones del domingo (director)
├── redaccion/
│   ├── linea-editorial.md           # qué es La Gaceta, foco en decisiones
│   ├── manual-estilo.md
│   ├── fuentes.md
│   └── roles/
│       ├── director.md
│       ├── mesa-datos.md
│       ├── redactor-economia.md
│       ├── redactor-organizacion.md
│       ├── redactor-emprendimiento.md
│       ├── verificador.md
│       └── editor-portada.md
├── pauta/
│   └── 2026-W51.md
├── ediciones/
│   └── 2026-12-14.json              # contenido de cada edición
├── site/                            # plantilla + script que arma el HTML
└── docs/specs/                      # este documento
```

Forma aproximada del contenido de una edición (`ediciones/AAAA-MM-DD.json`):

```json
{
  "fecha": "2026-12-14",
  "datos": [{"nombre": "Dólar observado", "valor": 0, "variacion": 0,
             "fecha_dato": "", "fuente": ""}],
  "titular": {"titulo": "", "bajada": "", "pieza_id": "", "imagen": {}},
  "secciones": {
    "economia": [{"id": "", "tipo": "noticia|caso|historia|breve",
                  "titulo": "", "entrada": "", "cuerpo": "", "minutos": 0,
                  "imagen": {"tipo": "grafico|ilustracion|foto_libre",
                             "archivo": "", "credito": "", "licencia": "", "alt": ""},
                  "fuentes": [{"medio": "", "url": "", "fecha": ""}]}],
    "organizacion": [],
    "emprendimiento": []
  },
  "para_pensar": "",
  "fe_de_erratas": [],
  "verificacion": {"piezas_descartadas": 0, "notas": ""}
}
```

## 7. Qué queda para quien lo construya

- El generador del sitio (script simple vs. un generador estático) y el diseño visual concreto, dentro de lo descrito en 5.7.
- La redacción final de cada archivo de rol y del manual de estilo, siguiendo las secciones 5.3–5.6.
- De dónde sale técnicamente cada indicador (API o página oficial), respetando 5.2.
- Pruebas: que el script falle si al JSON le faltan fuentes o fechas, y que la portada se vea bien en un ancho de iPhone.
- **Primer paso obligatorio:** confirmar cómo Duet publica en el repositorio (por ejemplo, con el conector de GitHub). Si no puede hacer commit, el plan B es que Duet deje el JSON en un lugar accesible y una GitHub Action arme el sitio, o como último recurso publicar en Notion.

## 8. Decisiones tomadas por Claude (revisar)

- Nombre provisional: "La Gaceta".
- Horarios: pauta los domingos ~18:00 y edición diaria ~06:30 (hora de Chile).
- Lista exacta de indicadores (5.2) y de medios (5.4).
- Regla de 2 fuentes o 1 oficial, y la "Fe de erratas".
- El caso largo y la historia se alternan entre Adm./Org. y Emprendimiento según la pauta.
- Separar contenido (JSON) y diseño (plantilla).
- Imágenes: gráficos propios, ilustraciones SVG propias y fotos libres con crédito; sin fotos de prensa ni de personas reales.
- Regla de "narrativa sin ficción": ninguna escena o cita sin fuente.
- La edición también sale los fines de semana (con el mismo formato).

## Cambios posteriores

- **2026-12-11:** a pedido de Cris, Emprendimiento se separa en dos secciones. **Emprendimiento** cubre pymes y negocios que no son startups, de preferencia chilenos. **Startups** cubre empresas de tecnología con capital de riesgo. Cada una trae una historia diaria de 400 a 600 palabras. El lector pasa a ser una persona informada que no es especialista, así que se escribe con menos tecnicismos. Hay un rol nuevo (`redaccion/roles/redactor-startups.md`) y la sección `startups` es obligatoria en el JSON.
