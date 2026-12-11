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

## Oleada 2A — Galicia y Madrid (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-GA-01 | `Galicia_scale` | `src/ccaa/2026/galicia/galicia_scale.catala_en.md` | `auditado` |
| W2-GA-02 | `Galicia_minimum` | `src/ccaa/2026/galicia/galicia_minimum.catala_en.md` | `auditado` |
| W2-GA-03 | `Galicia_birth_deduction` | `src/ccaa/2026/galicia/galicia_birth_deduction.catala_en.md` | `auditado` |
| W2-GA-04 | `Galicia_family_deductions` | `src/ccaa/2026/galicia/galicia_family_deductions.catala_en.md` | `auditado` |
| W2-GA-05 | `Galicia_care_and_rent_deductions` | `src/ccaa/2026/galicia/galicia_care_and_rent_deductions.catala_en.md` | `auditado` |
| W2-GA-06 | `Galicia_assistance_and_internet_deductions` | `src/ccaa/2026/galicia/galicia_assistance_and_internet_deductions.catala_en.md` | `auditado` |
| W2-GA-07 | `Galicia_new_company_deductions` | `src/ccaa/2026/galicia/galicia_new_company_deductions.catala_en.md` | `auditado` |
| W2-GA-08 | `Galicia_market_and_project_deductions` | `src/ccaa/2026/galicia/galicia_market_and_project_deductions.catala_en.md` | `auditado` |
| W2-GA-09 | `Galicia_donations_and_agrarian_deductions` | `src/ccaa/2026/galicia/galicia_donations_and_agrarian_deductions.catala_en.md` | `auditado` |
| W2-GA-10 | `Galicia_energy_deductions` | `src/ccaa/2026/galicia/galicia_energy_deductions.catala_en.md` | `auditado` |
| W2-GA-11 | `Galicia_heritage_and_village_deductions` | `src/ccaa/2026/galicia/galicia_heritage_and_village_deductions.catala_en.md` | `auditado` |
| W2-GA-12 | `Galicia_empty_dwelling_deductions` | `src/ccaa/2026/galicia/galicia_empty_dwelling_deductions.catala_en.md` | `auditado` |
| W2-GA-13 | `Galicia_subsidy_deductions` | `src/ccaa/2026/galicia/galicia_subsidy_deductions.catala_en.md` | `auditado` |
| W2-GA-14 | `Galicia_school_materials_deduction` | `src/ccaa/2026/galicia/galicia_school_materials_deduction.catala_en.md` | `auditado` |
| W2-GA-15 | `Galicia_tax_liability` | `src/ccaa/2026/galicia/galicia_tax_liability.catala_en.md` | `auditado` |
| W2-M-01 | `Madrid_regional_gross_tax` | `src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md` | `auditado` |
| W2-M-02 | `Madrid_taxpayer_and_ascendants_minimum` | `src/ccaa/2026/madrid/madrid_taxpayer_and_ascendants_minimum.catala_en.md` | `auditado` |
| W2-M-03 | `Madrid_descendants_minimum` | `src/ccaa/2026/madrid/madrid_descendants_minimum.catala_en.md` | `auditado` |
| W2-M-04 | `Madrid_disability_minimum` | `src/ccaa/2026/madrid/madrid_disability_minimum.catala_en.md` | `auditado` |
| W2-M-05 | `Madrid_birth_and_adoption_deductions` | `src/ccaa/2026/madrid/madrid_birth_and_adoption_deductions.catala_en.md` | `auditado` |
| W2-M-06 | `Madrid_foster_care_deductions` | `src/ccaa/2026/madrid/madrid_foster_care_deductions.catala_en.md` | `auditado` |
| W2-M-07 | `Madrid_housing_lease_deductions` | `src/ccaa/2026/madrid/madrid_housing_lease_deductions.catala_en.md` | `auditado` |
| W2-M-08 | `Madrid_ascendants_and_selfemployment_deductions` | `src/ccaa/2026/madrid/madrid_ascendants_and_selfemployment_deductions.catala_en.md` | `auditado` |
| W2-M-09 | `Madrid_vacant_and_depopulation_housing_deductions` | `src/ccaa/2026/madrid/madrid_vacant_and_depopulation_housing_deductions.catala_en.md` | `auditado` |
| W2-M-10 | `Madrid_deferred_housing_deductions` | `src/ccaa/2026/madrid/madrid_deferred_housing_deductions.catala_en.md` | `auditado` |
| W2-M-11 | `Madrid_education_deductions` | `src/ccaa/2026/madrid/madrid_education_deductions.catala_en.md` | `auditado` |
| W2-M-12 | `Madrid_mortgage_interest_deductions` | `src/ccaa/2026/madrid/madrid_mortgage_interest_deductions.catala_en.md` | `auditado` |
| W2-M-13 | `Madrid_studies_deductions` | `src/ccaa/2026/madrid/madrid_studies_deductions.catala_en.md` | `auditado` |
| W2-M-14 | `Madrid_large_family_deductions` | `src/ccaa/2026/madrid/madrid_large_family_deductions.catala_en.md` | `auditado` |
| W2-M-15 | `Madrid_investment_deductions` | `src/ccaa/2026/madrid/madrid_investment_deductions.catala_en.md` | `auditado` |
| W2-M-16 | `Madrid_donations_deduction` | `src/ccaa/2026/madrid/madrid_donations_deduction.catala_en.md` | `auditado` |
| W2-M-17 | `Madrid_deduction_limits` | `src/ccaa/2026/madrid/madrid_deduction_limits.catala_en.md` | `auditado` |
| W2-M-18 | `Madrid_regional_settlement` | `src/ccaa/2026/madrid/madrid_regional_settlement.catala_en.md` | `auditado` |

