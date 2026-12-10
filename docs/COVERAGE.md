# Matriz de cobertura normativa — LIRPF (Ley 35/2006, 2026)

Estados: `pendiente` | `en_curso` | `auditado` | `validado_aeat` | `no_computacional`

| Norma | Artículo | Descripción | Módulo Catala | Estado | Golden AEAT | Notas |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| LIRPF | Art. 4.2 y 4.3 | Ámbito de aplicación y regímenes forales | `src/core/fiscal_types.catala_en.md` | `en_curso` | 0 | Enumeraciones de territorio (ADR 001) |
| LIRPF | Art. 12 | Período impositivo y devengo (regla general) | `src/core/fiscal_types.catala_en.md` | `en_curso` | 0 | `TaxPeriod`: período = año natural y devengo 31-12 |
| LIRPF | Art. 13 | Período impositivo inferior al año natural | `src/core/fiscal_types.catala_en.md` | `en_curso` | 0 | `TaxPeriod`: excepción por fallecimiento |
| LIRPF | Art. 17 | Rendimientos íntegros del trabajo | — | `pendiente` | 0 | Fase 1 |
| LIRPF | Art. 19 | Rendimiento neto y gastos deducibles | — | `pendiente` | 0 | Fase 1 |
| LIRPF | Art. 20 | Reducción por rendimientos del trabajo | — | `pendiente` | 0 | Fase 1 |
| LIRPF | Art. 48 | Base imponible general | — | `pendiente` | 0 | Fase 1 |
| LIRPF | Art. 50 | Base liquidable general y del ahorro | — | `pendiente` | 0 | Fase 1 |
| LIRPF | Arts. 56–61 | Mínimo personal y familiar (W1-11) | `src/lirpf/2026/minimo_personal.catala_en.md` | `auditado` | 1 | Edad con `CompletedAge` a `accrual_date` (art. 61.3.ª); umbrales de edad según ADR 002 |
| LIRPF | Art. 61.3.ª | Circunstancias personales a la fecha de devengo | `src/core/fiscal_types.catala_en.md` | `en_curso` | 0 | `CompletedAge`; el resto del art. 61 corresponde a 1C |
| LIRPF | Art. 63 | Escala general del impuesto (estatal) | — | `pendiente` | 0 | Fase 1 |

## Oleada 1 — módulos esqueleto (tickets de `docs/WAVE1_BACKLOG.json`)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| B0-02 | `Fiscal_math` | `src/core/fiscal_math.catala_en.md` | `auditado` |
| W1-01 | `Exemptions_and_accrual` | `src/lirpf/2026/exemptions_and_accrual.catala_en.md` | `auditado` |
| W1-02 | `Employment_gross` | `src/lirpf/2026/employment_gross.catala_en.md` | `auditado` |
| W1-03 | `Employment_net` | `src/lirpf/2026/employment_net.catala_en.md` | `auditado` |
| W1-04 | `Real_estate_income` | `src/lirpf/2026/real_estate_income.catala_en.md` | `auditado` |
| W1-05 | `Movable_capital_income` | `src/lirpf/2026/movable_capital_income.catala_en.md` | `auditado` |
| W1-06 | `Business_direct_estimation` | `src/lirpf/2026/business_direct_estimation.catala_en.md` | `auditado` |
| W1-07 | `Business_objective_and_reductions` | `src/lirpf/2026/business_objective_and_reductions.catala_en.md` | `auditado` |
| W1-08 | `Capital_gains_rules` | `src/lirpf/2026/capital_gains_rules.catala_en.md` | `auditado` |
| W1-09 | `Capital_gains_exemptions` | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` | `auditado` |
| W1-10 | `Imputed_income` | `src/lirpf/2026/imputed_income.catala_en.md` | `auditado` |
| W1-12 | `Joint_filing` | `src/lirpf/2026/joint_filing.catala_en.md` | `auditado` |
| W1-13 | `Tax_bases_integration` | `src/lirpf/2026/tax_bases_integration.catala_en.md` | `pendiente` |
| W1-14 | `Tax_base_reductions` | `src/lirpf/2026/tax_base_reductions.catala_en.md` | `pendiente` |
| W1-15 | `State_gross_tax` | `src/lirpf/2026/state_gross_tax.catala_en.md` | `pendiente` |
| W1-16 | `State_deductions` | `src/lirpf/2026/state_deductions.catala_en.md` | `pendiente` |
| W1-17 | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` | `pendiente` |
| W1-18 | `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` | `pendiente` |
| W1-19 | `Beckham_regime` | `src/lirpf/2026/beckham_regime.catala_en.md` | `pendiente` |
| W1-20 | `Filing_obligation_and_modelo100` | `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md` | `pendiente` |

Nota (Wave Gate 1, 2026-12-10): `auditado` = texto literal verificado contra `sources/`, sin hacks anti-conflicto, 695/695 tests en ocaml/python/c. Pendiente para `validado_aeat`: golden tests de la AEAT (Wave Gate 3).
