# Cierre del encargo del ADR 010: congelación de la 2C y carga fiscal total

- **Fecha:** 2026-12-12
- **Decisión:** `docs/ADR/010-reordenacion-carga-fiscal-total.md`
- **Puertas al cierre:**
  - `python3 scripts/check_repo.py`: OK (30 avisos heredados).
  - `python3 scripts/collect_reports.py --strict`: OK.
  - `scripts/fetch_norm.sh --verify`: OK, 32 normas.
  - `python3 -m unittest discover -s scripts/tests`: 723 OK.
  - `clerk typecheck` global: OK.
  - `clerk test` de `Capital_gains_rules` en `ocaml`, `python` y `c`: 70/70 en cada backend.
- **Agentes:** los subagentes fueron DeepSeek V4.1 Flash (Mistral Vibe): Planner de Sociedades,
  Planner del ISD, Oracle ciego y Auditor ciego de Bloque 0. El Coder de Bloque 0 y la integración
  los hizo el Opus integrador. El Auditor ciego aprobó B0-A y B0-B sin hallazgos bloqueantes.

## Parada de la 2C

| Qué | Estado |
| :--- | :--- |
| Scheduler | Parado con `SIGINT`: PID 998216 de la unidad `quod-wave2c-watch` (ADR 010 §1). |
| Ficheros de control | `_target/wave2c_scheduler.lock` sin titular. |
| Agentes en vuelo | Ninguno: 9 hilos interrumpidos y 18 `vibe-acp` del pool terminados. |
| Estado guardado | `_target/wave_2c_dev.json`: 91 `MERGED`, 50 `VERIFYING`, 66 `BLOCKED`, 51 `READY` y 7 `ESCALATED`. `_target/wave2c_status.json` lleva el bloque `congelada`. |
| Ramas y worktrees | Las ramas `wave-2c/*` (incluidas `wave-2c/navarra` y `wave-2c/bizkaia`) y los worktrees del pool se conservan. No se ha borrado ninguno. |
| `src/ccaa/2026/` | Sin ficheros nuevos de ninguna comunidad. |

## Bloques

