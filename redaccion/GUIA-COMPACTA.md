# Guía editorial compacta de La Gaceta

Referencia densa para `RUN-DIARIO.md` y `RUN-INSUMOS.md` (`redaccion/*.md` queda como respaldo).

## 1. Identidad, foco y mezcla
- **Lector y lengua:** lector informado en Chile, **no especialista**. **Registro de diario serio y ágil:** español de Chile culto y formal, interesante pero sin coloquialismos ("plata" por dinero, "pegarle", modismos) ni tono acartonado. **10 a 15 min** totales (preferir 9 piezas sólidas a 12 con relleno).
- **Mezcla:** ~**50% Chile/Latam, ~50% mundo** (por piezas).
- **Sello — decisiones:** responder (1) **quién** (nombre/cargo), (2) **qué** (cifra/fecha), (3) **por qué** (datos o cita; si no se sabe, se dice), (4) **disyuntiva**, (5) **organización** y (6) **impacto**.
- **Transparencia:** si trata de **Anthropic** o **Google** (o vínculo comercial relevante), declararlo en 1 línea.

## 2. Estilo y prohibiciones
- **Gancho (1.er párrafo):** escena documentada > tensión > cifra sorprendente. **Nunca** abrir con `"La empresa X anunció que..."`, `"En el marco de..."`, `"Cabe destacar..."` ni definiciones.
- **`entrada` vs `cuerpo`:** `entrada` (1–2 frases) no se repite en `cuerpo`. `cuerpo`: texto plano, `\n\n` entre párrafos, solo `## ` para intertítulos.
- **Títulos:** ≤ 12 palabras, con verbo, minúscula inicial (salvo nombres propios), sin `!` ni preguntas retóricas.
- **Lenguaje:** explicar términos técnicos en 1 línea la 1.ª vez (TPM, IPoM, EBITDA, Serie A, valoración, capital semilla, pivotear); traducir % a escala cotidiana; máx. **3 siglas**/pieza.
- **Cifras:** formato chileno (`1.250.000`, `4,5%`, `$`, `US$`, `US$ 120 millones`), comparadas. Cálculos propios derivados se marcan como tales o se omiten.
- **Prohibiciones:** `"cabe destacar"`, `"en el marco de"`, `"en ese sentido"`, `"a nivel de"`, `"es importante mencionar"`, `"en un mundo cada vez más..."`, `"sin lugar a dudas"`, `"apuesta"` (sin apuesta real), `"disruptivo"`, `"ecosistema"` sin sustantivo; coloquialismos (`"plata"` por dinero, `"pegarle"`, `"súper"` fuera de cita, modismos informales); motivacional (`pasión`, `sueño`, `resiliencia`, `salir de la zona de confort`); opinión política; cierres `"solo el tiempo dirá"`/`"habrá que esperar"`; alusiones a Cris.

## 3. Verificación y no ficción
- **Respaldo:** **2 fuentes independientes** de medios serios **o 1 fuente oficial primaria** (BCCh, INE, CMF, Hacienda, Cochilco, SEC, Fed, BCE). Cables repetidos = **1 fuente**. **El sitio propio de la empresa NO cuenta como 2.ª fuente independiente.**
- **Muros:** solo contenido abierto (o titular si trae el hecho) y fuentes oficiales; nunca esquivar muros ni citar lo no leído.
- **Cero ficción:** sin escenas, gestos, horas, diálogos ni emociones sin fuente.
- **Citas:** `«...»`, **≤ 14 palabras**, máx. **1/fuente**. Redactar con palabras propias.
- **Fechas/links:** toda cifra fechada; nunca `"hoy"` para otro día. `fuentes`: `medio`, `url` directa (no portada) y `fecha` real (`AAAA-MM-DD`).
- **Fe de erratas:** revisar edición previa; si hubo error, *"En la edición del D de mes dijimos X; lo correcto es Y (fuente)."*.
- **Minutos:** `round(((palabras(entrada) + palabras(cuerpo)) / 200) * 2) / 2` (mín. `0.5`). No inflar.