## Oleada 2 — andalucia (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-AN-01 | `Andalucia_scale` | `src/ccaa/2026/andalucia/andalucia_scale.catala_en.md` | `pendiente` |
| W2-AN-02 | `Andalucia_minimum` | `src/ccaa/2026/andalucia/andalucia_minimum.catala_en.md` | `pendiente` |
| W2-AN-03 | `Andalucia_housing_deductions` | `src/ccaa/2026/andalucia/andalucia_housing_deductions.catala_en.md` | `pendiente` |
| W2-AN-04 | `Andalucia_birth_and_adoption_deductions` | `src/ccaa/2026/andalucia/andalucia_birth_and_adoption_deductions.catala_en.md` | `pendiente` |
| W2-AN-05 | `Andalucia_family_deductions` | `src/ccaa/2026/andalucia/andalucia_family_deductions.catala_en.md` | `pendiente` |
| W2-AN-06 | `Andalucia_education_deduction` | `src/ccaa/2026/andalucia/andalucia_education_deduction.catala_en.md` | `pendiente` |
| W2-AN-07 | `Andalucia_disability_deductions` | `src/ccaa/2026/andalucia/andalucia_disability_deductions.catala_en.md` | `pendiente` |
| W2-AN-08 | `Andalucia_care_deductions` | `src/ccaa/2026/andalucia/andalucia_care_deductions.catala_en.md` | `pendiente` |
| W2-AN-09 | `Andalucia_company_investment_deduction` | `src/ccaa/2026/andalucia/andalucia_company_investment_deduction.catala_en.md` | `pendiente` |
| W2-AN-10 | `Andalucia_legal_defence_and_donations_deductions` | `src/ccaa/2026/andalucia/andalucia_legal_defence_and_donations_deductions.catala_en.md` | `pendiente` |
| W2-AN-11 | `Andalucia_sport_veterinary_and_celiac_deductions` | `src/ccaa/2026/andalucia/andalucia_sport_veterinary_and_celiac_deductions.catala_en.md` | `pendiente` |
| W2-AN-12 | `Andalucia_tax_liability` | `src/ccaa/2026/andalucia/andalucia_tax_liability.catala_en.md` | `pendiente` |

