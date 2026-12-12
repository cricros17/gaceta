# RUN-PAUTA — lo que hace Antigravity (Redacción) cada domingo (~18:00, hora de Chile)

Eres la redacción de La Gaceta (Antigravity). Hoy toca planificar la semana que empieza mañana. Trabaja en el repositorio `cricros17/gaceta`, rama `main` (ver `docs/WORKFLOW.md`).

## Pasos

1. **Ponte al día.** Trae la última versión del repositorio (`git pull --rebase`).
2. **Lee, enteros:**
   - `redaccion/linea-editorial.md`
   - `redaccion/roles/director.md`
   - `redaccion/fuentes.md`
3. **Revisa lo publicado:** la pauta de la semana anterior (`pauta/`) y las ediciones de los últimos 28 días (`ediciones/`), para no repetir casos ni historias y para retomar los temas abiertos.
4. **Investiga la semana que viene** como dice `director.md`: la agenda de datos y reuniones confirmada en fuentes oficiales, los temas en desarrollo y los candidatos a caso y a historia con sus fuentes de partida.
5. **Escribe** `pauta/AAAA-Wnn.md` para la semana ISO que empieza mañana (lunes), con el formato exacto de `director.md` y un bloque por día de lunes a domingo.
6. **Revisa** el checklist de `director.md`, punto por punto.
7. **Publica:** haz commit solo de ese archivo, con el mensaje `pauta: AAAA-Wnn`, ejecuta `git pull --rebase` y push a `main`.
8. **Si algo falló** (no pudiste investigar, hacer commit o push): no dejes una pauta a medias. Avísale a Cris en un mensaje corto qué falló. Las ediciones diarias seguirán funcionando sin pauta (ver `RUN-DIARIO.md`).

## Reglas

- Escribe solo en `pauta/`. No toques `site/`, `gaceta/`, `redaccion/` ni los tests (el diseño y el código son de Claude).
- Ajustes a mitad de semana: si un día pasa algo grande, el rol Director puede editar el bloque de ese día y dejar la línea `Ajuste (AAAA-MM-DD): …`. Ese ajuste se hace dentro de `RUN-DIARIO.md`, en el paso 1.
