# AGENTS.md — Reglas operativas de Quod

Este archivo rige el trabajo de todos los agentes en `quod` (`CLAUDE.md` es un enlace simbólico a este archivo).

## 1. Principios innegociables

1. **Nunca alterar el texto legal:** el texto en español incluido en `.catala_en.md` se copia literalmente desde `sources/`. Prohibido resumir o parafrasear el BOE.
2. **Prohibido ocultar conflictos:** las excepciones legales se modelan con `label` y `exception`. Prohibido usar condiciones negativas artificiales (`not condition_B`) para silenciar un `Conflict`.
3. **Cero duplicación de tipos base:** `money`, `decimal`, `date` y `duration` son nativos de Catala. Los tipos compartidos se definen únicamente en `src/core/fiscal_types.catala_en.md`.
4. **Vocabulario canónico obligatorio:** consultar `docs/GLOSSARY.md` antes de nombrar cualquier `scope`, campo o variable.
5. **Cero módulos huérfanos:** todo `.catala_en.md` en `src/` debe estar registrado en `clerk.toml` y en `docs/COVERAGE.md`.
6. **Aislamiento en paralelo:** cada tarea atómica corre en su propio `git worktree`; los pipelines compartidos se protegen con `flock`.

## 2. Flujo de trabajo en 4 roles

| Fase | Rol | Entrada | Salida | Regla de bloqueo |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Legal Planner** | `sources/` + `docs/GLOSSARY.md` | Spec de `scopes`, tipos, excepciones y nuevas entradas de glosario. | No escribe Catala. Si hay ambigüedad, exige `docs/ADR/`. |
| 2 | **Catala Coder** | Spec + texto literal BOE | `.catala_en.md` + tests de frontera (`src/lirpf/tests/`). | Pasa `clerk typecheck`, `clerk test` y `scripts/check_repo.py`. |
| 3 | **Blind Auditor** | Diff + `sources/` (sin historial del Coder) | Revisión literal, hacks anti-conflicto, redondeos y devengo. | Rechaza la PR ante divergencias o atajos prohibidos. |
| 4 | **Test & Oracle** | Backend Python + AEAT / Lean v1 | `tests/golden_aeat/` (casillas intermedias) y `tests/fuzzing/`. | 4 puntos de frontera por umbral (`0`, `u-0.01`, `u`, `u+0.01`). |

## 3. Definition of Done (`validado_aeat` en `docs/COVERAGE.md`)

- [ ] Texto literal verificado contra `sources/` y huella en `sources/MANIFEST.json`.
- [ ] `python3 scripts/check_repo.py` en verde.
- [ ] `clerk typecheck` y `clerk test` en verde (`ocaml`, `python`, `c`).
- [ ] Fronteras cubiertas (`0`, `u-0.01`, `u`, `u+0.01`) y cero `ConflictError` en fuzzing.
- [ ] Coincidencia al céntimo (casillas intermedias y final) contra ≥2 casos del Manual Práctico AEAT o Renta WEB Open.

## 4. Fuentes autorizadas
1. BOE consolidado (`legalize-es`, fijado en `sources/MANIFEST.json`).
2. Manual Práctico de Renta de la AEAT.
3. Consultas Vinculantes de la DGT (documentar en `docs/ADR/NNN-titulo.md`).