## 4. Mesa de datos (8 indicadores en orden exacto)
`Dólar observado` · `UF` · `IPSA` · `Cobre` · `IPC` · `TPM` · `S&P 500` · `Brent`.
- Nunca estimar: si falta verificación, `"valor": null` y explicar en `verificacion.notas`.
- `IPSA`, `S&P 500`, `Cobre`, `Brent` llevan `fecha_dato` del **último cierre hábil** (no oficiales: 2 fuentes; si difieren > 0,5%, elegir la más confiable o `null`). Ninguna `fecha_dato` > `fecha` edición.
- `IPC`: `variacion: null`, `periodo: "<mes> <año>"`, `fecha_dato: "AAAA-MM"`. `TPM`: `variacion_unidad: "pb"`. `serie` opcional (5–20 puntos).

## 5. Secciones, piezas y portada
- **`economia` (`eco-`):** 1–4 piezas (meta 2–3, ~3–4 min): noticias (250–450 pal., Chile/Latam + mundo) y breves (80–150 pal.). Gráfico opcional (`gaceta.graficos`).
- **`organizacion` (`org-`):** 1–4 piezas; con **caso** (3–4 días/sem): `tipo: "caso"`, 700–1.000 pal. (4–5 min) en crónica + SVG + 1–2 noticias/breves. Sin caso: 2–3 noticias/breves.
- **`emprendimiento` (`emp-`):** 1–3 piezas (~3 min); **1 `historia`** diaria (400–600 pal.) de pyme (**NO startup**; ≥ 4/7 chilenas) + SVG + opcional 1–2 breves. Atribuir cifras.
- **`startups` (`sta-`):** 1–3 piezas (~3 min); **1 `historia`** diaria (400–600 pal.) tech/VC + SVG + opcional 1–2 noticias/breves (≥ 1/sem mundo).
- **Orden y suma:** caso/historia primero, luego importancia. Total: **10 a 15 min**.
- **`titular` y `para_pensar`:** `titulo` ≤ 12 pal. con verbo; `bajada` 25–40 pal. (quién/por qué); `pieza_id` válido; `imagen` obligatoria. `para_pensar`: 1 pregunta abierta del caso/historia que obligue a tomar posición.

## 6. Línea gráfica y de datos + Insumos (`RUN-INSUMOS.md`)
- **Estándar visual por edición:** titular con imagen potente (`foto_libre` o ilustración `generate_image`) + **4 a 5 piezas con visual propio**, incluyendo **1 a 2 gráficos de datos (`gaceta.graficos`)** bien escalados. Paleta: `#FAFAF7` · `#1B2430` · `#1F6F5F` · `#A9562B` · `#B03A2E` · `#5E6670` · `#DDE3DC`.
- **Fotos libres (`foto_libre`, preferida):** Wikimedia Commons (API JSON), Unsplash o Pexels, recortada a **16:9 (`1280×720` JPEG < 250 KB)** en `ediciones/img/FECHA/<id>.jpg`, **inspeccionada con `view_file`** (nitidez, cero marcas de agua, cero rostros reconocibles), con `credito` y `licencia`.
- **Ilustraciones conceptuales (`ilustracion`):** si no hay foto adecuada, usar **`generate_image`** (`16:9`, estilo grabado/editorial sobrio con paleta de marca, sin texto, personas ni logos) convertido a `1280×720` JPEG (`credito: "Ilustración: La Gaceta"`). Evitar SVGs geométricos básicos salvo respaldo. Gráficos: `python3 -m gaceta.graficos spec.json ediciones/img/FECHA/<id>.svg`.
- **Insumos (`pauta/insumos/AAAA-Wnn.md`, dom 14:00):** `Agenda confirmada`, `Temas en desarrollo`, 4–6 casos, 7–9 Emprendimiento (>50% chilenas), 7–9 Startups y `La semana que pasó`. Solo verificados (≥ 2 fuentes o 1 oficial; sin sitio propio), sin repetir empresas en 28 días. La pauta la arma Claude (17:45).
