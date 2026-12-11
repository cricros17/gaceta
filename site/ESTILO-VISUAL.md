# La Gaceta — Guía visual

Lo que deben respetar los roles cuando hacen una ilustración o un gráfico, y quien toque `site/`.

## Idea

Un diario económico chileno, sobrio y moderno. La paleta sale del **cobre**, la materia prima que más pesa en la economía chilena, y del **cardenillo**, el verde que toma el cobre cuando se oxida. El único elemento llamativo es la **pizarra de datos**: una franja oscura bajo la cabecera, con cifras tabulares y minigráficos. Todo lo demás es tranquilo y se lee bien en un iPhone.

## Paleta

| Nombre | Hex | Uso |
|---|---|---|
| Papel | `#FAFAF7` | Fondo general (blanco frío, no crema) |
| Tinta | `#1B2430` | Texto, fondo de la pizarra de datos |
| Cardenillo | `#1F6F5F` | Enlaces, nombres de sección, lo que sube |
| Cobre | `#A9562B` | Único acento cálido: filete de cabecera, "Para pensar", dato destacado en gráficos |
| Baja | `#B03A2E` | Lo que baja (siempre junto a ▼, nunca solo el color) |
| Gris | `#5E6670` | Metadatos, fechas, fuentes |
| Niebla | `#DDE3DC` | Filetes, fondos suaves, rejillas de gráficos |

En la pizarra oscura, sube = `#6CC3AC` y baja = `#F2948A` (contraste AA sobre tinta).

## Tipografía

- **Newsreader** (serif para prensa, con tamaños ópticos): cabecera, titulares, cuerpo de texto.
- **Public Sans** (sans neutra, cifras tabulares): datos, fechas, tiempos de lectura, fuentes.
- Las fuentes se sirven desde `site/estatico/fuentes/` (licencia SIL Open Font License).
- Escala (móvil): cuerpo 19 px / 1,6 · titular 34 px · título de pieza 32 px · título en portada 21 px · meta 13–14 px.
- Sin mayúsculas sostenidas en etiquetas. Las etiquetas van en minúscula inicial, en Public Sans.

## Ilustraciones editoriales (SVG propio)

Parten de la plantilla `site/estatico/ilustraciones/plantilla.svg`.

- **Formato:** `viewBox="0 0 1600 900"` (16:9), sin texto adentro, menos de 40 KB.
- **Estilo:** ilustración plana y geométrica. Formas llenas sin degradados ni sombras, con un máximo de 5 colores de la paleta. El fondo es Niebla o Papel y se puede usar la trama de puntos de la plantilla.
- **Temas:** objetos, lugares e industrias (contenedores, grúas, un yacimiento, monedas, un edificio, una planta solar, una balanza, engranajes). Se usan metáforas visuales simples.
- **Prohibido:** retratar personas reales, caras reconocibles o logos de marcas, y copiar ilustraciones o fotos de otros medios. Si la pieza trata de una persona, se dibuja el lugar, el objeto o la idea, nunca a la persona.
- **Archivo:** `ediciones/img/AAAA-MM-DD/<id-pieza>.svg`, con `"tipo": "ilustracion"`, `"credito": "Ilustración: La Gaceta"` y un `alt` que describa lo que se ve.

## Gráficos de datos

- Se generan con `python -m gaceta.graficos spec.json ediciones/img/AAAA-MM-DD/<nombre>.svg`.
- Cada gráfico tiene título, unidad y fuente con fecha. El último dato se destaca en cobre y los negativos van en rojo "Baja".
- Un gráfico muestra una sola idea, con no más de 12 barras o 30 puntos.
- En la franja de datos, el minigráfico aparece solo si el dato trae `serie` (lista de valores, el último es el de hoy).

## Fotos libres

- Solo de Unsplash, Pexels o Wikimedia Commons, de lugares, industrias u objetos. Nunca personas reconocibles.
- Siempre con `credito` (autor / banco) y `licencia`. El validador rechaza una `foto_libre` sin ellos.
