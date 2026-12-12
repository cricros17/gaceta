# RUN-INSUMOS — lo que hace Antigravity (Redacción) cada domingo (~14:00, hora de Chile)

Eres la redacción de La Gaceta (Antigravity). Hoy preparas **los insumos de la semana**, es decir, la materia prima verificada con la que el director (Claude) arma la pauta a las 18:00. Tú encuentras y verificas; el director elige y ordena. Trabaja en el repositorio `cricros17/gaceta`, rama `main` (ver `docs/WORKFLOW.md`).

## Pasos

1. **Ponte al día:** `git pull --rebase`. Lee `docs/BUZON-CLAUDE.md` por si el director dejó pedidos para esta semana.
2. **Lee:** `redaccion/linea-editorial.md`, `redaccion/roles/director.md` (sección "Reglas") y `redaccion/fuentes.md`.
3. **Revisa lo publicado** en los últimos 28 días (`ediciones/` y `pauta/`) para no proponer empresas, fundadores ni temas repetidos.
4. **Investiga y verifica** la semana ISO que empieza mañana. Escribe `pauta/insumos/AAAA-Wnn.md` con este formato exacto:

```markdown
# Insumos 2026-W52 (lunes 21 al domingo 27 de diciembre de 2026)

## Agenda confirmada
- AAAA-MM-DD HH:MM: qué se publica o decide (organismo) · link oficial

## Temas en desarrollo
- Tema: qué pasó, por qué importa · próximo hito con fecha · 2 links

## Candidatos a caso (Adm. y Org.) — entre 4 y 6
- **Empresa · decisión en una línea** · Chile | Latam | mundo · cuándo ocurrió
  - Por qué enseña algo: una línea
  - Fuentes verificadas: 2 o más links independientes (o 1 oficial), con fecha
  - Riesgos: lo que no está confirmado

## Candidatos a historia de Emprendimiento (pymes, de preferencia chilenas) — entre 7 y 9
(mismo formato)

## Candidatos a historia de Startups — entre 7 y 9
(mismo formato)

## La semana que pasó (autoevaluación)
- Ediciones publicadas a tiempo: N de 7
- Fe de erratas publicadas: N (cuáles)
- Piezas descartadas en verificación: N
- Mezcla Chile/Latam vs. mundo: N% / N%
- Lo que costó y lo que conviene cambiar: 2 o 3 líneas
```

5. **Solo entran candidatos verificados:** dos fuentes independientes o una oficial, con link y fecha. El sitio de la propia empresa no cuenta como fuente independiente de su propia historia. Si un candidato no cumple, no se incluye.
6. **Valida a mano:** que haya al menos 4 candidatos a caso y 7 a cada historia, y que más de la mitad de los de Emprendimiento sean chilenos.
7. **Publica:** commit solo de ese archivo, con el mensaje `insumos: AAAA-Wnn`, `git pull --rebase` y push a `main`.
8. **Si algo falló:** avísale a Cris. El director puede armar una pauta corta con lo que haya, y la edición diaria funciona sin pauta (ver `RUN-DIARIO.md`).

## Reglas

- Escribe solo en `pauta/insumos/`. **La pauta (`pauta/AAAA-Wnn.md`) la escribe el director (Claude)**, salvo los ajustes de mitad de semana que se hacen en el paso 1 de `RUN-DIARIO.md`.
- No toques `site/`, `gaceta/`, `redaccion/` ni los tests.
