Trabajas en Quod (IRPF 2026 en Catala 1.3.2), en el worktree en el que arrancas (repo `~/quod`, macOS; `/opt/homebrew/bin` en el `PATH`). No lances subagentes. Lee `AGENTS.md` y el ADR 004 §10 (`docs/ADR/004-dudas-planner-oleada-2a.md`).

**Tarea:** corregir el Coder de W2-CV-20 tras el recongelado del ADR 004 §10. La `catala-metadata` congelada de `ValenciaBusinessInvestmentDeduction` (en `docs/wave2_backlog/comunitat_valenciana.json` de `main`, huella `a7be7415…`) declara ahora `internal base_deduction content decimal` e `internal additional_deduction content decimal`.

1. Tu worktree está en la rama `review/W2-CV-20-coder`, creada desde `main`. Trae la entrega del Coder: `git merge --no-edit wave2/W2-CV-20/coder-r1` (si hay conflicto en el módulo `src/ccaa/2026/comunitat_valenciana/valencia_business_investment_deduction.catala_en.md`, quédate con la implementación del Coder pero con las dos declaraciones en `decimal` de `main`).
2. Cambia en el módulo los dos internos a `decimal`: cada sumando es `Decimal.min of (porcentaje × base en decimal), tope` (30 % con 6.600; 15 % con 15.000 solo si `additional_increment_conditions_met`, si no `0.0`), y el `output` es `$1.00 * (base_deduction + additional_deduction)`, una sola conversión a `money` (ADR 003 §3.d). Sin dos productos ni dos divisiones sobre `money`. No toques el texto legal.
3. Ajusta los tests del Coder (`src/ccaa/tests/test_valencia_business_investment_deduction.catala_en.md`) solo si alguno dependía del redondeo por sumando, recalculando a mano; el caso de control es 21.999,92 → 9.899,96.
4. Actualiza el cierre JSON del Coder (`docs/ticket_reports/W2-CV-20__coder.json`) con una entrada que cite ADR 004 §10.
5. Verifica: `QUOD_CLERK_SLOTS=4 python3 scripts/cross_check_wave2.py W2-CV-20 --coder-branch review/W2-CV-20-coder --oracle-branch wave2/W2-CV-20/oracle-r2 --base main --json` tiene que dar `ok: true` con `ocaml`, `python` y `c` en verde. El fichero del Oracle **no se toca**.
6. Commit en tu rama, sin push ni merge. Directorios temporales con `mktemp -d`. Una línea que empiece por `>` en un `.catala_en.md` es directiva de Catala.

Mensaje final: commit, resultado del cruce (pasados/total por backend y fichero).