| Bloque | Tickets | Archivos | Estado | Qué falta para pasar de `pendiente` a `auditado` |
| :--- | :--- | :--- | :--- | :--- |
| 0 · B0-A, simetría del art. 37.1.b) LIRPF | B0-A | `src/lirpf/2026/capital_gains_rules.catala_en.md` (salida `acquirer_acquisition_amount`), `src/lirpf/tests/test_capital_gains_rules_b0.catala_en.md` (Coder, 14 casos), `src/lirpf/tests/test_capital_gains_rules_b0_oracle.catala_en.md` (Oracle ciego, 23 casos de B0-A y B0-B), `docs/ticket_reports/B0-A__{coder,oracle}.json`, `docs/bloque0_backlog.json` (spec congelada, SHA `2427d19a…`) | `auditado`: Coder, Oracle ciego y Auditor ciego (`B0-A__auditor.json`, aprobado) cerrados; cruce ciego en verde en los 3 backends | Para `validado_aeat`, ≥2 casos del Manual Práctico AEAT con valores no admitidos. El encadenamiento con el `acquisition_amount` del adquirente es trabajo del puente de la Oleada 3. |
| 0 · B0-B, contrato del prorrateo | B0-B | Mismos ficheros más `docs/GLOSSARY.md` (campos de `CapitalGainOrLoss`) y `docs/ticket_reports/B0-B__{coder,oracle}.json` | `auditado` (Auditor ciego: aprobado) | Igual que B0-A. La lectura sistemática del párrafo cuarto (ADR 010 §4.2) queda como objeción documentada. |
| 1 · Sociedades (LIS 27/2014) | W4-IS-01 a W4-IS-08 (8 módulos `Lis_*`, arts. 10–18, 26, 29 + DT 44.ª y 40) | `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (`LIS_27_2014`, commit `c6bcc005`, SHA `6c1ea52f…`, 941.607 bytes), `docs/ADR/011-dudas-planner-sociedades.md`, `docs/wave4_backlog/sociedades.json` (`wave: 4`, metadata SHA `abd3ffc1…`, tipada con Catala 1.3.2), filas en `docs/COVERAGE.md` §Oleada 4B, `docs/glossary_proposals/W4-IS.md`, `docs/ticket_reports/W4-IS-*__planner.json` | `pendiente` (spec congelada, sin módulo) | Coder y Oracle ciego por ticket, cruce ciego, auditor y fuzzing, según `AGENTS.md` §2. Deudas de fuentes: RIS (RD 634/2015) y Código de Comercio no están en `legalize-es`; la LGT y el IPREM de 2026 tampoco están en `sources/`. Mientras falten, sus magnitudes son entradas del llamador. Además, decidir el nombre `taxable_base`, que colisiona con el glosario de la Oleada 1. |
| 2 · ISD, solo donaciones | W5-ISD-01 a 05 (estatal) y W5-ISD-GA-01 a 06 (Galicia) | `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (`ISD_29_1987`), `sources/aux/2026/BOE-A-2009-20375.md` (`LEY_22_2009_FINANCIACION_CCAA`), `docs/ADR/012-dudas-planner-isd-donaciones.md` (calificación de los arts. 618 y 619 CC y encadenamiento con los arts. 6.4, 33.3.c) y 36 LIRPF), `docs/wave5_backlog/isd_donaciones.json` (`wave: 5`, metadata SHA `28129507…`, tipada con los sub-scopes comentados como en los esqueletos de la 2), filas en `docs/COVERAGE.md` §Oleada 5B, `docs/glossary_proposals/W5-ISD.md`, `docs/ticket_reports/W5-ISD-*__planner.json` | `pendiente` (spec congelada, sin módulo) | Coder, Oracle, cruce, auditor y fuzzing por ticket. Deudas de fuentes, cuyos requisitos entran hoy como hechos acreditados: Ley 19/1991 (empresa familiar y Patrimonio Histórico), LGT (art. 25), Ley 2/2016 del suelo, Ley 11/2021 de tierra agraria y Ley 11/2007 gallega. |
| 3 · Carga total (`engine/`) | — | `engine/total_burden.py`, `engine/schema/total_burden_report.schema.json`, `scripts/tests/test_total_burden.py` (13 tests) | Contrato fijado, sin *solver* | Pasa a usarse cuando el puente de la Oleada 3 produzca los términos `catala` del IRPF con COVERAGE `validado_aeat`. `CATALA_AVAILABLE` se amplía con Sociedades e ISD solo cuando 4B y 5B cierren su Wave Gate. |

## Otros cambios

- `docs/PLAN.md`: nota de reordenación en §2, 2C marcada como congelada y 4B, 5B y la función
  objetivo enlazadas a sus artefactos. El texto histórico no se ha reescrito.
- `scripts/wire_wave2.py`: se quitan tres excepciones de interfaz que los recongelados R9 del
  ADR 009 dejaron sin hueco. Una se quitó en este encargo (W2-IB-11) y dos antes, en `ea0c04a2`.
  Esto es necesario para que la suite de tests esté en verde.
- Hallazgo del Auditor (media): `docs/bloque0_backlog.json` no lo valida ningún script, porque `check_boundaries.py` solo recorre `docs/WAVE*_BACKLOG.json`. Así pasaron los umbrales corrompidos de `7f7e90ad`, ya corregidos en `2f8be1e4`. Hay que ampliar el *glob* a los fragmentos de bloque y de las oleadas 4 y 5 antes de implementarlas.
- Colisión de numeración: la rama congelada `wave-2c/bizkaia` contiene su propio ADR 010 de dudas
  de Bizkaia, que se renumerará al integrarla (ADR 010 §1).