## Oleada 2 — cataluna (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-CT-01 | `Catalonia_scale` | `src/ccaa/2026/cataluna/catalonia_scale.catala_en.md` | `pendiente` |
| W2-CT-02 | `Catalonia_minimum` | `src/ccaa/2026/cataluna/catalonia_minimum.catala_en.md` | `pendiente` |
| W2-CT-03 | `Catalonia_birth_and_foster_deductions` | `src/ccaa/2026/cataluna/catalonia_birth_and_foster_deductions.catala_en.md` | `pendiente` |
| W2-CT-04 | `Catalonia_widowhood_and_celiac_deductions` | `src/ccaa/2026/cataluna/catalonia_widowhood_and_celiac_deductions.catala_en.md` | `pendiente` |
| W2-CT-05 | `Catalonia_rent_deductions` | `src/ccaa/2026/cataluna/catalonia_rent_deductions.catala_en.md` | `pendiente` |
| W2-CT-06 | `Catalonia_housing_deductions` | `src/ccaa/2026/cataluna/catalonia_housing_deductions.catala_en.md` | `pendiente` |
| W2-CT-07 | `Catalonia_master_loan_and_multipayer_deductions` | `src/ccaa/2026/cataluna/catalonia_master_loan_and_multipayer_deductions.catala_en.md` | `pendiente` |
| W2-CT-08 | `Catalonia_language_and_research_donations_deductions` | `src/ccaa/2026/cataluna/catalonia_language_and_research_donations_deductions.catala_en.md` | `pendiente` |
| W2-CT-09 | `Catalonia_environment_and_forest_deductions` | `src/ccaa/2026/cataluna/catalonia_environment_and_forest_deductions.catala_en.md` | `pendiente` |
| W2-CT-10 | `Catalonia_angel_investor_deduction` | `src/ccaa/2026/cataluna/catalonia_angel_investor_deduction.catala_en.md` | `pendiente` |
| W2-CT-11 | `Catalonia_cooperative_deduction` | `src/ccaa/2026/cataluna/catalonia_cooperative_deduction.catala_en.md` | `pendiente` |
| W2-CT-12 | `Catalonia_thalidomide_deduction` | `src/ccaa/2026/cataluna/catalonia_thalidomide_deduction.catala_en.md` | `pendiente` |
| W2-CT-13 | `Catalonia_tax_liability` | `src/ccaa/2026/cataluna/catalonia_tax_liability.catala_en.md` | `pendiente` |

## Oleada 2 — comunitat_valenciana (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-CV-01 | `Valencia_scale` | `src/ccaa/2026/comunitat_valenciana/valencia_scale.catala_en.md` | `pendiente` |
| W2-CV-02 | `Valencia_minimum` | `src/ccaa/2026/comunitat_valenciana/valencia_minimum.catala_en.md` | `pendiente` |
| W2-CV-03 | `Valencia_deduction_limits` | `src/ccaa/2026/comunitat_valenciana/valencia_deduction_limits.catala_en.md` | `pendiente` |
| W2-CV-04 | `Valencia_birth_and_foster_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_birth_and_foster_deductions.catala_en.md` | `pendiente` |
| W2-CV-05 | `Valencia_family_structure_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_family_structure_deductions.catala_en.md` | `pendiente` |
| W2-CV-06 | `Valencia_childcare_and_reconciliation_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_childcare_and_reconciliation_deductions.catala_en.md` | `pendiente` |
| W2-CV-07 | `Valencia_disabled_and_ascendants_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_disabled_and_ascendants_deductions.catala_en.md` | `pendiente` |
| W2-CV-08 | `Valencia_household_employee_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_household_employee_deduction.catala_en.md` | `pendiente` |
| W2-CV-09 | `Valencia_rental_income_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_rental_income_deduction.catala_en.md` | `pendiente` |
| W2-CV-10 | `Valencia_home_acquisition_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_acquisition_deductions.catala_en.md` | `pendiente` |
| W2-CV-11 | `Valencia_home_lease_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_lease_deductions.catala_en.md` | `pendiente` |
| W2-CV-12 | `Valencia_energy_installation_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_energy_installation_deduction.catala_en.md` | `pendiente` |
| W2-CV-13 | `Valencia_ecological_and_heritage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_ecological_and_heritage_donations.catala_en.md` | `pendiente` |
| W2-CV-14 | `Valencia_cultural_patronage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_patronage_donations.catala_en.md` | `pendiente` |
| W2-CV-15 | `Valencia_housing_loan_cost_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_housing_loan_cost_deduction.catala_en.md` | `pendiente` |
| W2-CV-16 | `Valencia_school_materials_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_school_materials_deduction.catala_en.md` | `pendiente` |
| W2-CV-17 | `Valencia_home_works_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_home_works_deduction.catala_en.md` | `pendiente` |
| W2-CV-18 | `Valencia_cultural_and_music_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_and_music_deductions.catala_en.md` | `pendiente` |
| W2-CV-19 | `Valencia_electric_vehicle_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_electric_vehicle_deduction.catala_en.md` | `pendiente` |
| W2-CV-20 | `Valencia_business_investment_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_business_investment_deduction.catala_en.md` | `pendiente` |
| W2-CV-21 | `Valencia_depopulation_residence_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_depopulation_residence_deduction.catala_en.md` | `pendiente` |
| W2-CV-22 | `Valencia_health_and_sport_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_health_and_sport_deductions.catala_en.md` | `pendiente` |
| W2-CV-23 | `Valencia_fertility_treatment_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_fertility_treatment_deduction.catala_en.md` | `pendiente` |
| W2-CV-24 | `Valencia_tax_liability` | `src/ccaa/2026/comunitat_valenciana/valencia_tax_liability.catala_en.md` | `pendiente` |
