# PLAN.md — Hoja de ruta de Quod

## Fase 0 — Infraestructura y guardarraíles (actual)
- [x] Estructura del repo, `clerk.toml`, `AGENTS.md` (`CLAUDE.md`) y `docs/GLOSSARY.md`.
- [x] `scripts/check_repo.py` (cero huérfanos, cero declaraciones duplicadas).
- [x] Primer corte vertical: Art. 57 LIRPF (`Minimo_personal`) + tests de frontera.
- [ ] Instalar Catala 1.x en la `dev-machine` y validar `clerk typecheck && clerk test && clerk build`.
- [ ] Fijar commit de `legalize-es` en `sources/MANIFEST.json` para LIRPF 35/2006 (2026).

## Fase 1 — Corte vertical IRPF estatal (individual, rendimientos del trabajo)
- [ ] Arts. 17–20: Rendimientos del trabajo (íntegros, gastos deducibles, reducción art. 20).
- [ ] Art. 57: Mínimo del contribuyente (validar contra AEAT + devengo/fallecimiento).
- [ ] Arts. 48, 50, 63: Base imponible/liquidable general y escala general estatal.
- [ ] ≥5 *golden tests* completos de Renta WEB Open / Manual Práctico AEAT.
- [ ] Fuzzing `Hypothesis` (≥5.000 perfiles sin `ConflictError`) + testing diferencial vs. `lean-ley-espanola`.

## Fase 2 — Capa autonómica y excepciones cruzadas
- [ ] Arquitectura extensible estatal + autonómica sin duplicación.
- [ ] Comunidad piloto (Madrid o Galicia): escala, mínimos y deducciones clave.

## Fase 3 — Motor de optimización (`engine/`)
- [ ] Comparador automático tributación individual vs. conjunta.
- [ ] Optimizador continuo de aportaciones a planes de pensiones y retribución flexible.
- [ ] Generador de informe de trazabilidad (casilla -> importe -> artículo BOE).
