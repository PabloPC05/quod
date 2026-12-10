# Matriz de cobertura normativa — LIRPF (Ley 35/2006, 2026)

Estados: `pendiente` | `en_curso` | `auditado` | `validado_aeat` | `no_computacional`

| Norma | Artículo | Descripción | Módulo Catala | Estado | Golden AEAT | Notas |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| LIRPF | Arts. 4.2 y 4.3 | Ámbito de aplicación y regímenes forales | `src/core/fiscal_types.catala_en.md` | `auditado` | 0 | Enumeraciones de territorio (ADR 001) |
| LIRPF | Arts. 12 y 13 | Período impositivo y devengo | `src/core/fiscal_types.catala_en.md` | `auditado` | 0 | `TaxPeriod` |
| LIRPF | Art. 61.3.ª | Circunstancias personales a la fecha de devengo | `src/core/fiscal_types.catala_en.md` | `auditado` | 1 | `CompletedAge` (ADR 002, validado con el cap. 14 ej. 3 de la AEAT) |
| LIRPF | Arts. 6, 7 y 14 | Rentas exentas e imputación temporal (W1-01) | `src/lirpf/2026/exemptions_and_accrual.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 17, 18, 42 y 43 | Rendimientos íntegros del trabajo (W1-02) | `src/lirpf/2026/employment_gross.catala_en.md` | `auditado` | 1 | Golden cap. 3 caso práctico |
| LIRPF | Arts. 19 y 20 | Rendimiento neto y reducción del trabajo (W1-03) | `src/lirpf/2026/employment_net.catala_en.md` | `auditado` | 1 | Golden cap. 3 caso práctico |
| LIRPF | Arts. 22–24 | Capital inmobiliario (W1-04) | `src/lirpf/2026/real_estate_income.catala_en.md` | `auditado` | 0 | Art. 24 en redacción 2026 (`pre2027/`) |
| LIRPF | Arts. 25 y 26 | Capital mobiliario (W1-05) | `src/lirpf/2026/movable_capital_income.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 27–30 | Estimación directa (W1-06) | `src/lirpf/2026/business_direct_estimation.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 31 y 32 | Estimación objetiva y reducciones (W1-07) | `src/lirpf/2026/business_objective_and_reductions.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 33–37 | Ganancias y pérdidas patrimoniales (W1-08) | `src/lirpf/2026/capital_gains_rules.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 38, 39 y DT 9.ª | Exenciones por reinversión (W1-09) | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 85–92 | Imputación de rentas y transparencia (W1-10) | `src/lirpf/2026/imputed_income.catala_en.md` | `auditado` | 0 | Art. 85 en redacción 2026 (`pre2027/`) |
| LIRPF | Arts. 56–61 | Mínimo personal y familiar (W1-11) | `src/lirpf/2026/minimo_personal.catala_en.md` | `auditado` | 2 | Golden cap. 14 ej. 3 y cap. 15 |
| LIRPF | Arts. 82–84 | Tributación conjunta (W1-12) | `src/lirpf/2026/joint_filing.catala_en.md` | `auditado` | 1 | Golden cap. 14 ej. 3 |
| LIRPF | Arts. 44–49 | Integración y compensación de rentas (W1-13) | `src/lirpf/2026/tax_bases_integration.catala_en.md` | `auditado` | 1 | Golden cap. 3 caso práctico |
| LIRPF | Arts. 50–55 | Base liquidable y reducciones (W1-14) | `src/lirpf/2026/tax_base_reductions.catala_en.md` | `auditado` | 2 | |
| LIRPF | Arts. 62–66 | Cuota íntegra estatal (W1-15) | `src/lirpf/2026/state_gross_tax.catala_en.md` | `auditado` | 1 | Golden cap. 15 |
| LIRPF | Arts. 67–70, DT 18.ª, DA 50.ª y 58.ª | Cuota líquida estatal (W1-16) | `src/lirpf/2026/state_deductions.catala_en.md` | `auditado` | 1 | |
| LIRPF | Arts. 80, 81 y 81 bis | Deducciones en cuota diferencial (W1-17) | `src/lirpf/2026/differential_deductions.catala_en.md` | `auditado` | 1 | Golden cap. 18 (art. 80.2) |
| LIRPF / RIRPF | Arts. 99–101 LIRPF; 74–112 RIRPF | Retenciones y Modelo 130 (W1-18) | `src/lirpf/2026/withholdings.catala_en.md` | `auditado` | 0 | Art. 101.11 y RIRPF 85/109/110 en redacción 2026 |
| LIRPF / RIRPF | Art. 93 LIRPF; 113–120 RIRPF | Régimen de impatriados (W1-19) | `src/lirpf/2026/beckham_regime.catala_en.md` | `auditado` | 0 | |
| LIRPF / RIRPF | Art. 96 LIRPF; 61 RIRPF; Modelo 100 | Obligación de declarar e integrador estatal (W1-20) | `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md` | `auditado` | 2 | |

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
| W1-13 | `Tax_bases_integration` | `src/lirpf/2026/tax_bases_integration.catala_en.md` | `auditado` |
| W1-14 | `Tax_base_reductions` | `src/lirpf/2026/tax_base_reductions.catala_en.md` | `auditado` |
| W1-15 | `State_gross_tax` | `src/lirpf/2026/state_gross_tax.catala_en.md` | `auditado` |
| W1-16 | `State_deductions` | `src/lirpf/2026/state_deductions.catala_en.md` | `auditado` |
| W1-17 | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` | `auditado` |
| W1-18 | `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` | `auditado` |
| W1-19 | `Beckham_regime` | `src/lirpf/2026/beckham_regime.catala_en.md` | `auditado` |
| W1-20 | `Filing_obligation_and_modelo100` | `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md` | `auditado` |

Nota (2026-12-10, tras la Fase II): `auditado` = texto literal verificado contra `sources/` por `scripts/check_legal_text.py`, sin hacks anti-conflicto, suite completa en ocaml/python/c. «Golden AEAT» cuenta los casos de `tests/golden_aeat/` que recorren el módulo. Para `validado_aeat` falta la Wave Gate 3 (≥15 golden, fuzzing y testing diferencial).
