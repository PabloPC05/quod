# Índice de símbolos Catala — Quod

Generado por `scripts/generate_symbol_index.py` a partir de los módulos de `src/`.
**No editar a mano:** regenerar con `python3 scripts/generate_symbol_index.py` y
verificar en CI con `python3 scripts/generate_symbol_index.py --check`.

Orden determinista: módulos por ruta, símbolos por clase y nombre, campos por nombre;
las variantes de cada enumeración conservan el orden de declaración (es el que fija el
valor de cada constructor en Catala). Los directorios `tests/` quedan excluidos.

| Magnitud | Total |
| :--- | ---: |
| Módulos | 551 |
| Scopes | 1201 |
| Estructuras | 117 |
| Enumeraciones | 141 |
| Variantes de enumeración | 655 |
| Campos (`input`/`internal`/`output`/sub-`scope`/`data`) | 11728 |

## 1. Resumen por módulo

| Módulo | Archivo | Scopes | Estructuras | Enumeraciones | Dependencias (`> Using`) |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `Galicia_minimum_2022` | `src/ccaa/2022/galicia/galicia_minimum_2022.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Galicia_scale_2022` | `src/ccaa/2022/galicia/galicia_scale_2022.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Madrid_minimum_2022` | `src/ccaa/2022/madrid/madrid_minimum_2022.catala_en.md` | 4 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Madrid_scale_2022` | `src/ccaa/2022/madrid/madrid_scale_2022.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Andalucia_minimum_2023` | `src/ccaa/2023/andalucia/andalucia_minimum_2023.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Andalucia_scale_2023` | `src/ccaa/2023/andalucia/andalucia_scale_2023.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Valencia_minimum_2023` | `src/ccaa/2023/comunitat_valenciana/valencia_minimum_2023.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Valencia_scale_2023` | `src/ccaa/2023/comunitat_valenciana/valencia_scale_2023.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Galicia_minimum_2023` | `src/ccaa/2023/galicia/galicia_minimum_2023.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Galicia_scale_2023` | `src/ccaa/2023/galicia/galicia_scale_2023.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Madrid_minimum_2023` | `src/ccaa/2023/madrid/madrid_minimum_2023.catala_en.md` | 4 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Madrid_scale_2023` | `src/ccaa/2023/madrid/madrid_scale_2023.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Andalucia_minimum_2024` | `src/ccaa/2024/andalucia/andalucia_minimum_2024.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Andalucia_scale_2024` | `src/ccaa/2024/andalucia/andalucia_scale_2024.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Catalonia_minimum_2024` | `src/ccaa/2024/cataluna/catalonia_minimum_2024.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Catalonia_scale_2024` | `src/ccaa/2024/cataluna/catalonia_scale_2024.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Valencia_minimum_2024` | `src/ccaa/2024/comunitat_valenciana/valencia_minimum_2024.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Valencia_scale_2024` | `src/ccaa/2024/comunitat_valenciana/valencia_scale_2024.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Galicia_minimum_2024` | `src/ccaa/2024/galicia/galicia_minimum_2024.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Galicia_scale_2024` | `src/ccaa/2024/galicia/galicia_scale_2024.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Madrid_minimum_2024` | `src/ccaa/2024/madrid/madrid_minimum_2024.catala_en.md` | 4 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Madrid_scale_2024` | `src/ccaa/2024/madrid/madrid_scale_2024.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Andalucia_minimum_2025` | `src/ccaa/2025/andalucia/andalucia_minimum_2025.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Andalucia_scale_2025` | `src/ccaa/2025/andalucia/andalucia_scale_2025.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Catalonia_minimum_2025` | `src/ccaa/2025/cataluna/catalonia_minimum_2025.catala_en.md` | 1 | 0 | 0 | — |
| `Catalonia_scale_2025` | `src/ccaa/2025/cataluna/catalonia_scale_2025.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Valencia_minimum_2025` | `src/ccaa/2025/comunitat_valenciana/valencia_minimum_2025.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Valencia_scale_2025` | `src/ccaa/2025/comunitat_valenciana/valencia_scale_2025.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Galicia_minimum_2025` | `src/ccaa/2025/galicia/galicia_minimum_2025.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Galicia_scale_2025` | `src/ccaa/2025/galicia/galicia_scale_2025.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Galicia_tax_liability_2025` | `src/ccaa/2025/galicia/galicia_tax_liability_2025.catala_en.md` | 1 | 0 | 0 | `Fiscal_math`, `Galicia_scale_2025` |
| `Madrid_minimum_2025` | `src/ccaa/2025/madrid/madrid_minimum_2025.catala_en.md` | 4 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Madrid_regional_settlement_2025` | `src/ccaa/2025/madrid/madrid_regional_settlement_2025.catala_en.md` | 1 | 0 | 0 | `Fiscal_math`, `Madrid_scale_2025` |
| `Madrid_scale_2025` | `src/ccaa/2025/madrid/madrid_scale_2025.catala_en.md` | 1 | 0 | 0 | `Fiscal_math` |
| `Alava_age_deduction` | `src/ccaa/2026/alava/alava_age_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Alava_employment_income` | `src/ccaa/2026/alava/alava_employment_income.catala_en.md` | 2 | 3 | 1 | — |
| `Alava_employment_net` | `src/ccaa/2026/alava/alava_employment_net.catala_en.md` | 1 | 0 | 0 | — |
| `Alava_employment_pay` | `src/ccaa/2026/alava/alava_employment_pay.catala_en.md` | 2 | 1 | 0 | — |
| `Alava_family_deductions` | `src/ccaa/2026/alava/alava_family_deductions.catala_en.md` | 3 | 2 | 1 | `Fiscal_types` |
| `Alava_gross_tax` | `src/ccaa/2026/alava/alava_gross_tax.catala_en.md` | 1 | 0 | 0 | — |
| `Alava_income_integration` | `src/ccaa/2026/alava/alava_income_integration.catala_en.md` | 1 | 0 | 0 | — |
| `Alava_listed_securities` | `src/ccaa/2026/alava/alava_listed_securities.catala_en.md` | 1 | 0 | 0 | — |
| `Alava_scale` | `src/ccaa/2026/alava/alava_scale.catala_en.md` | 2 | 0 | 0 | `Fiscal_math` |
| `Alava_settlement` | `src/ccaa/2026/alava/alava_settlement.catala_en.md` | 2 | 1 | 0 | — |
| `Alava_social_security_reductions` | `src/ccaa/2026/alava/alava_social_security_reductions.catala_en.md` | 1 | 1 | 0 | — |
| `Alava_taxable_base` | `src/ccaa/2026/alava/alava_taxable_base.catala_en.md` | 1 | 0 | 0 | — |
| `Andalucia_birth_and_adoption_deductions` | `src/ccaa/2026/andalucia/andalucia_birth_and_adoption_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Andalucia_care_deductions` | `src/ccaa/2026/andalucia/andalucia_care_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Andalucia_company_investment_deduction` | `src/ccaa/2026/andalucia/andalucia_company_investment_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Andalucia_disability_deductions` | `src/ccaa/2026/andalucia/andalucia_disability_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Andalucia_education_deduction` | `src/ccaa/2026/andalucia/andalucia_education_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Andalucia_family_deductions` | `src/ccaa/2026/andalucia/andalucia_family_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Andalucia_housing_deductions` | `src/ccaa/2026/andalucia/andalucia_housing_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Andalucia_legal_defence_and_donations_deductions` | `src/ccaa/2026/andalucia/andalucia_legal_defence_and_donations_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Andalucia_minimum` | `src/ccaa/2026/andalucia/andalucia_minimum.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Andalucia_scale` | `src/ccaa/2026/andalucia/andalucia_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Andalucia_sport_veterinary_and_celiac_deductions` | `src/ccaa/2026/andalucia/andalucia_sport_veterinary_and_celiac_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Andalucia_tax_liability` | `src/ccaa/2026/andalucia/andalucia_tax_liability.catala_en.md` | 1 | 0 | 0 | `Andalucia_scale`, `Fiscal_types` |
| `Aragon_adoption_and_first_child_deductions` | `src/ccaa/2026/aragon/aragon_adoption_and_first_child_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Aragon_birth_and_disability_deductions` | `src/ccaa/2026/aragon/aragon_birth_and_disability_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Aragon_childcare_deduction` | `src/ccaa/2026/aragon/aragon_childcare_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Aragon_dependent_care_deduction` | `src/ccaa/2026/aragon/aragon_dependent_care_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Aragon_depopulation_residence_deduction` | `src/ccaa/2026/aragon/aragon_depopulation_residence_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Aragon_ecological_and_research_donations_deduction` | `src/ccaa/2026/aragon/aragon_ecological_and_research_donations_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Aragon_investment_deductions` | `src/ccaa/2026/aragon/aragon_investment_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Aragon_rent_deductions` | `src/ccaa/2026/aragon/aragon_rent_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Aragon_rural_housing_deductions` | `src/ccaa/2026/aragon/aragon_rural_housing_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Aragon_scale` | `src/ccaa/2026/aragon/aragon_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Aragon_school_materials_deduction` | `src/ccaa/2026/aragon/aragon_school_materials_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Aragon_senior_and_transport_deductions` | `src/ccaa/2026/aragon/aragon_senior_and_transport_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Aragon_support_classes_and_autonomy_training_deductions` | `src/ccaa/2026/aragon/aragon_support_classes_and_autonomy_training_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Aragon_tax_liability` | `src/ccaa/2026/aragon/aragon_tax_liability.catala_en.md` | 1 | 0 | 0 | `Aragon_scale`, `Fiscal_types` |
| `Asturias_birth_and_adoption_deductions` | `src/ccaa/2026/asturias/asturias_birth_and_adoption_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Asturias_childcare_deductions` | `src/ccaa/2026/asturias/asturias_childcare_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Asturias_company_investment_deduction` | `src/ccaa/2026/asturias/asturias_company_investment_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Asturias_descendants_minimum` | `src/ccaa/2026/asturias/asturias_descendants_minimum.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Asturias_disability_minimum` | `src/ccaa/2026/asturias/asturias_disability_minimum.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Asturias_emancipation_and_vital_expenses_deductions` | `src/ccaa/2026/asturias/asturias_emancipation_and_vital_expenses_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Asturias_family_deductions` | `src/ccaa/2026/asturias/asturias_family_deductions.catala_en.md` | 2 | 0 | 1 | `Fiscal_types` |
| `Asturias_forest_certification_deduction` | `src/ccaa/2026/asturias/asturias_forest_certification_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Asturias_foster_care_deductions` | `src/ccaa/2026/asturias/asturias_foster_care_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Asturias_home_acquisition_deductions` | `src/ccaa/2026/asturias/asturias_home_acquisition_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Asturias_housing_and_vehicle_deductions` | `src/ccaa/2026/asturias/asturias_housing_and_vehicle_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Asturias_qualification_and_relocation_deductions` | `src/ccaa/2026/asturias/asturias_qualification_and_relocation_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Asturias_rent_deductions` | `src/ccaa/2026/asturias/asturias_rent_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Asturias_scale` | `src/ccaa/2026/asturias/asturias_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Asturias_school_materials_deduction` | `src/ccaa/2026/asturias/asturias_school_materials_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Asturias_selfemployment_and_transport_deductions` | `src/ccaa/2026/asturias/asturias_selfemployment_and_transport_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Asturias_subsidy_and_celiac_deductions` | `src/ccaa/2026/asturias/asturias_subsidy_and_celiac_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Asturias_tax_liability` | `src/ccaa/2026/asturias/asturias_tax_liability.catala_en.md` | 1 | 0 | 0 | `Asturias_scale`, `Fiscal_types` |
| `Asturias_taxpayer_and_ascendants_minimum` | `src/ccaa/2026/asturias/asturias_taxpayer_and_ascendants_minimum.catala_en.md` | 2 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Asturias_work_accident_descendants_deduction` | `src/ccaa/2026/asturias/asturias_work_accident_descendants_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_age_deduction` | `src/ccaa/2026/bizkaia/bizkaia_age_deduction.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_ascendants_and_disability_deduction` | `src/ccaa/2026/bizkaia/bizkaia_ascendants_and_disability_deduction.catala_en.md` | 2 | 2 | 2 | `Fiscal_types` |
| `Bizkaia_benefit_in_kind` | `src/ccaa/2026/bizkaia/bizkaia_benefit_in_kind.catala_en.md` | 2 | 0 | 1 | `Fiscal_types` |
| `Bizkaia_business_direct_estimation` | `src/ccaa/2026/bizkaia/bizkaia_business_direct_estimation.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_business_income` | `src/ccaa/2026/bizkaia/bizkaia_business_income.catala_en.md` | 2 | 1 | 1 | `Fiscal_types` |
| `Bizkaia_business_investment_deductions` | `src/ccaa/2026/bizkaia/bizkaia_business_investment_deductions.catala_en.md` | 3 | 1 | 0 | `Fiscal_types` |
| `Bizkaia_capital_gains` | `src/ccaa/2026/bizkaia/bizkaia_capital_gains.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_capital_gains_exemptions` | `src/ccaa/2026/bizkaia/bizkaia_capital_gains_exemptions.catala_en.md` | 1 | 0 | 1 | `Fiscal_types` |
| `Bizkaia_care_deductions` | `src/ccaa/2026/bizkaia/bizkaia_care_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_deduction_carryforward` | `src/ccaa/2026/bizkaia/bizkaia_deduction_carryforward.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_descendants_deduction` | `src/ccaa/2026/bizkaia/bizkaia_descendants_deduction.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Bizkaia_double_taxation_and_dues_deductions` | `src/ccaa/2026/bizkaia/bizkaia_double_taxation_and_dues_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_employment_income` | `src/ccaa/2026/bizkaia/bizkaia_employment_income.catala_en.md` | 1 | 1 | 1 | `Fiscal_types` |
| `Bizkaia_employment_net` | `src/ccaa/2026/bizkaia/bizkaia_employment_net.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_energy_and_vehicle_deductions` | `src/ccaa/2026/bizkaia/bizkaia_energy_and_vehicle_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_exempt_income` | `src/ccaa/2026/bizkaia/bizkaia_exempt_income.catala_en.md` | 1 | 1 | 1 | `Fiscal_types` |
| `Bizkaia_family_unit` | `src/ccaa/2026/bizkaia/bizkaia_family_unit.catala_en.md` | 2 | 0 | 1 | `Fiscal_types` |
| `Bizkaia_housing_deductions` | `src/ccaa/2026/bizkaia/bizkaia_housing_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_income_integration` | `src/ccaa/2026/bizkaia/bizkaia_income_integration.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_protected_assets_and_rent_deductions` | `src/ccaa/2026/bizkaia/bizkaia_protected_assets_and_rent_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_real_estate_income` | `src/ccaa/2026/bizkaia/bizkaia_real_estate_income.catala_en.md` | 1 | 1 | 1 | `Fiscal_types` |
| `Bizkaia_residence` | `src/ccaa/2026/bizkaia/bizkaia_residence.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_savings_capital_income` | `src/ccaa/2026/bizkaia/bizkaia_savings_capital_income.catala_en.md` | 1 | 1 | 1 | `Fiscal_types` |
| `Bizkaia_scale` | `src/ccaa/2026/bizkaia/bizkaia_scale.catala_en.md` | 3 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Bizkaia_settlement` | `src/ccaa/2026/bizkaia/bizkaia_settlement.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_social_security_deductions` | `src/ccaa/2026/bizkaia/bizkaia_social_security_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_social_security_reductions` | `src/ccaa/2026/bizkaia/bizkaia_social_security_reductions.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_tax_liability` | `src/ccaa/2026/bizkaia/bizkaia_tax_liability.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Bizkaia_taxable_base` | `src/ccaa/2026/bizkaia/bizkaia_taxable_base.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Canarias_birth_and_large_family_deductions` | `src/ccaa/2026/canarias/canarias_birth_and_large_family_deductions.catala_en.md` | 2 | 1 | 1 | `Fiscal_types` |
| `Canarias_built_heritage_and_home_investment_deductions` | `src/ccaa/2026/canarias/canarias_built_heritage_and_home_investment_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Canarias_company_investment_deduction` | `src/ccaa/2026/canarias/canarias_company_investment_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Canarias_cultural_and_nonprofit_donations` | `src/ccaa/2026/canarias/canarias_cultural_and_nonprofit_donations.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Canarias_deduction_limits` | `src/ccaa/2026/canarias/canarias_deduction_limits.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Canarias_ecological_and_heritage_donations` | `src/ccaa/2026/canarias/canarias_ecological_and_heritage_donations.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Canarias_foster_care_and_childcare_deductions` | `src/ccaa/2026/canarias/canarias_foster_care_and_childcare_deductions.catala_en.md` | 2 | 2 | 0 | `Fiscal_types` |
| `Canarias_health_and_care_deductions` | `src/ccaa/2026/canarias/canarias_health_and_care_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Canarias_home_works_deductions` | `src/ccaa/2026/canarias/canarias_home_works_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Canarias_landlord_expense_deductions` | `src/ccaa/2026/canarias/canarias_landlord_expense_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Canarias_minimum` | `src/ccaa/2026/canarias/canarias_minimum.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Canarias_personal_circumstances_deductions` | `src/ccaa/2026/canarias/canarias_personal_circumstances_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Canarias_primary_residence_rent_deductions` | `src/ccaa/2026/canarias/canarias_primary_residence_rent_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Canarias_relocation_and_unemployment_deductions` | `src/ccaa/2026/canarias/canarias_relocation_and_unemployment_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Canarias_rental_market_placement_deduction` | `src/ccaa/2026/canarias/canarias_rental_market_placement_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Canarias_scale` | `src/ccaa/2026/canarias/canarias_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Canarias_study_expense_deductions` | `src/ccaa/2026/canarias/canarias_study_expense_deductions.catala_en.md` | 2 | 2 | 0 | `Fiscal_types` |
| `Canarias_tax_liability` | `src/ccaa/2026/canarias/canarias_tax_liability.catala_en.md` | 1 | 0 | 0 | `Canarias_deduction_limits`, `Canarias_home_works_deductions`, `Canarias_scale`, `Fiscal_types` |
| `Cantabria_childcare_deductions` | `src/ccaa/2026/cantabria/cantabria_childcare_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Cantabria_depopulation_relocation_deductions` | `src/ccaa/2026/cantabria/cantabria_depopulation_relocation_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Cantabria_depopulation_residence_deduction` | `src/ccaa/2026/cantabria/cantabria_depopulation_residence_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Cantabria_donations_deduction` | `src/ccaa/2026/cantabria/cantabria_donations_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Cantabria_education_deduction` | `src/ccaa/2026/cantabria/cantabria_education_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Cantabria_family_care_and_birth_deductions` | `src/ccaa/2026/cantabria/cantabria_family_care_and_birth_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Cantabria_foster_and_single_parent_deductions` | `src/ccaa/2026/cantabria/cantabria_foster_and_single_parent_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Cantabria_health_expense_deductions` | `src/ccaa/2026/cantabria/cantabria_health_expense_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Cantabria_home_improvement_deduction` | `src/ccaa/2026/cantabria/cantabria_home_improvement_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Cantabria_household_employee_deduction` | `src/ccaa/2026/cantabria/cantabria_household_employee_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Cantabria_investment_deductions` | `src/ccaa/2026/cantabria/cantabria_investment_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Cantabria_new_residents_deductions` | `src/ccaa/2026/cantabria/cantabria_new_residents_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Cantabria_rent_deductions` | `src/ccaa/2026/cantabria/cantabria_rent_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Cantabria_scale` | `src/ccaa/2026/cantabria/cantabria_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Cantabria_sport_and_environment_deductions` | `src/ccaa/2026/cantabria/cantabria_sport_and_environment_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Cantabria_tax_liability` | `src/ccaa/2026/cantabria/cantabria_tax_liability.catala_en.md` | 1 | 0 | 0 | `Cantabria_scale`, `Fiscal_types` |
| `Cantabria_vacant_dwelling_deduction` | `src/ccaa/2026/cantabria/cantabria_vacant_dwelling_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Cantabria_young_home_acquisition_deduction` | `src/ccaa/2026/cantabria/cantabria_young_home_acquisition_deduction.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_assistance_dog_deduction` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_assistance_dog_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_birth_and_family_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_birth_and_family_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_disability_and_elderly_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_disability_and_elderly_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_donations_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_donations_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_education_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_education_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_family_rent_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_family_rent_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_foster_care_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_foster_care_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_housing_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_housing_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_investment_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_investment_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_relocation_deduction` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_relocation_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_rent_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_rent_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_rural_residence_deduction` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_rural_residence_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `CastileLaMancha_scale` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `CastileLaMancha_tax_liability` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_tax_liability.catala_en.md` | 1 | 0 | 0 | `CastileLaMancha_scale`, `Fiscal_types` |
| `CastileAndLeon_birth_and_adoption_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_birth_and_adoption_deductions.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `CastileAndLeon_childcare_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_childcare_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `CastileAndLeon_disability_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_disability_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `CastileAndLeon_donations_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_donations_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `CastileAndLeon_electric_vehicle_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_electric_vehicle_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `CastileAndLeon_entrepreneurship_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_entrepreneurship_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `CastileAndLeon_heritage_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_heritage_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `CastileAndLeon_household_employee_contributions_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_household_employee_contributions_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `CastileAndLeon_housing_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_housing_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `CastileAndLeon_large_family_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_large_family_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `CastileAndLeon_minimum` | `src/ccaa/2026/castilla_y_leon/castileandleon_minimum.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `CastileAndLeon_multiple_birth_and_adoption_expenses_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_multiple_birth_and_adoption_expenses_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `CastileAndLeon_scale` | `src/ccaa/2026/castilla_y_leon/castileandleon_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `CastileAndLeon_tax_liability` | `src/ccaa/2026/castilla_y_leon/castileandleon_tax_liability.catala_en.md` | 1 | 0 | 0 | `CastileAndLeon_scale`, `Fiscal_types` |
| `CastileAndLeon_young_tenant_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_young_tenant_deductions.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Catalonia_angel_investor_deduction` | `src/ccaa/2026/cataluna/catalonia_angel_investor_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Catalonia_birth_and_foster_deductions` | `src/ccaa/2026/cataluna/catalonia_birth_and_foster_deductions.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Catalonia_cooperative_deduction` | `src/ccaa/2026/cataluna/catalonia_cooperative_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Catalonia_environment_and_forest_deductions` | `src/ccaa/2026/cataluna/catalonia_environment_and_forest_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Catalonia_housing_deductions` | `src/ccaa/2026/cataluna/catalonia_housing_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Catalonia_language_and_research_donations_deductions` | `src/ccaa/2026/cataluna/catalonia_language_and_research_donations_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Catalonia_master_loan_and_multipayer_deductions` | `src/ccaa/2026/cataluna/catalonia_master_loan_and_multipayer_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Catalonia_minimum` | `src/ccaa/2026/cataluna/catalonia_minimum.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Catalonia_rent_deductions` | `src/ccaa/2026/cataluna/catalonia_rent_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Catalonia_scale` | `src/ccaa/2026/cataluna/catalonia_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Catalonia_tax_liability` | `src/ccaa/2026/cataluna/catalonia_tax_liability.catala_en.md` | 1 | 0 | 0 | `Catalonia_scale`, `Fiscal_types` |
| `Catalonia_thalidomide_deduction` | `src/ccaa/2026/cataluna/catalonia_thalidomide_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Catalonia_widowhood_and_celiac_deductions` | `src/ccaa/2026/cataluna/catalonia_widowhood_and_celiac_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Valencia_birth_and_foster_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_birth_and_foster_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Valencia_business_investment_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_business_investment_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Valencia_childcare_and_reconciliation_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_childcare_and_reconciliation_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Valencia_cultural_and_music_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_and_music_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Valencia_cultural_patronage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_patronage_donations.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Valencia_deduction_limits` | `src/ccaa/2026/comunitat_valenciana/valencia_deduction_limits.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Valencia_depopulation_residence_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_depopulation_residence_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Valencia_disabled_and_ascendants_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_disabled_and_ascendants_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Valencia_ecological_and_heritage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_ecological_and_heritage_donations.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Valencia_electric_vehicle_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_electric_vehicle_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Valencia_energy_installation_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_energy_installation_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Valencia_family_structure_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_family_structure_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Valencia_fertility_treatment_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_fertility_treatment_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Valencia_health_and_sport_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_health_and_sport_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Valencia_home_acquisition_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_acquisition_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Valencia_home_lease_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_lease_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Valencia_home_works_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_home_works_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Valencia_household_employee_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_household_employee_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Valencia_housing_loan_cost_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_housing_loan_cost_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Valencia_minimum` | `src/ccaa/2026/comunitat_valenciana/valencia_minimum.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Valencia_rental_income_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_rental_income_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Valencia_scale` | `src/ccaa/2026/comunitat_valenciana/valencia_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Valencia_school_materials_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_school_materials_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Valencia_tax_liability` | `src/ccaa/2026/comunitat_valenciana/valencia_tax_liability.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Extremadura_als_deductions` | `src/ccaa/2026/extremadura/extremadura_als_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Extremadura_birth_and_foster_deductions` | `src/ccaa/2026/extremadura/extremadura_birth_and_foster_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Extremadura_business_investment_deduction` | `src/ccaa/2026/extremadura/extremadura_business_investment_deduction.catala_en.md` | 1 | 0 | 0 | — |
| `Extremadura_care_deductions` | `src/ccaa/2026/extremadura/extremadura_care_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Extremadura_deduction_limits` | `src/ccaa/2026/extremadura/extremadura_deduction_limits.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Extremadura_employment_and_widowhood_deductions` | `src/ccaa/2026/extremadura/extremadura_employment_and_widowhood_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Extremadura_patronage_donations_deduction` | `src/ccaa/2026/extremadura/extremadura_patronage_donations_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Extremadura_primary_housing_deductions` | `src/ccaa/2026/extremadura/extremadura_primary_housing_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Extremadura_relocation_deduction` | `src/ccaa/2026/extremadura/extremadura_relocation_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Extremadura_rural_housing_deductions` | `src/ccaa/2026/extremadura/extremadura_rural_housing_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Extremadura_scale` | `src/ccaa/2026/extremadura/extremadura_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Extremadura_school_materials_deduction` | `src/ccaa/2026/extremadura/extremadura_school_materials_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Extremadura_small_municipality_deduction` | `src/ccaa/2026/extremadura/extremadura_small_municipality_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Extremadura_tax_liability` | `src/ccaa/2026/extremadura/extremadura_tax_liability.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Extremadura_vacant_housing_and_rehabilitation_deductions` | `src/ccaa/2026/extremadura/extremadura_vacant_housing_and_rehabilitation_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Extremadura_veterinary_expenses_deduction` | `src/ccaa/2026/extremadura/extremadura_veterinary_expenses_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Galicia_assistance_and_internet_deductions` | `src/ccaa/2026/galicia/galicia_assistance_and_internet_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Galicia_birth_deduction` | `src/ccaa/2026/galicia/galicia_birth_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Galicia_care_and_rent_deductions` | `src/ccaa/2026/galicia/galicia_care_and_rent_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Galicia_donations_and_agrarian_deductions` | `src/ccaa/2026/galicia/galicia_donations_and_agrarian_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Galicia_empty_dwelling_deductions` | `src/ccaa/2026/galicia/galicia_empty_dwelling_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Galicia_energy_deductions` | `src/ccaa/2026/galicia/galicia_energy_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Galicia_family_deductions` | `src/ccaa/2026/galicia/galicia_family_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Galicia_heritage_and_village_deductions` | `src/ccaa/2026/galicia/galicia_heritage_and_village_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Galicia_isd_agrarian_and_forest_reductions` | `src/ccaa/2026/galicia/galicia_isd_agrarian_and_forest_reductions.catala_en.md` | 3 | 0 | 0 | — |
| `Galicia_isd_donation_reduction_rules` | `src/ccaa/2026/galicia/galicia_isd_donation_reduction_rules.catala_en.md` | 1 | 0 | 0 | — |
| `Galicia_isd_home_and_family_business_reductions` | `src/ccaa/2026/galicia/galicia_isd_home_and_family_business_reductions.catala_en.md` | 2 | 0 | 0 | — |
| `Galicia_isd_inheritance_liquidation` | `src/ccaa/2026/galicia/galicia_isd_inheritance_liquidation.catala_en.md` | 2 | 0 | 1 | `Fiscal_types`, `Galicia_isd_multiplier_coefficient`, `Galicia_isd_tariff`, `Isd_state_tariff_and_tax` |
| `Galicia_isd_multiplier_coefficient` | `src/ccaa/2026/galicia/galicia_isd_multiplier_coefficient.catala_en.md` | 2 | 0 | 0 | `Isd_state_tariff_and_tax` |
| `Galicia_isd_new_business_and_fire_reductions` | `src/ccaa/2026/galicia/galicia_isd_new_business_and_fire_reductions.catala_en.md` | 2 | 0 | 0 | — |
| `Galicia_isd_ordinary_liquidation` | `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md` | 1 | 0 | 2 | `Galicia_isd_multiplier_coefficient`, `Galicia_isd_tariff`, `Isd_donation_reductions`, `Isd_donation_taxable_base`, `Isd_state_tariff_and_tax`, `Isd_transfer_and_taxable_event` |
| `Galicia_isd_tariff` | `src/ccaa/2026/galicia/galicia_isd_tariff.catala_en.md` | 1 | 0 | 0 | `Fiscal_math`, `Isd_state_tariff_and_tax` |
| `Galicia_market_and_project_deductions` | `src/ccaa/2026/galicia/galicia_market_and_project_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Galicia_minimum` | `src/ccaa/2026/galicia/galicia_minimum.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Galicia_new_company_deductions` | `src/ccaa/2026/galicia/galicia_new_company_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Galicia_scale` | `src/ccaa/2026/galicia/galicia_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Galicia_school_materials_deduction` | `src/ccaa/2026/galicia/galicia_school_materials_deduction.catala_en.md` | 1 | 1 | 0 | — |
| `Galicia_subsidy_deductions` | `src/ccaa/2026/galicia/galicia_subsidy_deductions.catala_en.md` | 3 | 0 | 0 | — |
| `Galicia_tax_liability` | `src/ccaa/2026/galicia/galicia_tax_liability.catala_en.md` | 1 | 0 | 0 | `Galicia_scale` |
| `BalearicIslands_birth_and_adoption_deductions` | `src/ccaa/2026/illes_balears/balearicislands_birth_and_adoption_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `BalearicIslands_care_deductions` | `src/ccaa/2026/illes_balears/balearicislands_care_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `BalearicIslands_company_investment_deduction` | `src/ccaa/2026/illes_balears/balearicislands_company_investment_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `BalearicIslands_cultural_and_research_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_cultural_and_research_donations_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `BalearicIslands_disability_and_ela_deductions` | `src/ccaa/2026/illes_balears/balearicislands_disability_and_ela_deductions.catala_en.md` | 2 | 1 | 1 | `Fiscal_types` |
| `BalearicIslands_education_deductions` | `src/ccaa/2026/illes_balears/balearicislands_education_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `BalearicIslands_home_sustainability_and_mortgage_deductions` | `src/ccaa/2026/illes_balears/balearicislands_home_sustainability_and_mortgage_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `BalearicIslands_landlord_and_occupied_home_deductions` | `src/ccaa/2026/illes_balears/balearicislands_landlord_and_occupied_home_deductions.catala_en.md` | 4 | 0 | 0 | `Fiscal_types` |
| `BalearicIslands_language_and_third_sector_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_language_and_third_sector_donations_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `BalearicIslands_minimum` | `src/ccaa/2026/illes_balears/balearicislands_minimum.catala_en.md` | 5 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `BalearicIslands_rent_deductions` | `src/ccaa/2026/illes_balears/balearicislands_rent_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `BalearicIslands_scale` | `src/ccaa/2026/illes_balears/balearicislands_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `BalearicIslands_selfemployment_and_hard_to_fill_deductions` | `src/ccaa/2026/illes_balears/balearicislands_selfemployment_and_hard_to_fill_deductions.catala_en.md` | 2 | 0 | 1 | `Fiscal_types` |
| `BalearicIslands_subsidy_average_rate_deductions` | `src/ccaa/2026/illes_balears/balearicislands_subsidy_average_rate_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `BalearicIslands_tax_liability` | `src/ccaa/2026/illes_balears/balearicislands_tax_liability.catala_en.md` | 1 | 0 | 0 | `BalearicIslands_scale`, `Fiscal_types` |
| `LaRioja_agrarian_and_celiac_deductions` | `src/ccaa/2026/la_rioja/larioja_agrarian_and_celiac_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `LaRioja_birth_and_adoption_deduction` | `src/ccaa/2026/la_rioja/larioja_birth_and_adoption_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `LaRioja_childcare_deductions` | `src/ccaa/2026/la_rioja/larioja_childcare_deductions.catala_en.md` | 3 | 2 | 0 | `Fiscal_types` |
| `LaRioja_deduction_limits` | `src/ccaa/2026/la_rioja/larioja_deduction_limits.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `LaRioja_emancipated_young_deductions` | `src/ccaa/2026/la_rioja/larioja_emancipated_young_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `LaRioja_foster_care_deduction` | `src/ccaa/2026/la_rioja/larioja_foster_care_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `LaRioja_minimum` | `src/ccaa/2026/la_rioja/larioja_minimum.catala_en.md` | 2 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `LaRioja_patronage_and_heritage_deductions` | `src/ccaa/2026/la_rioja/larioja_patronage_and_heritage_deductions.catala_en.md` | 5 | 0 | 0 | `Fiscal_types` |
| `LaRioja_rural_and_disability_works_deductions` | `src/ccaa/2026/la_rioja/larioja_rural_and_disability_works_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `LaRioja_scale` | `src/ccaa/2026/la_rioja/larioja_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `LaRioja_small_municipality_home_deduction` | `src/ccaa/2026/la_rioja/larioja_small_municipality_home_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `LaRioja_sport_and_ela_deductions` | `src/ccaa/2026/la_rioja/larioja_sport_and_ela_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `LaRioja_tax_liability` | `src/ccaa/2026/la_rioja/larioja_tax_liability.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `LaRioja_transitional_home_deductions` | `src/ccaa/2026/la_rioja/larioja_transitional_home_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `LaRioja_vehicle_deductions` | `src/ccaa/2026/la_rioja/larioja_vehicle_deductions.catala_en.md` | 2 | 2 | 1 | `Fiscal_types` |
| `LaRioja_young_home_deductions` | `src/ccaa/2026/la_rioja/larioja_young_home_deductions.catala_en.md` | 2 | 1 | 0 | `Fiscal_types` |
| `Isd_madrid_cash_donation_reduction` | `src/ccaa/2026/madrid/isd_madrid_cash_donation_reduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Isd_state_tariff_and_tax` |
| `Isd_madrid_donation_bonification_and_liability` | `src/ccaa/2026/madrid/isd_madrid_donation_bonification_and_liability.catala_en.md` | 2 | 0 | 0 | `Fiscal_types`, `Isd_state_tariff_and_tax` |
| `Isd_madrid_inter_vivos_business_reductions` | `src/ccaa/2026/madrid/isd_madrid_inter_vivos_business_reductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types`, `Isd_state_tariff_and_tax` |
| `Isd_madrid_relationship_assimilation` | `src/ccaa/2026/madrid/isd_madrid_relationship_assimilation.catala_en.md` | 1 | 0 | 0 | `Isd_state_tariff_and_tax` |
| `Isd_madrid_tariff_and_coefficient` | `src/ccaa/2026/madrid/isd_madrid_tariff_and_coefficient.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types`, `Isd_state_tariff_and_tax` |
| `Madrid_ascendants_and_selfemployment_deductions` | `src/ccaa/2026/madrid/madrid_ascendants_and_selfemployment_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Madrid_birth_and_adoption_deductions` | `src/ccaa/2026/madrid/madrid_birth_and_adoption_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Madrid_deduction_limits` | `src/ccaa/2026/madrid/madrid_deduction_limits.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Madrid_deferred_housing_deductions` | `src/ccaa/2026/madrid/madrid_deferred_housing_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Madrid_descendants_minimum` | `src/ccaa/2026/madrid/madrid_descendants_minimum.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Madrid_disability_minimum` | `src/ccaa/2026/madrid/madrid_disability_minimum.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Madrid_donations_deduction` | `src/ccaa/2026/madrid/madrid_donations_deduction.catala_en.md` | 1 | 0 | 0 | — |
| `Madrid_education_deductions` | `src/ccaa/2026/madrid/madrid_education_deductions.catala_en.md` | 2 | 1 | 0 | — |
| `Madrid_foster_care_deductions` | `src/ccaa/2026/madrid/madrid_foster_care_deductions.catala_en.md` | 2 | 2 | 0 | `Fiscal_types` |
| `Madrid_housing_lease_deductions` | `src/ccaa/2026/madrid/madrid_housing_lease_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Madrid_investment_deductions` | `src/ccaa/2026/madrid/madrid_investment_deductions.catala_en.md` | 3 | 1 | 0 | — |
| `Madrid_large_family_deductions` | `src/ccaa/2026/madrid/madrid_large_family_deductions.catala_en.md` | 2 | 0 | 1 | `Fiscal_types` |
| `Madrid_mortgage_interest_deductions` | `src/ccaa/2026/madrid/madrid_mortgage_interest_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Madrid_regional_gross_tax` | `src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md` | 3 | 0 | 0 | `Fiscal_math`, `State_gross_tax` |
| `Madrid_regional_settlement` | `src/ccaa/2026/madrid/madrid_regional_settlement.catala_en.md` | 1 | 0 | 0 | — |
| `Madrid_studies_deductions` | `src/ccaa/2026/madrid/madrid_studies_deductions.catala_en.md` | 2 | 1 | 0 | — |
| `Madrid_taxpayer_and_ascendants_minimum` | `src/ccaa/2026/madrid/madrid_taxpayer_and_ascendants_minimum.catala_en.md` | 2 | 0 | 0 | `Fiscal_types`, `Minimo_personal` |
| `Madrid_vacant_and_depopulation_housing_deductions` | `src/ccaa/2026/madrid/madrid_vacant_and_depopulation_housing_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Murcia_birth_and_disability_deductions` | `src/ccaa/2026/murcia/murcia_birth_and_disability_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Murcia_business_investment_deductions` | `src/ccaa/2026/murcia/murcia_business_investment_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Murcia_childcare_deduction` | `src/ccaa/2026/murcia/murcia_childcare_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Murcia_donations_deductions` | `src/ccaa/2026/murcia/murcia_donations_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Murcia_education_and_health_expense_deductions` | `src/ccaa/2026/murcia/murcia_education_and_health_expense_deductions.catala_en.md` | 3 | 1 | 0 | `Fiscal_types` |
| `Murcia_energy_and_electric_vehicle_deductions` | `src/ccaa/2026/murcia/murcia_energy_and_electric_vehicle_deductions.catala_en.md` | 2 | 1 | 1 | `Fiscal_types` |
| `Murcia_foster_care_deduction` | `src/ccaa/2026/murcia/murcia_foster_care_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Murcia_household_care_deductions` | `src/ccaa/2026/murcia/murcia_household_care_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Murcia_housing_deductions` | `src/ccaa/2026/murcia/murcia_housing_deductions.catala_en.md` | 2 | 0 | 1 | `Fiscal_types` |
| `Murcia_rent_deduction` | `src/ccaa/2026/murcia/murcia_rent_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Murcia_scale` | `src/ccaa/2026/murcia/murcia_scale.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types`, `State_gross_tax` |
| `Murcia_school_materials_deduction` | `src/ccaa/2026/murcia/murcia_school_materials_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Murcia_single_parent_family_deduction` | `src/ccaa/2026/murcia/murcia_single_parent_family_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Murcia_sport_veterinary_and_internet_deductions` | `src/ccaa/2026/murcia/murcia_sport_veterinary_and_internet_deductions.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Murcia_tax_liability` | `src/ccaa/2026/murcia/murcia_tax_liability.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Murcia_scale` |
| `Murcia_transitional_housing_deductions` | `src/ccaa/2026/murcia/murcia_transitional_housing_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Murcia_water_and_charging_deductions` | `src/ccaa/2026/murcia/murcia_water_and_charging_deductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Murcia_working_women_deduction` | `src/ccaa/2026/murcia/murcia_working_women_deduction.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Navarre_assisted_relative_deduction` | `src/ccaa/2026/navarra/navarre_assisted_relative_deduction.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_attribution_regime` | `src/ccaa/2026/navarra/navarre_attribution_regime.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_business_assets` | `src/ccaa/2026/navarra/navarre_business_assets.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Navarre_business_estimation` | `src/ccaa/2026/navarra/navarre_business_estimation.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_business_income` | `src/ccaa/2026/navarra/navarre_business_income.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_capital_gains` | `src/ccaa/2026/navarra/navarre_capital_gains.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Navarre_capital_gains_exemptions` | `src/ccaa/2026/navarra/navarre_capital_gains_exemptions.catala_en.md` | 2 | 0 | 0 | — |
| `Navarre_capital_gains_specifics` | `src/ccaa/2026/navarra/navarre_capital_gains_specifics.catala_en.md` | 1 | 0 | 1 | — |
| `Navarre_capital_gains_valuation` | `src/ccaa/2026/navarra/navarre_capital_gains_valuation.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Navarre_capital_income` | `src/ccaa/2026/navarra/navarre_capital_income.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Navarre_care_deduction` | `src/ccaa/2026/navarra/navarre_care_deduction.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Navarre_collective_investment_and_image_rights` | `src/ccaa/2026/navarra/navarre_collective_investment_and_image_rights.catala_en.md` | 2 | 0 | 0 | — |
| `Navarre_deductions_limits` | `src/ccaa/2026/navarra/navarre_deductions_limits.catala_en.md` | 2 | 0 | 0 | — |
| `Navarre_displaced_workers` | `src/ccaa/2026/navarra/navarre_displaced_workers.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_double_taxation_deduction` | `src/ccaa/2026/navarra/navarre_double_taxation_deduction.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_employee_shareholding_deduction` | `src/ccaa/2026/navarra/navarre_employee_shareholding_deduction.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_employment_gross` | `src/ccaa/2026/navarra/navarre_employment_gross.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_employment_net` | `src/ccaa/2026/navarra/navarre_employment_net.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Navarre_energy_and_birth_deductions` | `src/ccaa/2026/navarra/navarre_energy_and_birth_deductions.catala_en.md` | 2 | 0 | 0 | — |
| `Navarre_energy_efficiency_deduction` | `src/ccaa/2026/navarra/navarre_energy_efficiency_deduction.catala_en.md` | 1 | 0 | 1 | — |
| `Navarre_energy_investment_deductions` | `src/ccaa/2026/navarra/navarre_energy_investment_deductions.catala_en.md` | 3 | 0 | 1 | — |
| `Navarre_exempt_income` | `src/ccaa/2026/navarra/navarre_exempt_income.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Navarre_family_unit` | `src/ccaa/2026/navarra/navarre_family_unit.catala_en.md` | 1 | 0 | 2 | — |
| `Navarre_housing_access_deductions` | `src/ccaa/2026/navarra/navarre_housing_access_deductions.catala_en.md` | 1 | 0 | 1 | — |
| `Navarre_housing_lease_deduction` | `src/ccaa/2026/navarra/navarre_housing_lease_deduction.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_in_kind_employment` | `src/ccaa/2026/navarra/navarre_in_kind_employment.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Navarre_income_estimation` | `src/ccaa/2026/navarra/navarre_income_estimation.catala_en.md` | 1 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Navarre_income_individualization` | `src/ccaa/2026/navarra/navarre_income_individualization.catala_en.md` | 3 | 0 | 0 | — |
| `Navarre_joint_filing` | `src/ccaa/2026/navarra/navarre_joint_filing.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_movable_capital_gross` | `src/ccaa/2026/navarra/navarre_movable_capital_gross.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_movable_capital_net` | `src/ccaa/2026/navarra/navarre_movable_capital_net.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_pension_deductions` | `src/ccaa/2026/navarra/navarre_pension_deductions.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_personal_and_family_minimum_deduction` | `src/ccaa/2026/navarra/navarre_personal_and_family_minimum_deduction.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Navarre_personal_scope` | `src/ccaa/2026/navarra/navarre_personal_scope.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Navarre_primary_residence_investment_deduction` | `src/ccaa/2026/navarra/navarre_primary_residence_investment_deduction.catala_en.md` | 1 | 0 | 1 | — |
| `Navarre_real_estate_income` | `src/ccaa/2026/navarra/navarre_real_estate_income.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_scale` | `src/ccaa/2026/navarra/navarre_scale.catala_en.md` | 3 | 0 | 0 | `Fiscal_math` |
| `Navarre_tax_bases` | `src/ccaa/2026/navarra/navarre_tax_bases.catala_en.md` | 2 | 0 | 0 | — |
| `Navarre_tax_liability` | `src/ccaa/2026/navarra/navarre_tax_liability.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_tax_period_and_imputation` | `src/ccaa/2026/navarra/navarre_tax_period_and_imputation.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Navarre_taxable_base_reductions` | `src/ccaa/2026/navarra/navarre_taxable_base_reductions.catala_en.md` | 2 | 0 | 0 | — |
| `Navarre_taxable_event` | `src/ccaa/2026/navarra/navarre_taxable_event.catala_en.md` | 1 | 0 | 1 | — |
| `Navarre_transparency` | `src/ccaa/2026/navarra/navarre_transparency.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_unions_and_parties_deduction` | `src/ccaa/2026/navarra/navarre_unions_and_parties_deduction.catala_en.md` | 1 | 0 | 0 | — |
| `Navarre_work_and_activity_deduction` | `src/ccaa/2026/navarra/navarre_work_and_activity_deduction.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Fiscal_math` | `src/core/fiscal_math.catala_en.md` | 1 | 1 | 0 | — |
| `Fiscal_types` | `src/core/fiscal_types.catala_en.md` | 3 | 0 | 7 | — |
| `Iivtnu_objective_base_and_tax` | `src/iivtnu/2026/iivtnu_objective_base_and_tax.catala_en.md` | 1 | 0 | 0 | — |
| `Iivtnu_real_increase` | `src/iivtnu/2026/iivtnu_real_increase.catala_en.md` | 1 | 0 | 0 | — |
| `Ip_andalucia` | `src/ip/2026/ip_andalucia.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_aragon` | `src/ip/2026/ip_aragon.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_art_and_residual_assets` | `src/ip/2026/ip_art_and_residual_assets.catala_en.md` | 2 | 0 | 0 | — |
| `Ip_assessment_regime` | `src/ip/2026/ip_assessment_regime.catala_en.md` | 1 | 0 | 2 | — |
| `Ip_asset_attribution` | `src/ip/2026/ip_asset_attribution.catala_en.md` | 2 | 0 | 0 | — |
| `Ip_asturias` | `src/ip/2026/ip_asturias.catala_en.md` | 3 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_business_and_shareholding_exemption` | `src/ip/2026/ip_business_and_shareholding_exemption.catala_en.md` | 2 | 0 | 0 | — |
| `Ip_canarias` | `src/ip/2026/ip_canarias.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_cantabria` | `src/ip/2026/ip_cantabria.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_cantabria_bonuses` | `src/ip/2026/ip_cantabria_bonuses.catala_en.md` | 1 | 0 | 0 | — |
| `Ip_castilla_la_mancha` | `src/ip/2026/ip_castilla_la_mancha.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_castilla_y_leon` | `src/ip/2026/ip_castilla_y_leon.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_cataluna` | `src/ip/2026/ip_cataluna.catala_en.md` | 2 | 0 | 0 | `Fiscal_math` |
| `Ip_cataluna_bonuses` | `src/ip/2026/ip_cataluna_bonuses.catala_en.md` | 1 | 0 | 0 | — |
| `Ip_comunitat_valenciana` | `src/ip/2026/ip_comunitat_valenciana.catala_en.md` | 4 | 0 | 0 | `Fiscal_math` |
| `Ip_concessions_and_intangible_rights` | `src/ip/2026/ip_concessions_and_intangible_rights.catala_en.md` | 2 | 0 | 0 | — |
| `Ip_deposits_and_fixed_income` | `src/ip/2026/ip_deposits_and_fixed_income.catala_en.md` | 2 | 0 | 0 | — |
| `Ip_exempt_assets` | `src/ip/2026/ip_exempt_assets.catala_en.md` | 1 | 0 | 0 | — |
| `Ip_extremadura` | `src/ip/2026/ip_extremadura.catala_en.md` | 3 | 0 | 0 | `Fiscal_math` |
| `Ip_filing_obligation` | `src/ip/2026/ip_filing_obligation.catala_en.md` | 1 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_foreign_tax_and_ceuta_bonus` | `src/ip/2026/ip_foreign_tax_and_ceuta_bonus.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_galicia` | `src/ip/2026/ip_galicia.catala_en.md` | 4 | 1 | 0 | `Fiscal_math` |
| `Ip_gross_tax` | `src/ip/2026/ip_gross_tax.catala_en.md` | 3 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_illes_balears` | `src/ip/2026/ip_illes_balears.catala_en.md` | 3 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Ip_insurance_and_market_assets` | `src/ip/2026/ip_insurance_and_market_assets.catala_en.md` | 2 | 0 | 0 | — |
| `Ip_irpf_joint_limit` | `src/ip/2026/ip_irpf_joint_limit.catala_en.md` | 1 | 0 | 0 | — |
| `Ip_la_rioja` | `src/ip/2026/ip_la_rioja.catala_en.md` | 2 | 0 | 0 | `Fiscal_math` |
| `Ip_liquidable_base` | `src/ip/2026/ip_liquidable_base.catala_en.md` | 2 | 0 | 0 | — |
| `Ip_madrid` | `src/ip/2026/ip_madrid.catala_en.md` | 2 | 0 | 0 | `Fiscal_math` |
| `Ip_murcia` | `src/ip/2026/ip_murcia.catala_en.md` | 4 | 0 | 0 | `Fiscal_math` |
| `Ip_primary_residence_exemption` | `src/ip/2026/ip_primary_residence_exemption.catala_en.md` | 1 | 0 | 0 | — |
| `Ip_real_estate_and_business_valuation` | `src/ip/2026/ip_real_estate_and_business_valuation.catala_en.md` | 2 | 0 | 0 | — |
| `Ip_rights_and_options` | `src/ip/2026/ip_rights_and_options.catala_en.md` | 1 | 0 | 0 | — |
| `Ip_shares_valuation` | `src/ip/2026/ip_shares_valuation.catala_en.md` | 2 | 0 | 0 | — |
| `Ip_taxable_base` | `src/ip/2026/ip_taxable_base.catala_en.md` | 2 | 0 | 0 | — |
| `Ip_taxable_event` | `src/ip/2026/ip_taxable_event.catala_en.md` | 1 | 0 | 0 | — |
| `Ip_taxpayer` | `src/ip/2026/ip_taxpayer.catala_en.md` | 1 | 0 | 1 | `Fiscal_types` |
| `Itsgf_gross_tax` | `src/ip/2026/itsgf_gross_tax.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Itsgf_joint_limit` | `src/ip/2026/itsgf_joint_limit.catala_en.md` | 3 | 0 | 0 | — |
| `Itsgf_tax_due` | `src/ip/2026/itsgf_tax_due.catala_en.md` | 2 | 0 | 0 | — |
| `Itsgf_taxable_base` | `src/ip/2026/itsgf_taxable_base.catala_en.md` | 1 | 0 | 0 | — |
| `Itsgf_taxable_event` | `src/ip/2026/itsgf_taxable_event.catala_en.md` | 2 | 0 | 0 | `Ip_taxpayer` |
| `Isd_donation_reductions` | `src/isd/2026/isd_donation_reductions.catala_en.md` | 3 | 1 | 1 | — |
| `Isd_donation_taxable_base` | `src/isd/2026/isd_donation_taxable_base.catala_en.md` | 3 | 0 | 0 | — |
| `Isd_donation_taxpayer` | `src/isd/2026/isd_donation_taxpayer.catala_en.md` | 1 | 0 | 1 | — |
| `Isd_inheritance_reductions` | `src/isd/2026/isd_inheritance_reductions.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Isd_state_tariff_and_tax` |
| `Isd_inheritance_taxable_base` | `src/isd/2026/isd_inheritance_taxable_base.catala_en.md` | 1 | 0 | 0 | — |
| `Isd_state_tariff_and_tax` | `src/isd/2026/isd_state_tariff_and_tax.catala_en.md` | 2 | 0 | 1 | `Fiscal_math` |
| `Isd_transfer_and_taxable_event` | `src/isd/2026/isd_transfer_and_taxable_event.catala_en.md` | 2 | 0 | 1 | — |
| `Itpajd_notarial_and_corporate_duties` | `src/itpajd/2026/itpajd_notarial_and_corporate_duties.catala_en.md` | 2 | 0 | 2 | — |
| `Itpajd_onerous_transfer` | `src/itpajd/2026/itpajd_onerous_transfer.catala_en.md` | 1 | 0 | 0 | — |
| `Iva_agriculture_compensation` | `src/iva/2026/iva_agriculture_compensation.catala_en.md` | 2 | 0 | 2 | `Fiscal_types` |
| `Iva_agriculture_scope` | `src/iva/2026/iva_agriculture_scope.catala_en.md` | 2 | 0 | 2 | — |
| `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` | 6 | 0 | 2 | `Fiscal_types` |
| `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` | 7 | 0 | 2 | `Fiscal_types` |
| `Iva_cash_basis_accrual` | `src/iva/2026/iva_cash_basis_accrual.catala_en.md` | 4 | 0 | 0 | — |
| `Iva_cash_basis_scope` | `src/iva/2026/iva_cash_basis_scope.catala_en.md` | 2 | 0 | 2 | — |
| `Iva_deduction_exercise` | `src/iva/2026/iva_deduction_exercise.catala_en.md` | 4 | 0 | 0 | `Fiscal_types` |
| `Iva_deduction_limits` | `src/iva/2026/iva_deduction_limits.catala_en.md` | 3 | 0 | 3 | `Fiscal_types` |
| `Iva_deduction_requirements` | `src/iva/2026/iva_deduction_requirements.catala_en.md` | 2 | 0 | 2 | `Fiscal_types` |
| `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` | 6 | 0 | 2 | `Fiscal_types` |
| `Iva_investment_goods_delivery` | `src/iva/2026/iva_investment_goods_delivery.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Iva_investment_goods_regularisation` | `src/iva/2026/iva_investment_goods_regularisation.catala_en.md` | 5 | 0 | 2 | `Fiscal_types` |
| `Iva_period_settlement` | `src/iva/2026/iva_period_settlement.catala_en.md` | 5 | 0 | 1 | `Fiscal_types` |
| `Iva_prorrata_general` | `src/iva/2026/iva_prorrata_general.catala_en.md` | 4 | 0 | 0 | `Fiscal_types` |
| `Iva_prorrata_special` | `src/iva/2026/iva_prorrata_special.catala_en.md` | 4 | 0 | 0 | `Fiscal_types` |
| `Iva_refund` | `src/iva/2026/iva_refund.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Iva_retail_surcharge_rate` | `src/iva/2026/iva_retail_surcharge_rate.catala_en.md` | 2 | 0 | 1 | `Fiscal_types` |
| `Iva_retail_surcharge_subjection` | `src/iva/2026/iva_retail_surcharge_subjection.catala_en.md` | 1 | 0 | 2 | — |
| `Iva_retail_trader` | `src/iva/2026/iva_retail_trader.catala_en.md` | 1 | 0 | 1 | — |
| `Iva_simplified_scope` | `src/iva/2026/iva_simplified_scope.catala_en.md` | 1 | 0 | 1 | — |
| `Iva_simplified_settlement` | `src/iva/2026/iva_simplified_settlement.catala_en.md` | 2 | 0 | 0 | — |
| `Iva_tax_rate` | `src/iva/2026/iva_tax_rate.catala_en.md` | 3 | 0 | 2 | `Fiscal_types` |
| `Iva_taxable_base` | `src/iva/2026/iva_taxable_base.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Ss_autonomo_societario` | `src/lgss/2026/ss_autonomo_societario.catala_en.md` | 3 | 0 | 1 | — |
| `Ss_contribution_quota` | `src/lgss/2026/ss_contribution_quota.catala_en.md` | 2 | 1 | 1 | — |
| `Ss_general_regime_contribution_base` | `src/lgss/2026/ss_general_regime_contribution_base.catala_en.md` | 4 | 1 | 1 | — |
| `Ss_reta_annual_regularisation` | `src/lgss/2026/ss_reta_annual_regularisation.catala_en.md` | 2 | 0 | 0 | `Fiscal_math`, `Fiscal_types`, `Ss_contribution_quota`, `Ss_reta_contribution` |
| `Ss_reta_computable_income` | `src/lgss/2026/ss_reta_computable_income.catala_en.md` | 3 | 0 | 1 | — |
| `Ss_reta_contribution` | `src/lgss/2026/ss_reta_contribution.catala_en.md` | 3 | 1 | 0 | `Fiscal_math`, `Fiscal_types`, `Ss_contribution_quota` |
| `Ss_reta_reduced_quota` | `src/lgss/2026/ss_reta_reduced_quota.catala_en.md` | 2 | 0 | 1 | `Fiscal_math`, `Fiscal_types` |
| `Lgt_enforcement_surcharges` | `src/lgt/2026/lgt_enforcement_surcharges.catala_en.md` | 2 | 0 | 1 | — |
| `Lgt_late_filing_surcharge` | `src/lgt/2026/lgt_late_filing_surcharge.catala_en.md` | 5 | 0 | 0 | — |
| `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` | 5 | 2 | 2 | — |
| `Lgt_penalty_assessment_and_refunds` | `src/lgt/2026/lgt_penalty_assessment_and_refunds.catala_en.md` | 2 | 0 | 0 | `Fiscal_types`, `Lgt_penalty_common_rules` |
| `Lgt_penalty_common_rules` | `src/lgt/2026/lgt_penalty_common_rules.catala_en.md` | 3 | 0 | 1 | `Fiscal_types` |
| `Lgt_penalty_failure_to_pay` | `src/lgt/2026/lgt_penalty_failure_to_pay.catala_en.md` | 1 | 0 | 0 | `Fiscal_types`, `Lgt_penalty_common_rules` |
| `Lgt_penalty_gradation_and_reductions` | `src/lgt/2026/lgt_penalty_gradation_and_reductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types`, `Lgt_penalty_common_rules` |
| `Lgt_penalty_improper_requests_and_offsets` | `src/lgt/2026/lgt_penalty_improper_requests_and_offsets.catala_en.md` | 3 | 0 | 1 | `Fiscal_types`, `Lgt_penalty_common_rules` |
| `Lgt_penalty_norm_conflict` | `src/lgt/2026/lgt_penalty_norm_conflict.catala_en.md` | 1 | 0 | 1 | `Fiscal_types`, `Lgt_penalty_common_rules` |
| `Lgt_prescription_computation` | `src/lgt/2026/lgt_prescription_computation.catala_en.md` | 1 | 0 | 1 | — |
| `Lgt_prescription_interruption` | `src/lgt/2026/lgt_prescription_interruption.catala_en.md` | 1 | 1 | 3 | `Lgt_prescription_periods` |
| `Lgt_prescription_periods` | `src/lgt/2026/lgt_prescription_periods.catala_en.md` | 2 | 0 | 1 | — |
| `Lgt_qualification_abuse_and_simulation` | `src/lgt/2026/lgt_qualification_abuse_and_simulation.catala_en.md` | 3 | 0 | 1 | `Fiscal_types` |
| `Lgt_voluntary_period_deadlines` | `src/lgt/2026/lgt_voluntary_period_deadlines.catala_en.md` | 2 | 0 | 0 | — |
| `Employment_net_2022` | `src/lirpf/2022/employment_net_2022.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` | 7 | 2 | 0 | `Fiscal_types` |
| `State_gross_tax_2022` | `src/lirpf/2022/state_gross_tax_2022.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Employment_net_2023` | `src/lirpf/2023/employment_net_2023.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` | 7 | 2 | 0 | `Fiscal_types` |
| `State_gross_tax_2023` | `src/lirpf/2023/state_gross_tax_2023.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Employment_net_2024` | `src/lirpf/2024/employment_net_2024.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` | 7 | 2 | 0 | `Fiscal_types` |
| `State_gross_tax_2024` | `src/lirpf/2024/state_gross_tax_2024.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Capital_gains_exemptions_2025` | `src/lirpf/2025/capital_gains_exemptions_2025.catala_en.md` | 6 | 0 | 1 | `Fiscal_math`, `Fiscal_types` |
| `Capital_gains_rules_2025` | `src/lirpf/2025/capital_gains_rules_2025.catala_en.md` | 3 | 0 | 3 | `Fiscal_math`, `Fiscal_types` |
| `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` | 6 | 4 | 1 | `Fiscal_types` |
| `Employment_gross_2025` | `src/lirpf/2025/employment_gross_2025.catala_en.md` | 3 | 0 | 1 | `Fiscal_types` |
| `Employment_net_2025` | `src/lirpf/2025/employment_net_2025.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Exemptions_and_accrual_2025` | `src/lirpf/2025/exemptions_and_accrual_2025.catala_en.md` | 5 | 0 | 0 | `Fiscal_types` |
| `Filing_obligation_and_modelo100_2025` | `src/lirpf/2025/filing_obligation_and_modelo100_2025.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Imputed_income_2025` | `src/lirpf/2025/imputed_income_2025.catala_en.md` | 3 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Joint_filing_2025` | `src/lirpf/2025/joint_filing_2025.catala_en.md` | 2 | 1 | 1 | `Fiscal_types` |
| `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` | 7 | 2 | 0 | `Fiscal_types` |
| `Movable_capital_income_2025` | `src/lirpf/2025/movable_capital_income_2025.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Real_estate_income_2025` | `src/lirpf/2025/real_estate_income_2025.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `State_deductions_2025` | `src/lirpf/2025/state_deductions_2025.catala_en.md` | 8 | 0 | 0 | `Fiscal_types` |
| `State_gross_tax_2025` | `src/lirpf/2025/state_gross_tax_2025.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Tax_base_reductions_2025` | `src/lirpf/2025/tax_base_reductions_2025.catala_en.md` | 2 | 0 | 0 | `Fiscal_types`, `Joint_filing` |
| `Tax_bases_integration_2025` | `src/lirpf/2025/tax_bases_integration_2025.catala_en.md` | 3 | 0 | 0 | `Business_objective_and_reductions`, `Capital_gains_exemptions`, `Capital_gains_rules`, `Employment_net`, `Fiscal_types`, `Imputed_income`, `Movable_capital_income`, `Real_estate_income` |
| `Withholdings_2025` | `src/lirpf/2025/withholdings_2025.catala_en.md` | 4 | 0 | 3 | `Fiscal_math`, `Fiscal_types` |
| `Beckham_regime` | `src/lirpf/2026/beckham_regime.catala_en.md` | 4 | 0 | 2 | `Differential_deductions`, `Fiscal_math`, `Fiscal_types` |
| `Business_direct_estimation` | `src/lirpf/2026/business_direct_estimation.catala_en.md` | 3 | 0 | 2 | `Fiscal_types` |
| `Business_objective_and_reductions` | `src/lirpf/2026/business_objective_and_reductions.catala_en.md` | 2 | 0 | 0 | `Business_direct_estimation`, `Fiscal_types` |
| `Capital_gains_exemptions` | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` | 6 | 0 | 1 | `Fiscal_types` |
| `Capital_gains_rules` | `src/lirpf/2026/capital_gains_rules.catala_en.md` | 3 | 0 | 3 | `Fiscal_types` |
| `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` | 6 | 4 | 1 | `Fiscal_types` |
| `Employment_gross` | `src/lirpf/2026/employment_gross.catala_en.md` | 3 | 0 | 1 | `Fiscal_types` |
| `Employment_net` | `src/lirpf/2026/employment_net.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Exemptions_and_accrual` | `src/lirpf/2026/exemptions_and_accrual.catala_en.md` | 4 | 0 | 0 | `Fiscal_types` |
| `Filing_obligation_and_modelo100` | `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md` | 2 | 0 | 0 | `Differential_deductions`, `Fiscal_types`, `Joint_filing`, `State_deductions`, `State_gross_tax`, `Tax_base_reductions`, `Tax_bases_integration` |
| `Imputed_income` | `src/lirpf/2026/imputed_income.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Joint_filing` | `src/lirpf/2026/joint_filing.catala_en.md` | 2 | 1 | 1 | `Fiscal_types` |
| `Minimo_personal` | `src/lirpf/2026/minimo_personal.catala_en.md` | 7 | 2 | 0 | `Fiscal_types` |
| `Movable_capital_income` | `src/lirpf/2026/movable_capital_income.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Pf_farming_forestry_and_objective_withholding` | `src/lirpf/2026/pf_farming_forestry_and_objective_withholding.catala_en.md` | 1 | 0 | 1 | — |
| `Pf_objective_estimation_installment` | `src/lirpf/2026/pf_objective_estimation_installment.catala_en.md` | 1 | 0 | 0 | — |
| `Pf_other_income_withholding` | `src/lirpf/2026/pf_other_income_withholding.catala_en.md` | 3 | 0 | 0 | — |
| `Pf_payments_in_kind_on_account` | `src/lirpf/2026/pf_payments_in_kind_on_account.catala_en.md` | 2 | 0 | 0 | — |
| `Pf_professional_activity_withholding` | `src/lirpf/2026/pf_professional_activity_withholding.catala_en.md` | 1 | 0 | 0 | — |
| `Pf_urban_lease_withholding` | `src/lirpf/2026/pf_urban_lease_withholding.catala_en.md` | 1 | 0 | 0 | — |
| `Real_estate_income` | `src/lirpf/2026/real_estate_income.catala_en.md` | 3 | 0 | 1 | `Fiscal_types` |
| `State_deductions` | `src/lirpf/2026/state_deductions.catala_en.md` | 4 | 0 | 0 | `Fiscal_types` |
| `State_gross_tax` | `src/lirpf/2026/state_gross_tax.catala_en.md` | 4 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Tax_base_reductions` | `src/lirpf/2026/tax_base_reductions.catala_en.md` | 2 | 0 | 0 | `Fiscal_types`, `Joint_filing` |
| `Tax_bases_integration` | `src/lirpf/2026/tax_bases_integration.catala_en.md` | 3 | 0 | 0 | `Business_objective_and_reductions`, `Capital_gains_exemptions`, `Capital_gains_rules`, `Employment_net`, `Fiscal_types`, `Imputed_income`, `Movable_capital_income`, `Real_estate_income` |
| `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` | 4 | 0 | 3 | `Fiscal_math`, `Fiscal_types` |
| `Lis_accounting_policy_change` | `src/lis/2026/lis_accounting_policy_change.catala_en.md` | 1 | 0 | 0 | `Fiscal_types` |
| `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` | 4 | 2 | 2 | `Fiscal_types` |
| `Lis_gross_tax` | `src/lis/2026/lis_gross_tax.catala_en.md` | 1 | 1 | 1 | `Fiscal_math`, `Lis_tax_rate`, `Lis_taxable_base` |
| `Lis_instalment_payment` | `src/lis/2026/lis_instalment_payment.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Lis_loss_offset` | `src/lis/2026/lis_loss_offset.catala_en.md` | 1 | 1 | 0 | `Fiscal_types` |
| `Lis_net_tax` | `src/lis/2026/lis_net_tax.catala_en.md` | 1 | 1 | 2 | `Lis_gross_tax`, `Lis_taxable_base` |
| `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` | 1 | 4 | 3 | `Fiscal_types`, `Lis_non_deductible_expenses` |
| `Lis_non_deductible_expenses` | `src/lis/2026/lis_non_deductible_expenses.catala_en.md` | 2 | 1 | 1 | `Fiscal_types` |
| `Lis_provisions` | `src/lis/2026/lis_provisions.catala_en.md` | 2 | 0 | 1 | `Fiscal_types` |
| `Lis_related_party_transactions` | `src/lis/2026/lis_related_party_transactions.catala_en.md` | 6 | 0 | 0 | `Fiscal_types` |
| `Lis_tax_rate` | `src/lis/2026/lis_tax_rate.catala_en.md` | 1 | 0 | 0 | `Fiscal_math`, `Fiscal_types` |
| `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` | 3 | 9 | 10 | `Fiscal_types` |
| `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` | 7 | 0 | 1 | `Fiscal_types` |
| `Lsc_director_remuneration` | `src/lsc/2026/lsc_director_remuneration.catala_en.md` | 3 | 1 | 2 | `Fiscal_types` |
| `Lsc_dividend_distribution` | `src/lsc/2026/lsc_dividend_distribution.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Lsc_interim_dividend` | `src/lsc/2026/lsc_interim_dividend.catala_en.md` | 2 | 0 | 0 | `Fiscal_types` |
| `Lsc_legal_reserve` | `src/lsc/2026/lsc_legal_reserve.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Lsc_losses_and_dissolution` | `src/lsc/2026/lsc_losses_and_dissolution.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Lsc_minimum_capital` | `src/lsc/2026/lsc_minimum_capital.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |
| `Lsc_own_shares` | `src/lsc/2026/lsc_own_shares.catala_en.md` | 4 | 0 | 1 | `Fiscal_types` |
| `Lsc_profit_sharing_remuneration` | `src/lsc/2026/lsc_profit_sharing_remuneration.catala_en.md` | 3 | 0 | 0 | `Fiscal_types` |

## 2. Símbolos por módulo

### `Galicia_minimum_2022` — `src/ccaa/2022/galicia/galicia_minimum_2022.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`GaliciaAscendantsAllowance2022`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`GaliciaDescendantsAllowance2022`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`GaliciaDisabilityAllowance2022`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`GaliciaPersonalAndFamilyAllowance2022`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`GaliciaTaxpayerAllowance2022`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Galicia_scale_2022` — `src/ccaa/2022/galicia/galicia_scale_2022.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`GaliciaGeneralScale2022`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Madrid_minimum_2022` — `src/ccaa/2022/madrid/madrid_minimum_2022.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`MadridAscendantsAllowance2022`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `amount_per_ascendant` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`MadridDescendantsAllowance2022`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `amount_per_descendant` (list of decimal), `entitled_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`MadridDisabilityAllowance2022`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `taxpayer_requires_assistance_or_reduced_mobility` (boolean)
- internos: `relative_amounts` (list of decimal), `taxpayer_amount` (decimal), `taxpayer_assistance_increase` (decimal)
- sub-scopes: —
- salidas: `regional_disability_allowance` (money)

**`MadridTaxpayerPersonalAllowance2022`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Madrid_scale_2022` — `src/ccaa/2022/madrid/madrid_scale_2022.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`MadridGeneralScale2022`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Andalucia_minimum_2023` — `src/ccaa/2023/andalucia/andalucia_minimum_2023.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`AndaluciaTaxpayerMinimum2023`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Andalucia_scale_2023` — `src/ccaa/2023/andalucia/andalucia_scale_2023.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`AndaluciaGeneralScale2023`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Valencia_minimum_2023` — `src/ccaa/2023/comunitat_valenciana/valencia_minimum_2023.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`ValenciaTaxpayerMinimum2023`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Valencia_scale_2023` — `src/ccaa/2023/comunitat_valenciana/valencia_scale_2023.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`ValenciaGeneralScale2023`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Galicia_minimum_2023` — `src/ccaa/2023/galicia/galicia_minimum_2023.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`GaliciaAscendantsAllowance2023`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`GaliciaDescendantsAllowance2023`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`GaliciaDisabilityAllowance2023`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`GaliciaPersonalAndFamilyAllowance2023`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`GaliciaTaxpayerAllowance2023`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Galicia_scale_2023` — `src/ccaa/2023/galicia/galicia_scale_2023.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`GaliciaGeneralScale2023`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Madrid_minimum_2023` — `src/ccaa/2023/madrid/madrid_minimum_2023.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`MadridAscendantsAllowance2023`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `amount_per_ascendant` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`MadridDescendantsAllowance2023`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `amount_per_descendant` (list of decimal), `entitled_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`MadridDisabilityAllowance2023`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `taxpayer_requires_assistance_or_reduced_mobility` (boolean)
- internos: `relative_amounts` (list of decimal), `taxpayer_amount` (decimal), `taxpayer_assistance_increase` (decimal)
- sub-scopes: —
- salidas: `regional_disability_allowance` (money)

**`MadridTaxpayerPersonalAllowance2023`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Madrid_scale_2023` — `src/ccaa/2023/madrid/madrid_scale_2023.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`MadridGeneralScale2023`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Andalucia_minimum_2024` — `src/ccaa/2024/andalucia/andalucia_minimum_2024.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`AndaluciaAscendantsAllowance2024`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`AndaluciaDescendantsAllowance2024`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`AndaluciaDisabilityAllowance2024`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`AndaluciaPersonalAndFamilyAllowance2024`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`AndaluciaTaxpayerAllowance2024`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Andalucia_scale_2024` — `src/ccaa/2024/andalucia/andalucia_scale_2024.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`AndaluciaGeneralScale2024`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Catalonia_minimum_2024` — `src/ccaa/2024/cataluna/catalonia_minimum_2024.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaPersonalAndFamilyAllowance2024`**

- entradas: `regional_taxpayer_personal_allowance` (money), `state_ascendants_allowance` (money), `state_descendants_allowance` (money), `state_disability_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`CataloniaTaxpayerAllowance2024`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `regional_general_taxpayer_allowance` (money), `taxpayer_age` (integer), `taxpayer_age_increase` (money)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Catalonia_scale_2024` — `src/ccaa/2024/cataluna/catalonia_scale_2024.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`CataloniaGeneralScale2024`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Valencia_minimum_2024` — `src/ccaa/2024/comunitat_valenciana/valencia_minimum_2024.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`ValenciaAscendantsAllowance2024`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`ValenciaDescendantsAllowance2024`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`ValenciaDisabilityAllowance2024`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`ValenciaPersonalAndFamilyAllowance2024`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`ValenciaTaxpayerAllowance2024`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Valencia_scale_2024` — `src/ccaa/2024/comunitat_valenciana/valencia_scale_2024.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`ValenciaGeneralScale2024`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Galicia_minimum_2024` — `src/ccaa/2024/galicia/galicia_minimum_2024.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`GaliciaAscendantsAllowance2024`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`GaliciaDescendantsAllowance2024`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`GaliciaDisabilityAllowance2024`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`GaliciaPersonalAndFamilyAllowance2024`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`GaliciaTaxpayerAllowance2024`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Galicia_scale_2024` — `src/ccaa/2024/galicia/galicia_scale_2024.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`GaliciaGeneralScale2024`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Madrid_minimum_2024` — `src/ccaa/2024/madrid/madrid_minimum_2024.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`MadridAscendantsAllowance2024`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `amount_per_ascendant` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`MadridDescendantsAllowance2024`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `amount_per_descendant` (list of decimal), `entitled_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`MadridDisabilityAllowance2024`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `taxpayer_requires_assistance_or_reduced_mobility` (boolean)
- internos: `relative_amounts` (list of decimal), `taxpayer_amount` (decimal), `taxpayer_assistance_increase` (decimal)
- sub-scopes: —
- salidas: `regional_disability_allowance` (money)

**`MadridTaxpayerPersonalAllowance2024`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Madrid_scale_2024` — `src/ccaa/2024/madrid/madrid_scale_2024.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`MadridGeneralScale2024`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Andalucia_minimum_2025` — `src/ccaa/2025/andalucia/andalucia_minimum_2025.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`AndaluciaAscendantsAllowance2025`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`AndaluciaDescendantsAllowance2025`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`AndaluciaDisabilityAllowance2025`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`AndaluciaPersonalAndFamilyAllowance2025`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`AndaluciaTaxpayerAllowance2025`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Andalucia_scale_2025` — `src/ccaa/2025/andalucia/andalucia_scale_2025.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`AndaluciaGeneralScale2025`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Catalonia_minimum_2025` — `src/ccaa/2025/cataluna/catalonia_minimum_2025.catala_en.md`

Dependencias: —

#### Scopes

**`CataloniaTaxpayerAllowance2025`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Catalonia_scale_2025` — `src/ccaa/2025/cataluna/catalonia_scale_2025.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`CataloniaGeneralScale2025`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Valencia_minimum_2025` — `src/ccaa/2025/comunitat_valenciana/valencia_minimum_2025.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`ValenciaAscendantsAllowance2025`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`ValenciaDescendantsAllowance2025`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`ValenciaDisabilityAllowance2025`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`ValenciaPersonalAndFamilyAllowance2025`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`ValenciaTaxpayerAllowance2025`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Valencia_scale_2025` — `src/ccaa/2025/comunitat_valenciana/valencia_scale_2025.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`ValenciaGeneralScale2025`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Galicia_minimum_2025` — `src/ccaa/2025/galicia/galicia_minimum_2025.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`GaliciaAscendantsAllowance2025`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`GaliciaDescendantsAllowance2025`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`GaliciaDisabilityAllowance2025`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`GaliciaPersonalAndFamilyAllowance2025`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`GaliciaTaxpayerAllowance2025`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Galicia_scale_2025` — `src/ccaa/2025/galicia/galicia_scale_2025.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`GaliciaGeneralScale2025`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Galicia_tax_liability_2025` — `src/ccaa/2025/galicia/galicia_tax_liability_2025.catala_en.md`

Dependencias: `Fiscal_math`, `Galicia_scale_2025`

#### Scopes

**`GaliciaTaxLiability2025`**

- entradas: `article_68_2_to_68_5_deductions` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_savings_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `general_scale` (scope `Galicia_scale_2025.GaliciaGeneralScale2025`), `savings_base_scale` (scope `Fiscal_math.ProgressiveScale`), `savings_minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `minimum_in_general_base` (money), `minimum_in_savings_base` (money), `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `Madrid_minimum_2025` — `src/ccaa/2025/madrid/madrid_minimum_2025.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`MadridAscendantsAllowance2025`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `amount_per_ascendant` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`MadridDescendantsAllowance2025`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `amount_per_descendant` (list of decimal), `entitled_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`MadridDisabilityAllowance2025`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `taxpayer_requires_assistance_or_reduced_mobility` (boolean)
- internos: `relative_amounts` (list of decimal), `taxpayer_amount` (decimal), `taxpayer_assistance_increase` (decimal)
- sub-scopes: —
- salidas: `regional_disability_allowance` (money)

**`MadridTaxpayerPersonalAllowance2025`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Madrid_regional_settlement_2025` — `src/ccaa/2025/madrid/madrid_regional_settlement_2025.catala_en.md`

Dependencias: `Fiscal_math`, `Madrid_scale_2025`

#### Scopes

**`MadridRegionalSettlement2025`**

- entradas: `article_68_2_to_68_5_deductions` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_savings_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `general_scale` (scope `Madrid_scale_2025.MadridGeneralScale2025`), `savings_base_scale` (scope `Fiscal_math.ProgressiveScale`), `savings_minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `minimum_in_general_base` (money), `minimum_in_savings_base` (money), `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `Madrid_scale_2025` — `src/ccaa/2025/madrid/madrid_scale_2025.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`MadridGeneralScale2025`**

- entradas: `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `regional_general_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `base_scale_tax` (money), `minimum_scale_tax` (money), `regional_general_gross_tax` (money)

### `Alava_age_deduction` — `src/ccaa/2026/alava/alava_age_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AlavaAgeDeduction`**

- entradas: `accrual_date` (date), `birth_date` (date), `compensatory_pension_and_alimony_reduction` (money), `elect_widowhood_if_both` (boolean), `final_gender_violence_conviction` (boolean), `general_tax_base` (money), `savings_tax_base` (money), `widow_or_widower` (boolean)
- internos: —
- sub-scopes: —
- salidas: `age_deduction` (money), `age_deduction_base` (money), `widowhood_deduction` (money)

### `Alava_employment_income` — `src/ccaa/2026/alava/alava_employment_income.catala_en.md`

Dependencias: —

#### Scopes

**`AlavaEmploymentGrossIncome`**

- entradas: `employment_income_items` (list of AlavaEmploymentIncomeItem), `ordinary_employment_income` (money), `regulatory_limit_per_generation_year` (money)
- internos: —
- sub-scopes: —
- salidas: `gross_employment_income` (money), `reduced_integration_excess` (money)

**`AlavaIntegrationRate`**

- entradas: `annual_limit` (money), `item` (AlavaEmploymentIncomeItem)
- internos: `amount` (decimal), `capital_rate` (decimal), `eligible_amount` (decimal), `eligible_years` (boolean), `insurance_rate` (decimal), `irregular_rate` (decimal), `option_limit` (decimal), `recent_contract` (boolean)
- sub-scopes: —
- salidas: `amounts` (AlavaReducedAmounts)

#### Estructuras

**`AlavaEmploymentIncomeItem`**

- datos: `disability_degree_qualifies` (boolean), `disability_or_dependency` (boolean), `employer_premiums_imputed` (boolean), `first_benefit_for_contingency` (boolean), `first_contribution_more_than_two_years_ago` (boolean), `generation_period_years` (decimal), `generation_years_for_limit` (integer), `granted_annually` (boolean), `gross_amount` (money), `held_three_years` (boolean), `insurance_contract_date` (optional of date), `kind` (AlavaEmploymentIncomeKind), `notoriously_irregular` (boolean), `periodic_or_recurring` (boolean), `premium_age_years` (decimal), `regular_contract_over_eight_years` (boolean), `uniform_offer` (boolean)

**`AlavaIntegration`**

- datos: `excess_amount` (decimal), `excluded_amount` (decimal)

**`AlavaReducedAmounts`**

- datos: `capital_seventy` (decimal), `insurance_quarter` (decimal), `insurance_sixty` (decimal), `irregular_half` (decimal), `irregular_sixty` (decimal)

#### Enumeraciones

**`AlavaEmploymentIncomeKind`**

- variantes: `Ordinary`, `Irregular`, `StockOption`, `CapitalBenefit`, `InsuredRetirement`, `InsuredDisability`

### `Alava_employment_net` — `src/ccaa/2026/alava/alava_employment_net.catala_en.md`

Dependencias: —

#### Scopes

**`AlavaEmploymentNetIncome`**

- entradas: `active_worker` (boolean), `disability_percentage` (decimal), `displaced_worker_regime` (boolean), `gross_employment_income` (money), `included_in_information_return` (boolean), `mandatory_political_organization_contributions` (money), `mobility_limitation_percentage` (decimal), `non_employment_income_in_tax_base` (money), `public_office_income` (money), `public_office_is_main_income_source` (boolean), `qualification_level` (integer), `qualifying_job_change_in_time` (boolean), `relocation_date` (optional of date), `social_security_contributions` (money), `taxpayer_age` (integer), `three_year_residence_requirement_met` (boolean), `three_years_outside_basque_country` (boolean), `work_related_to_qualification` (boolean)
- internos: —
- sub-scopes: —
- salidas: `deductible_employment_expenses` (money), `employment_bonus` (money), `mobility_expense` (money), `net_employment_income` (money)

### `Alava_employment_pay` — `src/ccaa/2026/alava/alava_employment_pay.catala_en.md`

Dependencias: —

#### Scopes

**`AlavaEmploymentPay`**

- entradas: `collective_agreement_limit` (money), `housing_months` (list of AlavaHousingMonth), `loan_interest_benefit` (money), `market_value_of_telework_expenses` (money), `ordinary_cash_pay` (money), `other_taxable_benefits` (money), `public_transport_under_agreement` (money), `qualifying_loan_interest_benefit` (money), `shares_under_g` (money), `shares_under_k` (money), `telework_reimbursement` (money)
- internos: —
- sub-scopes: —
- salidas: `cash_employment_income` (money), `excluded_shares_under_g` (money), `excluded_shares_under_k` (money), `ordinary_employment_income` (money), `taxable_benefits_in_kind` (money)

**`AlavaHousingBenefit`**

- entradas: `housing_month` (AlavaHousingMonth)
- internos: `monthly_limit` (decimal)
- sub-scopes: —
- salidas: `taxable_amount` (decimal)

#### Estructuras

**`AlavaHousingMonth`**

- datos: `employer_owns_home` (boolean), `employer_rent` (money), `month_since_first_payment` (integer), `reference_rent_limit_met` (boolean)

### `Alava_family_deductions` — `src/ccaa/2026/alava/alava_family_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AlavaFamilyDeductions`**

- entradas: `accrual_date` (date), `family_members` (list of AlavaFamilyMember), `main_interests_in_municipality` (boolean), `minimum_wage` (money), `municipality_population` (integer), `residence_in_alava_municipality` (boolean)
- internos: —
- sub-scopes: —
- salidas: `descendant_ordinal_amount` (money), `descendants_deduction` (money), `disability_or_dependency_deduction` (money), `eligible_descendants` (integer), `school_age_supplement` (money), `under_six_supplement` (money)

**`AlavaFamilyTotals`**

- entradas: `accrual` (date), `members` (list of AlavaFamilyMember), `rural` (boolean), `wage` (money)
- internos: —
- sub-scopes: —
- salidas: `totals` (AlavaFamilyAmounts)

**`AlavaMemberRights`**

- entradas: `accrual` (date), `person` (AlavaFamilyMember), `wage` (money)
- internos: `age` (integer), `age_eligible` (boolean), `disability` (decimal)
- sub-scopes: —
- salidas: `disability_share` (decimal), `eligible` (boolean), `school_age` (decimal), `share` (decimal), `under_six` (decimal)

#### Estructuras

**`AlavaFamilyAmounts`**

- datos: `count_eligible` (integer), `disability_total` (decimal), `ordinal_total` (decimal), `school_age_total` (decimal), `under_six_total` (decimal)

**`AlavaFamilyMember`**

- datos: `annual_non_exempt_income` (money), `ascendants_sharing_the_deduction` (integer), `birth_date` (date), `coexists_with_taxpayer` (boolean), `deceased_on` (optional of date), `dependency_grade` (integer), `disability_deduction_assigned_here` (boolean), `disability_percentage` (decimal), `eligible_residential_care_paid` (boolean), `entitled_ascendant_degree` (boolean), `files_own_tax_return` (boolean), `judicial_support_exclusive` (boolean), `judicial_support_shared` (boolean), `kinship_degree` (integer), `must_file_tax_return` (boolean), `other_family_unit_above_minimum_wage` (boolean), `relation` (AlavaFamilyRelation), `taxpayers_sharing_the_deduction` (integer)

#### Enumeraciones

**`AlavaFamilyRelation`**

- variantes: `Taxpayer`, `Spouse`, `Descendant`, `Ascendant`, `Collateral`, `Equivalent`, `Other`

### `Alava_gross_tax` — `src/ccaa/2026/alava/alava_gross_tax.catala_en.md`

Dependencias: —

#### Scopes

**`AlavaGrossTax`**

- entradas: `business_tax_reduction` (money), `general_gross_tax` (money), `habitual_residence_in_rural_area` (boolean), `listed_securities_special_levy` (money), `rural_area_population` (integer), `savings_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `general_tax_reduction` (money), `gross_tax` (money), `gross_tax_after_reduction` (money), `rural_tax_reduction` (money)

### `Alava_income_integration` — `src/ccaa/2026/alava/alava_income_integration.catala_en.md`

Dependencias: —

#### Scopes

**`AlavaIncomeIntegration`**

- entradas: `general_capital_gain_or_loss` (money), `listed_gain_or_loss_in_savings` (money), `net_business_income` (money), `net_employment_income` (money), `other_general_income_and_imputations` (money), `other_savings_capital_gain_or_loss` (money), `prior_years_business_income_loss` (money), `prior_years_general_capital_loss` (money), `prior_years_savings_capital_loss` (money), `prior_years_savings_income_loss` (money), `savings_income_balance` (money)
- internos: —
- sub-scopes: —
- salidas: `business_loss_offset` (money), `general_tax_base` (money), `savings_tax_base` (money), `unused_business_loss` (money), `unused_general_capital_loss` (money), `unused_savings_capital_loss` (money), `unused_savings_income_loss` (money)

### `Alava_listed_securities` — `src/ccaa/2026/alava/alava_listed_securities.catala_en.md`

Dependencias: —

#### Scopes

**`AlavaListedSecuritiesSpecialLevy`**

- entradas: `option_for_the_special_levy` (boolean), `ordinary_listed_capital_gain_or_loss` (money), `transmission_value_of_listed_securities` (money)
- internos: —
- sub-scopes: —
- salidas: `listed_gain_or_loss_in_savings` (money), `listed_securities_special_levy` (money), `special_levy_applies` (boolean)

### `Alava_scale` — `src/ccaa/2026/alava/alava_scale.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`AlavaGeneralScale`**

- entradas: `business_gains_in_positive_net_income` (money), `business_loss_offset` (money), `business_losses_already_deducted` (money), `corporate_tax_rate` (decimal), `general_taxable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `business_tax_reduction` (money), `general_average_tax_rate` (optional of decimal), `general_gross_tax` (money), `general_scale` (list of Fiscal_math.ScaleBracket)

**`AlavaSavingsScale`**

- entradas: `savings_taxable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `savings_average_tax_rate` (optional of decimal), `savings_gross_tax` (money), `savings_scale` (list of Fiscal_math.ScaleBracket)

### `Alava_settlement` — `src/ccaa/2026/alava/alava_settlement.catala_en.md`

Dependencias: —

#### Scopes

**`AlavaSettlement`**

- entradas: `acquired_residence_during_period` (boolean), `instalment_payments` (money), `net_tax` (money), `non_resident_tax_paid_on_residence_change` (money), `payments_on_account` (money), `residence_change_withholdings_and_payments` (money), `special_withholdings` (money), `withholdings` (money)
- internos: —
- sub-scopes: —
- salidas: `differential_tax` (money), `total_payments_on_account` (money)

**`AlavaTaxLiability`**

- entradas: `age_deduction` (money), `descendants_deduction` (money), `disability_or_dependency_deduction` (money), `gross_tax` (money), `other_admissible_deductions` (money), `pending_descendant_deductions` (list of AlavaPendingDescendantDeduction), `taxpayer_age` (integer), `widowhood_deduction` (money)
- internos: —
- sub-scopes: —
- salidas: `eligible_prior_descendant_deduction` (money), `net_tax` (money), `total_deductions` (money)

#### Estructuras

**`AlavaPendingDescendantDeduction`**

- datos: `amount` (money), `origin_year` (integer)

### `Alava_social_security_reductions` — `src/ccaa/2026/alava/alava_social_security_reductions.catala_en.md`

Dependencias: —

#### Scopes

**`AlavaSocialSecurityReductions`**

- entradas: `capital_benefit_limited_contributions` (money), `disability_plans` (list of AlavaDisabilityPlan), `employment_contributions` (money), `entrepreneur_contributions` (money), `integrated_capital_benefit_limit` (money), `personal_contributions` (money), `prior_employment_excess` (money), `prior_personal_excess` (money), `prior_self_employed_excess` (money), `prior_spouse_excess` (money), `proportional_contributions` (boolean), `retired_at_accrual` (boolean), `retired_before_period` (boolean), `self_employed_contributions` (money), `spouse_contributions` (money), `spouse_general_income` (money), `spouse_retired_at_accrual` (boolean), `spouse_retired_before_period` (boolean)
- internos: —
- sub-scopes: —
- salidas: `disabled_person_reduction` (money), `employment_plan_reduction` (money), `personal_plan_reduction` (money), `social_security_reduction` (money), `spouse_reduction` (money)

#### Estructuras

**`AlavaDisabilityPlan`**

- datos: `beneficiary_contributions` (money), `beneficiary_is_taxpayer` (boolean), `mental_percentage` (decimal), `physical_or_sensory_percentage` (decimal), `qualified_contributor_and_beneficiary` (boolean), `representative_guardianship` (boolean), `taxpayer_contribution` (money), `total_eligible_third_party_contributions` (money)

### `Alava_taxable_base` — `src/ccaa/2026/alava/alava_taxable_base.catala_en.md`

Dependencias: —

#### Scopes

**`AlavaTaxableBase`**

- entradas: `disabled_person_reduction` (money), `general_tax_base` (money), `judicial_non_child_alimony_paid` (money), `judicial_spousal_pension_paid` (money), `prior_years_negative_general_taxable_base` (money), `savings_tax_base` (money), `social_security_reduction` (money)
- internos: —
- sub-scopes: —
- salidas: `applied_social_security_reduction` (money), `compensatory_pension_and_alimony_reduction` (money), `general_pension_reduction` (money), `general_taxable_base` (money), `general_taxable_base_before_offset` (money), `savings_pension_reduction` (money), `savings_taxable_base` (money), `unused_negative_general_taxable_base` (money)

### `Andalucia_birth_and_adoption_deductions` — `src/ccaa/2026/andalucia/andalucia_birth_and_adoption_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AndaluciaBirthAdoptionOrFosterDeduction`**

- entradas: `multiple_birth_adoption_or_foster_placement` (boolean), `municipality_population` (integer), `qualifying_births_adoptions_or_foster_placements` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_child` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `birth_adoption_or_foster_deduction` (money)

**`AndaluciaInternationalAdoptionDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `internationally_adopted_children_count` (integer), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `international_adoption_deduction` (money)

### `Andalucia_care_deductions` — `src/ccaa/2026/andalucia/andalucia_care_deductions.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`AndaluciaDependentCareContributionsDeduction`**

- entradas: `disabled_person_requires_third_party_assistance` (boolean), `household_family_title_holder_registered_in_andalusia` (boolean), `social_security_household_employee_contributions` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `dependent_care_contributions_deduction` (money)

**`AndaluciaDisabledPersonAssistanceDeduction`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_disabled_person` (money), `disabled_persons_generating_allowance` (integer), `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `disabled_person_assistance_deduction` (money)

**`AndaluciaHouseholdEmploymentDeduction`**

- entradas: `accrual_date` (date), `children_entitled_to_descendants_allowance` (boolean), `household_family_title_holder_registered_in_andalusia` (boolean), `social_security_household_employee_contributions` (money), `spouse_or_partner_birth_date` (optional of date), `spouse_or_partner_work_or_business_income` (boolean), `title_holder_birth_date` (date), `title_holder_work_or_business_income` (boolean)
- internos: `age_requirement_met` (boolean), `coefficient` (decimal), `maximum_deduction` (money), `spouse_or_partner_age` (optional of integer), `title_holder_age` (integer), `work_income_requirement_met` (boolean)
- sub-scopes: —
- salidas: `household_employment_deduction` (money)

### `Andalucia_company_investment_deduction` — `src/ccaa/2026/andalucia/andalucia_company_investment_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AndaluciaCompanyInvestmentDeduction`**

- entradas: `general_investment_base` (money), `requirements_met` (boolean), `university_or_research_center_investment_base` (money)
- internos: `general_deduction` (decimal), `university_or_research_center_deduction` (decimal)
- sub-scopes: —
- salidas: `company_investment_deduction` (money)

### `Andalucia_disability_deductions` — `src/ccaa/2026/andalucia/andalucia_disability_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AndaluciaSpouseDisabilityDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `spouse_or_partner_disability_level` (Fiscal_types.DisabilityLevel), `spouse_or_partner_files_individual_return` (boolean)
- internos: `income_limit_met` (boolean), `spouse_requirement_met` (boolean)
- sub-scopes: —
- salidas: `spouse_disability_deduction` (money)

**`AndaluciaTaxpayerDisabilityDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel)
- internos: `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `taxpayer_disability_deduction` (money)

### `Andalucia_education_deduction` — `src/ccaa/2026/andalucia/andalucia_education_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AndaluciaEducationExpensesDeduction`**

- entradas: `descendant_education_expenses` (list of money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money)
- internos: `coefficient` (decimal), `deduction_per_descendant` (list of money), `income_limit_met` (boolean), `maximum_deduction_per_descendant` (money)
- sub-scopes: —
- salidas: `education_expenses_deduction` (money)

### `Andalucia_family_deductions` — `src/ccaa/2026/andalucia/andalucia_family_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AndaluciaLargeFamilyDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_special_category` (boolean), `large_family_title` (boolean), `orphan_siblings_in_large_family` (boolean), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `base_amount` (money), `entitlement_met` (boolean), `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `large_family_deduction` (money)

**`AndaluciaSingleParentFamilyDeduction`**

- entradas: `cohabiting_ascendants_over_75_count` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `single_parent_family` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `ascendants_increment` (money), `base_amount` (money), `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `single_parent_family_deduction` (money)

### `Andalucia_housing_deductions` — `src/ccaa/2026/andalucia/andalucia_housing_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AndaluciaPrimaryResidenceInvestmentDeduction`**

- entradas: `accrual_date` (date), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `housing_investment_amounts` (money), `protected_housing` (boolean), `savings_tax_base` (money), `taxpayer_birth_date` (date)
- internos: `age_requirement_met` (boolean), `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction_base` (money), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `primary_residence_investment_deduction` (money)

**`AndaluciaPrimaryResidenceRentDeduction`**

- entradas: `accrual_date` (date), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `landlord_tax_identification_number_provided` (boolean), `rent_deduction_base` (money), `savings_tax_base` (money), `taxpayer_birth_date` (date), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `victim_of_domestic_violence` (boolean), `victim_of_terrorism_or_affected_person` (boolean)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money), `subjective_requirement_met` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `primary_residence_rent_deduction` (money)

### `Andalucia_legal_defence_and_donations_deductions` — `src/ccaa/2026/andalucia/andalucia_legal_defence_and_donations_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AndaluciaEcologicalDonationsDeduction`**

- entradas: `ecological_donations_amount` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `ecological_donations_deduction` (money)

**`AndaluciaLegalDefenceExpensesDeduction`**

- entradas: `legal_defence_expenses` (money)
- internos: `maximum_deduction` (money)
- sub-scopes: —
- salidas: `legal_defence_expenses_deduction` (money)

### `Andalucia_minimum` — `src/ccaa/2026/andalucia/andalucia_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`AndaluciaAscendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`AndaluciaDescendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`AndaluciaDisabilityAllowance`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`AndaluciaPersonalAndFamilyAllowance`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`AndaluciaTaxpayerAllowance`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Andalucia_scale` — `src/ccaa/2026/andalucia/andalucia_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`AndaluciaGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`AndaluciaGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `AndaluciaGeneralScale`), `minimum_allocation_scope` (scope `AndaluciaMinimumAllocation`), `savings_scale_scope` (scope `AndaluciaSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`AndaluciaMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`AndaluciaSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Andalucia_sport_veterinary_and_celiac_deductions` — `src/ccaa/2026/andalucia/andalucia_sport_veterinary_and_celiac_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AndaluciaCeliacDiseaseFamilyDeduction`**

- entradas: `celiac_family_members_count` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_member` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `celiac_disease_family_deduction` (money)

**`AndaluciaSportAndPhysicalActivityDeduction`**

- entradas: `sport_activity_fees` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `sport_and_physical_activity_deduction` (money)

**`AndaluciaVeterinaryExpensesDeduction`**

- entradas: `accrual_date` (date), `animal_acquisition_or_adoption_date` (date), `animal_adopted` (boolean), `assistance_dog` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `veterinary_expenses_paid_in_qualifying_period` (money)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money), `qualifying_expense_period_met` (boolean)
- sub-scopes: —
- salidas: `veterinary_expenses_deduction` (money)

### `Andalucia_tax_liability` — `src/ccaa/2026/andalucia/andalucia_tax_liability.catala_en.md`

Dependencias: `Andalucia_scale`, `Fiscal_types`

#### Scopes

**`AndaluciaTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `regional_deductions_total` (money), `regional_half_of_article_68_deductions` (money), `regional_net_tax_liability_before_floor` (money)
- sub-scopes: `gross_tax_scope` (scope `Andalucia_scale.AndaluciaGrossTax`)
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `Aragon_adoption_and_first_child_deductions` — `src/ccaa/2026/aragon/aragon_adoption_and_first_child_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonFirstAndSecondChildRuralDeduction`**

- entradas: `born_or_adopted_children` (list of AragonBirthOrAdoptionChild), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `resided_in_small_municipality` (boolean), `savings_tax_base` (money)
- internos: `deduction_per_child` (money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `first_and_second_child_rural_deduction` (money)

**`AragonInternationalAdoptionDeduction`**

- entradas: `adopted_children` (list of AragonBirthOrAdoptionChild), `differentiated_taxation_regime` (boolean)
- internos: `deduction_per_child` (money)
- sub-scopes: —
- salidas: `international_adoption_deduction` (money)

#### Estructuras

**`AragonBirthOrAdoptionChild`**

- datos: `birth_ordinal` (integer), `taxpayers_sharing_deduction` (integer)

### `Aragon_birth_and_disability_deductions` — `src/ccaa/2026/aragon/aragon_birth_and_disability_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonDisabledChildBirthDeduction`**

- entradas: `children_with_disability` (list of AragonBornOrAdoptedChild), `differentiated_taxation_regime` (boolean)
- internos: `deduction_per_child` (money)
- sub-scopes: —
- salidas: `disabled_child_birth_deduction` (money)

**`AragonThirdOrLaterChildDeduction`**

- entradas: `children_from_third_onward` (list of AragonBornOrAdoptedChild), `descendants_allowance` (money), `differentiated_taxation_regime` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayer_personal_allowance` (money)
- internos: `deduction_per_child` (money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `third_or_later_child_deduction` (money)

#### Estructuras

**`AragonBornOrAdoptedChild`**

- datos: `disability_level` (Fiscal_types.DisabilityLevel), `taxpayers_sharing_deduction` (integer)

### `Aragon_childcare_deduction` — `src/ccaa/2026/aragon/aragon_childcare_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonChildcareDeduction`**

- entradas: `descendants` (list of AragonChildcareExpense), `differentiated_taxation_regime` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_taxable_base` (money), `savings_tax_base` (money), `savings_taxable_base` (money)
- internos: `deduction_per_child` (money), `income_limit_met` (boolean), `maximum_deduction_per_child` (money)
- sub-scopes: —
- salidas: `childcare_deduction` (money)

#### Estructuras

**`AragonChildcareExpense`**

- datos: `child_turns_three_in_period` (boolean), `custody_expense` (money), `taxpayers_sharing_deduction` (integer)

### `Aragon_dependent_care_deduction` — `src/ccaa/2026/aragon/aragon_dependent_care_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonDependentCareDeduction`**

- entradas: `dependents` (list of AragonDependentPerson), `descendants_allowance` (money), `differentiated_taxation_regime` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayer_personal_allowance` (money)
- internos: `deduction_per_dependent` (money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `dependent_care_deduction` (money)

#### Estructuras

**`AragonDependentPerson`**

- datos: `annual_income_excluding_exempt` (money), `cohabitation_months` (integer), `taxpayers_sharing_deduction` (integer)

### `Aragon_depopulation_residence_deduction` — `src/ccaa/2026/aragon/aragon_depopulation_residence_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonDepopulationResidenceDeduction`**

- entradas: `contributors_meeting_requirements` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_taxable_base` (money), `savings_tax_base` (money), `savings_taxable_base` (money)
- internos: `deduction_per_contributor` (money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `depopulation_residence_deduction` (money)

### `Aragon_ecological_and_research_donations_deduction` — `src/ccaa/2026/aragon/aragon_ecological_and_research_donations_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonEcologicalAndResearchDonationsDeduction`**

- entradas: `donations_to_eligible_entities` (money), `regional_gross_tax` (money)
- internos: `coefficient` (decimal), `donation_deduction` (money), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `ecological_and_research_donations_deduction` (money)

### `Aragon_investment_deductions` — `src/ccaa/2026/aragon/aragon_investment_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonMABExpansionInvestmentDeduction`**

- entradas: `investment_in_mab_expansion_segment` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `mab_expansion_investment_deduction` (money)

**`AragonNewCompanyInvestmentDeduction`**

- entradas: `investment_exceeding_state_maximum_base` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `new_company_investment_deduction` (money)

**`AragonSocialEconomyInvestmentDeduction`**

- entradas: `social_economy_contributions` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `social_economy_investment_deduction` (money)

### `Aragon_rent_deductions` — `src/ccaa/2026/aragon/aragon_rent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonDacionEnPagoRentDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `rent_paid_after_dacion_en_pago` (money), `savings_tax_base` (money)
- internos: `coefficient` (decimal), `eligible_base` (money), `income_limit_met` (boolean), `maximum_deduction_base` (money)
- sub-scopes: —
- salidas: `dacion_en_pago_rent_deduction` (money)

**`AragonSocialHousingRentDeduction`**

- entradas: `general_taxable_base` (money), `regional_general_gross_tax` (money), `rental_general_taxable_base` (money)
- internos: `coefficient` (decimal), `deduction_base` (money), `rental_share` (decimal)
- sub-scopes: —
- salidas: `social_housing_rent_deduction` (money)

### `Aragon_rural_housing_deductions` — `src/ccaa/2026/aragon/aragon_rural_housing_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonRuralHousingDeduction`**

- entradas: `accrual_date` (date), `descendants_allowance` (money), `differentiated_taxation_regime` (boolean), `eligible_housing_amount` (money), `filing_mode` (Fiscal_types.FilingMode), `first_home` (boolean), `general_tax_base` (money), `located_in_rural_nucleus` (boolean), `savings_tax_base` (money), `taxpayer_birth_date` (date), `taxpayer_personal_allowance` (money)
- internos: `coefficient` (decimal), `eligible_base` (money), `income_limit_met` (boolean), `maximum_deduction_base` (money), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `rural_housing_deduction` (money)

**`AragonTerrorismVictimHousingDeduction`**

- entradas: `eligible_housing_purchase_amount` (money), `protected_new_housing_for_primary_residence` (boolean), `victim_or_preferential_claimant` (boolean)
- internos: `coefficient` (decimal), `eligible_base` (money), `maximum_deduction_base` (money)
- sub-scopes: —
- salidas: `terrorism_victim_housing_deduction` (money)

### `Aragon_scale` — `src/ccaa/2026/aragon/aragon_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`AragonGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `personal_and_family_allowance` (money), `regional_minimum_in_general_base` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`AragonGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `AragonGeneralScale`), `minimum_allocation_scope` (scope `AragonMinimumAllocation`), `savings_scale_scope` (scope `AragonSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`AragonMinimumAllocation`**

- entradas: `general_taxable_base` (money), `personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`AragonSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Aragon_school_materials_deduction` — `src/ccaa/2026/aragon/aragon_school_materials_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonSchoolMaterialsDeduction`**

- entradas: `descendants` (list of AragonSchoolMaterialsExpense), `differentiated_taxation_regime` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `savings_tax_base` (money)
- internos: `access_limit_met` (boolean), `income_sum` (money), `maximum_deduction_per_descendant` (money)
- sub-scopes: —
- salidas: `school_materials_deduction` (money)

#### Estructuras

**`AragonSchoolMaterialsExpense`**

- datos: `deductible_expense` (money), `public_scholarship_for_same_expenses` (money)

### `Aragon_senior_and_transport_deductions` — `src/ccaa/2026/aragon/aragon_senior_and_transport_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonOver70Deduction`**

- entradas: `accrual_date` (date), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `obtains_employment_or_business_income` (boolean), `savings_tax_base` (money), `taxpayer_birth_date` (date)
- internos: `income_limit_met` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `over_70_deduction` (money)

**`AragonTransportPassDeduction`**

- entradas: `deduction_in_force` (boolean), `transport_pass_expenses` (money)
- internos: `maximum_deduction` (money)
- sub-scopes: —
- salidas: `transport_pass_deduction` (money)

### `Aragon_support_classes_and_autonomy_training_deductions` — `src/ccaa/2026/aragon/aragon_support_classes_and_autonomy_training_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AragonAutonomyTrainingDeduction`**

- entradas: `descendants` (list of AragonDescendantTrainingExpense), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `savings_tax_base` (money)
- internos: `access_limit_met` (boolean), `coefficient` (decimal), `income_sum` (money), `maximum_deduction_per_descendant` (money)
- sub-scopes: —
- salidas: `autonomy_training_deduction` (money)

**`AragonSupportClassesDeduction`**

- entradas: `descendants` (list of AragonDescendantTrainingExpense), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `savings_tax_base` (money)
- internos: `access_limit_met` (boolean), `coefficient` (decimal), `income_sum` (money), `maximum_deduction_per_descendant` (money)
- sub-scopes: —
- salidas: `support_classes_deduction` (money)

#### Estructuras

**`AragonDescendantTrainingExpense`**

- datos: `deductible_expense` (money), `public_aid_for_same_expenses` (money)

### `Aragon_tax_liability` — `src/ccaa/2026/aragon/aragon_tax_liability.catala_en.md`

Dependencias: `Aragon_scale`, `Fiscal_types`

#### Scopes

**`AragonTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `general_base_regional_gross_tax` (money), `regional_deductions` (list of money), `savings_base_regional_gross_tax` (money)
- internos: `regional_deductions_total` (money), `regional_half_of_article_68_deductions` (money), `regional_net_tax_liability_before_floor` (money)
- sub-scopes: —
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `Asturias_birth_and_adoption_deductions` — `src/ccaa/2026/asturias/asturias_birth_and_adoption_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasDepopulationBirthDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `residence_in_depopulation_risk_council` (boolean), `savings_tax_base` (money), `second_and_later_children_born` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `depopulation_birth_deduction` (money)

**`AsturiasInternationalAdoptionDeduction`**

- entradas: `internationally_adopted_children` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `sharing_share` (decimal)
- sub-scopes: —
- salidas: `international_adoption_deduction` (money)

**`AsturiasMultipleBirthDeduction`**

- entradas: `multiple_birth_children` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `sharing_share` (decimal)
- sub-scopes: —
- salidas: `multiple_birth_deduction` (money)

### `Asturias_childcare_deductions` — `src/ccaa/2026/asturias/asturias_childcare_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasChildcareDeduction`**

- entradas: `childcare_expenses` (list of AsturiasChildcareExpense), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `residence_in_depopulation_risk_council` (boolean), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_descendant` (list of decimal), `deduction_percentage` (decimal), `income_limit_met` (boolean), `maximum_per_descendant` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `childcare_deduction` (money)

**`AsturiasDescendantCareDeduction`**

- entradas: `descendant_qualifying_months` (list of integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_descendant` (list of decimal), `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `descendant_care_deduction` (money)

#### Estructuras

**`AsturiasChildcareExpense`**

- datos: `deductible_expense` (money), `qualifying_months` (integer), `regional_aid_for_same_care` (money)

### `Asturias_company_investment_deduction` — `src/ccaa/2026/asturias/asturias_company_investment_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasCompanyInvestmentDeduction`**

- entradas: `company_investment_requirements_met` (boolean), `investment_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `company_investment_deduction` (money)

### `Asturias_descendants_minimum` — `src/ccaa/2026/asturias/asturias_descendants_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`AsturiasDescendantsMinimum`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `amount_per_descendant` (list of decimal), `descendant_ages` (list of integer), `increase_per_descendant` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

### `Asturias_disability_minimum` — `src/ccaa/2026/asturias/asturias_disability_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`AsturiasDisabilityMinimum`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `taxpayer_requires_assistance_or_reduced_mobility` (boolean)
- internos: `relative_amounts` (list of decimal), `taxpayer_amount` (decimal), `taxpayer_assistance_increase` (decimal)
- sub-scopes: —
- salidas: `regional_disability_allowance` (money)

### `Asturias_emancipation_and_vital_expenses_deductions` — `src/ccaa/2026/asturias/asturias_emancipation_and_vital_expenses_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasEmancipationDeduction`**

- entradas: `emancipation_expenses` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayer_age_at_emancipation` (integer)
- internos: `annual_cap` (money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `emancipation_deduction` (money)

**`AsturiasVitalExpensesDeduction`**

- entradas: `general_tax_base` (money), `savings_tax_base` (money), `vital_expenses` (money), `youngest_completed_age_in_period` (integer)
- internos: `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `vital_expenses_deduction` (money)

### `Asturias_family_deductions` — `src/ccaa/2026/asturias/asturias_family_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasLargeFamilyDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_category` (AsturiasLargeFamilyCategory), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer), `two_children_household_without_title` (boolean)
- internos: `income_limit_met` (boolean), `income_limit_required` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `large_family_deduction` (money)

**`AsturiasSingleParentFamilyDeduction`**

- entradas: `cohabitation_days_with_descendants` (integer), `exempt_food_annuities` (money), `general_tax_base` (money), `savings_tax_base` (money), `shared_custody` (boolean)
- internos: `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `single_parent_family_deduction` (money)

#### Enumeraciones

**`AsturiasLargeFamilyCategory`**

- variantes: `General`, `Special`

### `Asturias_forest_certification_deduction` — `src/ccaa/2026/asturias/asturias_forest_certification_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasForestCertificationDeduction`**

- entradas: `investment_amount` (money), `public_subsidies_for_certification` (money), `taxpayers_sharing_deduction` (integer)
- internos: `deduction_base` (decimal), `maximum_deduction` (decimal), `maximum_deduction_base` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `forest_certification_deduction` (money)

### `Asturias_foster_care_deductions` — `src/ccaa/2026/asturias/asturias_foster_care_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasFamilyFosterCareDeduction`**

- entradas: `fostered_minors_cohabitation_days` (list of integer), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_minor` (list of decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `family_foster_care_deduction` (money)

**`AsturiasNonRemuneratedFosterCareDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `fostered_elderly_cohabitation_days` (list of integer), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `entitled_persons` (integer), `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `non_remunerated_foster_care_deduction` (money)

### `Asturias_home_acquisition_deductions` — `src/ccaa/2026/asturias/asturias_home_acquisition_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasDisabledHousingDeduction`**

- entradas: `amounts_paid` (money), `qualifying_disability_requirement_met` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `deduction_base` (decimal), `maximum_deduction_base` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `disabled_housing_deduction` (money)

**`AsturiasProtectedHousingDeduction`**

- entradas: `eligible_expenditure` (money), `first_year_of_acquisition_or_rehabilitation` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `annual_cap` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `protected_housing_deduction` (money)

### `Asturias_housing_and_vehicle_deductions` — `src/ccaa/2026/asturias/asturias_housing_and_vehicle_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasCollectiveHousingDeduction`**

- entradas: `amounts_paid` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `home_value` (money), `large_or_single_parent_family_member` (boolean), `residence_in_depopulation_risk_council` (boolean), `savings_tax_base` (money), `taxpayer_up_to_35_years` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `deduction_base` (decimal), `deduction_percentage` (decimal), `income_limit_met` (boolean), `maximum_deduction_base` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `collective_housing_deduction` (money)

**`AsturiasElectricVehicleDeduction`**

- entradas: `acquisition_within_deduction_period` (boolean), `public_aid_for_vehicle` (money), `vehicle_purchase_amount` (money)
- internos: `deduction_base` (decimal), `maximum_deduction_base` (decimal)
- sub-scopes: —
- salidas: `electric_vehicle_deduction` (money)

### `Asturias_qualification_and_relocation_deductions` — `src/ccaa/2026/asturias/asturias_qualification_and_relocation_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasRelocationDeduction`**

- entradas: `highly_qualified_work` (boolean), `relocation_expenses` (money), `relocation_period_applies` (boolean)
- internos: `annual_cap` (money)
- sub-scopes: —
- salidas: `relocation_deduction` (money)

**`AsturiasTrainingExpensesDeduction`**

- entradas: `qualifying_training_expenses` (money), `training_requirements_met` (boolean)
- internos: —
- sub-scopes: —
- salidas: `training_expenses_deduction` (money)

### `Asturias_rent_deductions` — `src/ccaa/2026/asturias/asturias_rent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasLeaseManagementExpensesDeduction`**

- entradas: `eligible_lease_expenses` (money), `social_sustainability_price_lease` (boolean)
- internos: —
- sub-scopes: —
- salidas: `lease_management_expenses_deduction` (money)

**`AsturiasRentDeduction`**

- entradas: `enhanced_rate_condition_met` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `rent_paid` (money), `residence_in_depopulation_risk_council` (boolean), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `annual_cap` (money), `deduction_before_sharing` (decimal), `deduction_percentage` (decimal), `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `rent_deduction` (money)

### `Asturias_scale` — `src/ccaa/2026/asturias/asturias_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`AsturiasGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`AsturiasGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_ascendants_minimum` (money), `regional_descendants_minimum` (money), `regional_disability_minimum` (money), `regional_taxpayer_minimum` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `AsturiasGeneralScale`), `minimum_allocation_scope` (scope `AsturiasMinimumAllocation`), `savings_scale_scope` (scope `AsturiasSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_personal_and_family_allowance` (money), `regional_savings_gross_tax` (money)

**`AsturiasMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`AsturiasSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Asturias_school_materials_deduction` — `src/ccaa/2026/asturias/asturias_school_materials_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasSchoolMaterialsDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `savings_tax_base` (money), `school_expenses` (list of AsturiasSchoolExpense), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_descendant` (list of decimal), `income_limit_met` (boolean), `maximum_per_descendant` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `school_materials_deduction` (money)

#### Estructuras

**`AsturiasSchoolExpense`**

- datos: `deductible_expense` (money), `scholarships_for_same_expense` (money)

### `Asturias_selfemployment_and_transport_deductions` — `src/ccaa/2026/asturias/asturias_selfemployment_and_transport_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasNewSelfEmploymentDeduction`**

- entradas: `entitled_taxpayers` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money)
- internos: `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `new_self_employment_deduction` (money)

**`AsturiasPublicTransportDeduction`**

- entradas: `descendants_studying_outside_council_expenses` (list of money), `entitled_taxpayers` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `transport_pass_expenses` (money)
- internos: `descendant_increments` (list of decimal), `income_limit_met` (boolean), `transport_pass_limit` (decimal)
- sub-scopes: —
- salidas: `public_transport_deduction` (money)

### `Asturias_subsidy_and_celiac_deductions` — `src/ccaa/2026/asturias/asturias_subsidy_and_celiac_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasAlsSubsidyDeduction`**

- entradas: `regional_general_average_tax_rate` (optional of decimal), `subsidy_integrated_in_general_base` (money)
- internos: `applicable_rate` (decimal)
- sub-scopes: —
- salidas: `als_subsidy_deduction` (money)

**`AsturiasCeliacDeduction`**

- entradas: `celiac_family_members` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `celiac_deduction` (money)

### `Asturias_tax_liability` — `src/ccaa/2026/asturias/asturias_tax_liability.catala_en.md`

Dependencias: `Asturias_scale`, `Fiscal_types`

#### Scopes

**`AsturiasTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `regional_deductions_total` (decimal), `regional_half_of_article_68_deductions` (decimal), `regional_net_tax_liability_before_floor` (decimal)
- sub-scopes: `gross_tax_scope` (scope `Asturias_scale.AsturiasGrossTax`)
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `Asturias_taxpayer_and_ascendants_minimum` — `src/ccaa/2026/asturias/asturias_taxpayer_and_ascendants_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`AsturiasAscendantsMinimum`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `amount_per_ascendant` (list of decimal), `ascendant_ages` (list of integer)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`AsturiasTaxpayerMinimum`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_minimum` (money)

### `Asturias_work_accident_descendants_deduction` — `src/ccaa/2026/asturias/asturias_work_accident_descendants_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AsturiasWorkAccidentDescendantsDeduction`**

- entradas: `entitled_descendants` (integer), `other_parent_death_by_work_accident` (boolean)
- internos: —
- sub-scopes: —
- salidas: `work_accident_descendants_deduction` (money)

### `Bizkaia_age_deduction` — `src/ccaa/2026/bizkaia/bizkaia_age_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaAgeDeduction`**

- entradas: `joint_filing_elected` (boolean), `tax_base` (money), `taxpayer_age` (integer)
- internos: —
- sub-scopes: —
- salidas: `age_deduction` (money)

**`BizkaiaWidowhoodDeduction`**

- entradas: `tax_base` (money), `widow_or_widower` (boolean)
- internos: —
- sub-scopes: —
- salidas: `widowhood_deduction` (money)

### `Bizkaia_ascendants_and_disability_deduction` — `src/ccaa/2026/bizkaia/bizkaia_ascendants_and_disability_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaAscendantsDeduction`**

- entradas: `ascendants` (list of BizkaiaAscendant), `descendants_sharing_the_deduction` (integer), `minimum_wage` (money)
- internos: `deductible_ascendants` (list of BizkaiaAscendant)
- sub-scopes: —
- salidas: `ascendants_deduction` (money)

**`BizkaiaDisabilityOrDependencyDeduction`**

- entradas: `deduction_applied_by_the_disabled_person` (boolean), `disabled_relatives` (list of BizkaiaDisabledRelative), `minimum_wage` (money), `taxpayers_sharing_the_deduction` (integer)
- internos: `deductible_disabled_relatives` (list of BizkaiaDisabledRelative)
- sub-scopes: —
- salidas: `disability_or_dependency_deduction` (money)

#### Estructuras

**`BizkaiaAscendant`**

- datos: `coexists_all_year_or_lives_in_a_residence` (boolean), `files_own_tax_return` (boolean), `income_above_minimum_wage` (boolean), `shares_family_unit_with_high_income` (boolean)

**`BizkaiaDisabledRelative`**

- datos: `age` (integer), `coexists_with_taxpayer` (boolean), `dependency_degree` (BizkaiaDependencyDegree), `disability_level` (Fiscal_types.DisabilityLevel), `income_above_twice_minimum_wage` (boolean), `relation` (BizkaiaRelativeRelation)

#### Enumeraciones

**`BizkaiaDependencyDegree`**

- variantes: `NoDependency`, `ModerateDependency`, `SevereDependency`, `GreatDependency`

**`BizkaiaRelativeRelation`**

- variantes: `SpouseOrPartner`, `Descendant`, `Ascendant`, `CollateralUpToFourthDegree`, `CohabitingPersonOver65`

### `Bizkaia_benefit_in_kind` — `src/ccaa/2026/bizkaia/bizkaia_benefit_in_kind.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaBenefitInKindValuation`**

- entradas: `cost_for_the_payer` (money), `electric_or_fuel_cell_vehicle` (boolean), `employee_lives_in_the_same_property` (boolean), `housing_consumption_costs` (money), `housing_cost_for_the_payer` (money), `kind` (BizkaiaBenefitInKindKind), `legal_interest_rate` (decimal), `loan_paid_interest` (money), `loan_principal` (money), `months_of_use_for_particular_purposes` (integer), `normal_market_value` (money), `ordinary_discounts` (money), `other_gross_employment_income` (money), `particular_and_business_use` (boolean), `payer_sells_the_benefit_as_its_usual_activity` (boolean), `price_offered_to_the_public` (money), `prior_vehicle_use_valuation` (money), `property_tax_value` (money), `withholding_payment_not_passed_on` (money)
- internos: `annual_vehicle_percentage` (decimal)
- sub-scopes: —
- salidas: `benefit_in_kind_value` (money)

**`BizkaiaEstimatedIncomeValuation`**

- entradas: `family_transfer_to_close_relatives` (boolean), `legal_interest_rate` (decimal), `loan_principal` (money), `normal_market_value` (money), `property_value_for_property_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `estimated_income_value` (money)

#### Enumeraciones

**`BizkaiaBenefitInKindKind`**

- variantes: `HousingProvidedByPayer`, `HousingNotOwnedByPayer`, `VehicleDelivered`, `VehicleForUse`, `BelowLegalInterestLoan`, `LivingAndTravelExpenses`, `InsurancePremiums`, `PensionContributions`, `OtherBenefitInKind`

### `Bizkaia_business_direct_estimation` — `src/ccaa/2026/bizkaia/bizkaia_business_direct_estimation.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaDeductibleExpensesWithAmount`**

- entradas: `activity_volume_of_income` (money), `gifts_per_recipient` (money), `hospitality_expenses` (money)
- internos: —
- sub-scopes: —
- salidas: `hospitality_and_gifts_expense` (money)

**`BizkaiaSimplifiedDirectEstimation`**

- entradas: `affected_assets_gains_and_losses` (money), `income_and_expenses_before_simplified_deduction` (money), `previous_year_income_minus_expenses` (money)
- internos: —
- sub-scopes: —
- salidas: `simplified_net_income` (money), `simplified_percentage` (decimal)

**`BizkaiaVehicleExpenseLimits`**

- entradas: `amortization_percentage_applied` (decimal), `electric_vehicle` (boolean), `exclusive_use_proven` (boolean), `months_of_use_in_the_year` (integer), `vehicle_acquisition_cost` (money)
- internos: —
- sub-scopes: —
- salidas: `deductible_vehicle_expense` (money)

### `Bizkaia_business_income` — `src/ccaa/2026/bizkaia/bizkaia_business_income.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaAffectedAssets`**

- entradas: `accumulated_depreciation` (money), `asset_acquisition_value` (money), `normal_estimation_modality` (boolean), `reinvested_in_new_assets` (boolean), `sold_before_three_years_from_the_affectation` (boolean), `years_since_affectation` (integer)
- internos: —
- sub-scopes: —
- salidas: `asset_book_value` (money)

**`BizkaiaBusinessIncome`**

- entradas: `business_income_items` (list of BizkaiaBusinessIncomeItem), `first_positive_period_ordinal` (integer), `more_than_half_of_income_from_former_employer` (boolean), `primary_sector_activity` (boolean), `taxpayer_is_woman` (boolean), `volume_of_operations_previous_year` (money)
- internos: `irregular_business_share` (decimal), `taxable_business_income` (money)
- sub-scopes: —
- salidas: `net_business_income` (money), `simplified_modality_applicable` (boolean)

#### Estructuras

**`BizkaiaBusinessIncomeItem`**

- datos: `generation_period_years` (integer), `kind` (BizkaiaBusinessIncomeKind), `net_amount` (money), `notoriously_irregular` (boolean), `periodic_or_recurring` (boolean)

#### Enumeraciones

**`BizkaiaBusinessIncomeKind`**

- variantes: `OrdinaryBusinessIncome`, `IrregularBusinessIncome`

### `Bizkaia_business_investment_deductions` — `src/ccaa/2026/bizkaia/bizkaia_business_investment_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaEuropeanFundsDeduction`**

- entradas: `amounts_paid_for_fund_units` (money)
- internos: —
- sub-scopes: —
- salidas: `european_funds_deduction` (money)

**`BizkaiaNewCompanyInvestmentDeduction`**

- entradas: `contributor_taxable_base` (money), `investments` (list of BizkaiaNewCompanyInvestment), `taxpayer_is_woman` (boolean)
- internos: —
- sub-scopes: —
- salidas: `new_company_investment_deduction` (money)

**`BizkaiaWorkerParticipationDeduction`**

- entradas: `amounts_financed_by_basque_public_funds_loans` (money), `cash_paid_for_shares` (money), `taxpayer_is_woman` (boolean)
- internos: —
- sub-scopes: —
- salidas: `worker_participation_deduction` (money)

#### Estructuras

**`BizkaiaNewCompanyInvestment`**

- datos: `acquisition_value_of_shares` (money), `innovative_or_silver_economy_company` (boolean), `shares_over_25_percent_of_capital` (money)

### `Bizkaia_capital_gains` — `src/ccaa/2026/bizkaia/bizkaia_capital_gains.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaCapitalGainOrLoss`**

- entradas: `accumulated_depreciation` (money), `acquisition_expenses_and_taxes` (money), `improvements_and_investments` (money), `lucrative_acquisition_value` (money), `normal_market_value` (money), `real_acquisition_amount` (money), `real_transmission_amount` (money), `transmission_expenses_and_taxes` (money), `updating_coefficient_for_acquisition` (decimal), `updating_coefficient_for_depreciation` (decimal)
- internos: —
- sub-scopes: —
- salidas: `acquisition_value` (money), `capital_gain_or_loss` (money), `transmission_value` (money)

### `Bizkaia_capital_gains_exemptions` — `src/ccaa/2026/bizkaia/bizkaia_capital_gains_exemptions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaCapitalGainsExemption`**

- entradas: `amount_destined_to_life_annuity` (money), `capital_gain_or_loss` (money), `exemption_ground` (BizkaiaCapitalGainsExemptionGround), `legally_dependent_severe_or_great_dependency` (boolean), `reinvested_amount` (money), `taxpayer_age` (integer), `total_proceeds` (money)
- internos: `reinvestment_share` (decimal)
- sub-scopes: —
- salidas: `exempt_capital_gain` (money), `taxable_capital_gain` (money)

#### Enumeraciones

**`BizkaiaCapitalGainsExemptionGround`**

- variantes: `NoExemption`, `PrimaryResidenceOver65`, `PrimaryResidenceDependent`, `LifeAnnuityOver65`, `BusinessSharesReinvestment`, `CollectiveInvestmentReinvestment`, `PrimaryResidenceReinvestment`, `MortgageDebtCancellation`

### `Bizkaia_care_deductions` — `src/ccaa/2026/bizkaia/bizkaia_care_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaCareDeduction`**

- entradas: `contract_or_termination_days` (integer), `indefinite_home_employee_contract` (boolean), `lives_with_a_child_under_twelve` (boolean), `lives_with_a_disabled_or_dependent_relative` (boolean), `person_under_care_is_within_letters_b_or_c` (boolean), `professional_caregiver` (boolean), `taxpayer_or_spouse_earns_employment_or_business_income` (boolean), `taxpayer_or_spouse_has_recognised_disability_or_dependency` (boolean), `taxpayers_sharing_the_deduction` (integer)
- internos: —
- sub-scopes: —
- salidas: `care_deduction` (money)

**`BizkaiaCarePauseDeduction`**

- entradas: `days_in_the_year` (integer), `descendant_assimilation_by_tutela_acogimiento_or_guarda` (boolean), `full_jornada_share_of_the_legal_jornada` (decimal), `minor_is_under_four` (boolean), `multiple_birth_or_adoption` (boolean), `nine_months_registered_in_the_eighteen_previous_months` (boolean), `pause_days_in_the_period` (integer), `person_is_descendant_or_adopted` (boolean), `taxpayer_is_man` (boolean), `taxpayers_sharing_the_deduction` (integer), `worked_jornada_percentage` (decimal), `years_of_pause` (integer)
- internos: —
- sub-scopes: —
- salidas: `care_pause_deduction` (money)

**`BizkaiaReincorporationDeduction`**

- entradas: `days_in_the_year` (integer), `descendant_assimilation_by_tutela_acogimiento_or_guarda` (boolean), `minor_is_under_age` (boolean), `multiple_birth_or_adoption` (boolean), `nine_months_registered_in_the_eighteen_previous_months` (boolean), `parents_coexisting_with_the_minor` (integer), `pause_days_in_the_period` (integer), `person_is_descendant_or_adopted` (boolean), `reduced_jornada_percentage` (decimal), `reincorporated_within_the_window` (boolean), `reincorporation_jornada_percentage` (decimal), `taxpayer_is_woman` (boolean), `twelve_months_without_paid_activity` (boolean), `years_of_pause` (integer)
- internos: —
- sub-scopes: —
- salidas: `reincorporation_deduction` (money)

### `Bizkaia_deduction_carryforward` — `src/ccaa/2026/bizkaia/bizkaia_deduction_carryforward.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaDeductionCarryforward`**

- entradas: `available_gross_tax` (money), `pending_descendants_deduction` (money), `pending_housing_deduction` (money), `pending_rent_deduction` (money), `taxpayer_age` (integer)
- internos: —
- sub-scopes: —
- salidas: `applicable_pending_deductions` (money)

### `Bizkaia_descendants_deduction` — `src/ccaa/2026/bizkaia/bizkaia_descendants_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaDescendantsAlimonyDeduction`**

- entradas: `descendants` (list of BizkaiaDescendant)
- internos: —
- sub-scopes: —
- salidas: `alimony_deduction` (money)

**`BizkaiaDescendantsDeduction`**

- entradas: `ascendants_sharing_the_deduction` (integer), `descendants` (list of BizkaiaDescendant), `minimum_wage` (money)
- internos: `deductible_descendants` (list of BizkaiaDescendant)
- sub-scopes: —
- salidas: `descendant_ordinal_amount` (money), `descendants_deduction` (money)

#### Estructuras

**`BizkaiaDescendant`**

- datos: `age` (integer), `alimony_ordinal_amount` (money), `alimony_paid` (money), `coexists_with_taxpayer` (boolean), `files_own_tax_return` (boolean), `generates_disability_deduction` (boolean), `income_above_minimum_wage` (boolean), `shares_family_unit_with_high_income` (boolean)

### `Bizkaia_double_taxation_and_dues_deductions` — `src/ccaa/2026/bizkaia/bizkaia_double_taxation_and_dues_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaDoubleTaxationDeduction`**

- entradas: `employment_income_gross_tax` (money), `exclusive_functions_abroad` (boolean), `foreign_income` (money), `general_average_tax_rate` (optional of decimal), `income_taxed_in_the_savings_base` (boolean), `more_than_183_days_abroad` (boolean), `savings_average_tax_rate` (optional of decimal), `tax_paid_abroad` (money), `total_gross_tax` (money), `work_abroad_exemption_applied` (boolean)
- internos: `foreign_income_average_rate_limit` (money)
- sub-scopes: —
- salidas: `double_taxation_deduction` (money)

**`BizkaiaUnionAndPartyDuesDeduction`**

- entradas: `included_in_informative_returns` (boolean), `party_dues_and_contributions_paid` (money), `union_dues_paid` (money)
- internos: —
- sub-scopes: —
- salidas: `union_and_party_dues_deduction` (money)

### `Bizkaia_employment_income` — `src/ccaa/2026/bizkaia/bizkaia_employment_income.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaEmploymentGrossIncome`**

- entradas: `disability_degree_qualifies` (boolean), `employment_income_items` (list of BizkaiaEmploymentIncomeItem), `first_contribution_more_than_two_years_ago` (boolean), `more_than_eight_years_since_first_premium` (boolean), `premiums_more_than_five_years_ago` (boolean), `premiums_more_than_two_years_ago` (boolean), `regulatory_limit_per_generation_year` (money), `taxpayer_age` (integer)
- internos: `irregular_share` (decimal)
- sub-scopes: —
- salidas: `gross_employment_income` (money), `integrating_amount` (decimal), `reduced_integration_excess` (money)

#### Estructuras

**`BizkaiaEmploymentIncomeItem`**

- datos: `generation_period_years` (integer), `gross_amount` (money), `kind` (BizkaiaEmploymentIncomeKind), `notoriously_irregular` (boolean), `periodic_or_recurring` (boolean), `stock_option_exercise` (boolean)

#### Enumeraciones

**`BizkaiaEmploymentIncomeKind`**

- variantes: `IrregularEmploymentIncome`, `CapitalFormBenefit`, `CollectiveInsuranceCapitalForm`, `StockOptionExercise`

### `Bizkaia_employment_net` — `src/ccaa/2026/bizkaia/bizkaia_employment_net.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaEmploymentNetIncome`**

- entradas: `disability_level` (Fiscal_types.DisabilityLevel), `gross_employment_income` (money), `mandatory_political_organization_contributions` (money), `non_employment_income_in_tax_base` (money), `public_office_is_main_income_source` (boolean), `reduced_mobility` (boolean), `social_security_contributions` (money)
- internos: `bonus_base` (money), `bonus_percentage_increase` (decimal)
- sub-scopes: —
- salidas: `employment_bonus` (money), `net_employment_income` (money)

### `Bizkaia_energy_and_vehicle_deductions` — `src/ccaa/2026/bizkaia/bizkaia_energy_and_vehicle_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaChargingPointDeduction`**

- entradas: `amounts_paid_per_installation` (list of money), `exempt_subsidies` (money)
- internos: —
- sub-scopes: —
- salidas: `charging_point_deduction` (money)

**`BizkaiaElectricVehicleDeduction`**

- entradas: `acquisition_value` (money), `exempt_subsidies` (money), `motorcycle_category` (boolean), `vehicle_scrapped` (boolean)
- internos: `vehicle_deduction_base` (money)
- sub-scopes: —
- salidas: `electric_vehicle_deduction` (money)

**`BizkaiaEnergyEfficiencyDeduction`**

- entradas: `amounts_paid_for_works` (money), `community_participation_coefficient` (decimal), `energy_project_eligible` (boolean), `exempt_subsidies` (money)
- internos: —
- sub-scopes: —
- salidas: `energy_efficiency_deduction` (money)

### `Bizkaia_exempt_income` — `src/ccaa/2026/bizkaia/bizkaia_exempt_income.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaExemptIncome`**

- entradas: `exempt_income_items` (list of BizkaiaExemptIncomeItem), `needs_assistance_of_another_person` (boolean), `permanently_unable_for_any_occupation` (boolean)
- internos: `damages_insurance_limit` (money)
- sub-scopes: —
- salidas: `taxable_excess` (money), `total_exempt_amount` (money)

#### Estructuras

**`BizkaiaExemptIncomeItem`**

- datos: `amount_destined_to_life_annuity` (money), `gross_amount` (money), `kind` (BizkaiaExemptIncomeKind)

#### Enumeraciones

**`BizkaiaExemptIncomeKind`**

- variantes: `SeveranceIndemnity`, `DamagesIndemnityInsurance`, `WorkPerformedAbroad`, `DividendsAndProfitShares`, `LifeAnnuityOver65`, `OtherExemptIncome`

### `Bizkaia_family_unit` — `src/ccaa/2026/bizkaia/bizkaia_family_unit.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaFamilyUnitReduction`**

- entradas: `declaration_date` (date), `exclusive_custody` (boolean), `family_unit_modality` (BizkaiaFamilyUnitModality), `joint_filing_elected` (boolean), `maintenance_borne_exclusively_by_one_parent` (boolean), `monthly_alimony_per_descendant` (money)
- internos: `monthly_alimony_threshold_met` (boolean)
- sub-scopes: —
- salidas: `joint_filing_reduction` (money), `member_of_a_single_family_unit` (boolean)

**`BizkaiaJointFilingLimits`**

- entradas: `joint_filing_elected` (boolean), `tax_base` (money), `taxpayer_age` (integer)
- internos: —
- sub-scopes: —
- salidas: `age_deduction_income_limit` (money), `housing_acquisition_annual_limit` (money), `housing_acquisition_lifetime_limit` (money)

#### Enumeraciones

**`BizkaiaFamilyUnitModality`**

- variantes: `MarriedOrRegisteredPartner`, `SingleParent`, `ExclusiveCustodyAttributedByGenderViolence`, `EconomicallyDependentChildren`

### `Bizkaia_housing_deductions` — `src/ccaa/2026/bizkaia/bizkaia_housing_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaHousingAcquisitionDeduction`**

- entradas: `acquisition_year` (boolean), `belongs_to_an_increased_percentage_collective` (boolean), `exempt_reinvestment_gain` (money), `exempt_subsidies` (money), `general_taxable_base` (money), `housing_account_deposit` (boolean), `interest_amount` (money), `investment_amount` (money), `judicially_shared_proration_coefficient` (decimal), `prior_years_deductions` (money), `savings_taxable_base` (money), `taxpayer_age` (integer)
- internos: `annual_deduction_limit` (money), `applicable_percentage` (decimal)
- sub-scopes: —
- salidas: `housing_acquisition_deduction` (money)

**`BizkaiaProtectedRehabilitationDeduction`**

- entradas: `exempt_subsidies` (money), `income_determined_under_article_32_sections_2_to_5` (boolean), `rehabilitation_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `rehabilitation_deduction` (money)

### `Bizkaia_income_integration` — `src/ccaa/2026/bizkaia/bizkaia_income_integration.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaIncomeIntegration`**

- entradas: `capital_gain_or_loss` (money), `imputed_income` (money), `net_business_income` (money), `net_employment_income` (money), `net_movable_capital_income` (money), `net_real_estate_income` (money), `prior_years_business_income_loss` (money), `prior_years_general_capital_loss` (money), `prior_years_savings_capital_loss` (money), `prior_years_savings_income_loss` (money), `savings_capital_gain_or_loss_balance` (money), `savings_income_balance` (money)
- internos: `business_income_balance` (money), `general_capital_balance` (money), `general_income_balance` (money)
- sub-scopes: —
- salidas: `general_tax_base` (money), `savings_tax_base` (money)

### `Bizkaia_protected_assets_and_rent_deductions` — `src/ccaa/2026/bizkaia/bizkaia_protected_assets_and_rent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaPrimaryResidenceRentDeduction`**

- entradas: `amounts_paid_for_rent` (money), `belongs_to_an_increased_percentage_collective` (boolean), `disability_level` (Fiscal_types.DisabilityLevel), `exempt_subsidies_for_rent` (money), `general_taxable_base` (money), `judicially_shared_proration_coefficient` (decimal), `savings_taxable_base` (money), `taxpayer_age` (integer)
- internos: —
- sub-scopes: —
- salidas: `rent_deduction` (money)

**`BizkaiaProtectedAssetsDeduction`**

- entradas: `contributions_to_protected_assets` (money)
- internos: —
- sub-scopes: —
- salidas: `protected_assets_deduction` (money)

### `Bizkaia_real_estate_income` — `src/ccaa/2026/bizkaia/bizkaia_real_estate_income.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaRealEstateIncome`**

- entradas: `real_estate_items` (list of BizkaiaRealEstateItem)
- internos: `irregular_integration_base` (decimal)
- sub-scopes: —
- salidas: `net_real_estate_income` (money), `real_estate_bonification` (money)

#### Estructuras

**`BizkaiaRealEstateItem`**

- datos: `credit_insurance_premiums` (money), `deterioration` (money), `exempt_subsidies` (money), `financing_expenses` (money), `generation_period_years` (integer), `gross_income` (money), `necessary_expenses` (money), `notoriously_irregular` (boolean), `periodic_or_recurring` (boolean), `real_right_of_use` (boolean), `use` (BizkaiaRealEstateUse)

#### Enumeraciones

**`BizkaiaRealEstateUse`**

- variantes: `HousingNotInProgrammes`, `HousingUnderUrbanLeaseAct`, `HousingInPublicProgrammes`, `HousingInTensionedMarketArea`, `OtherRealEstate`

### `Bizkaia_residence` — `src/ccaa/2026/bizkaia/bizkaia_residence.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaResidence`**

- entradas: `core_of_interests_in_bizkaia` (boolean), `days_in_alava` (integer), `days_in_basque_country` (integer), `days_in_bizkaia` (integer), `days_in_gipuzkoa` (integer), `days_in_spain` (integer), `last_declared_residence_in_bizkaia` (boolean), `share_of_tax_base_in_alava` (decimal), `share_of_tax_base_in_bizkaia` (decimal), `share_of_tax_base_in_gipuzkoa` (decimal)
- internos: —
- sub-scopes: —
- salidas: `has_habitual_residence_in_bizkaia` (boolean), `residence_rule_applied` (integer)

### `Bizkaia_savings_capital_income` — `src/ccaa/2026/bizkaia/bizkaia_savings_capital_income.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaMovableCapitalIncome`**

- entradas: `movable_capital_items` (list of BizkaiaMovableCapitalIncomeItem)
- internos: `irregular_movable_capital_share` (decimal)
- sub-scopes: —
- salidas: `movable_capital_bonification` (money), `net_movable_capital_income` (money)

#### Estructuras

**`BizkaiaMovableCapitalIncomeItem`**

- datos: `deterioration` (money), `generation_period_years` (integer), `gross_amount` (money), `head_lease_expense` (money), `kind` (BizkaiaMovableCapitalIncomeKind), `necessary_expenses` (money), `notoriously_irregular` (boolean), `periodic_or_recurring` (boolean)

#### Enumeraciones

**`BizkaiaMovableCapitalIncomeKind`**

- variantes: `OrdinaryMovableCapitalIncome`, `SubleaseIncome`, `IrregularMovableCapitalIncome`

### `Bizkaia_scale` — `src/ccaa/2026/bizkaia/bizkaia_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`BizkaiaGeneralScale`**

- entradas: `general_taxable_base` (money)
- internos: —
- sub-scopes: `progressive_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `general_average_tax_rate` (optional of decimal), `general_gross_tax` (money), `general_scale` (list of Fiscal_math.ScaleBracket)

**`BizkaiaGrossTax`**

- entradas: `general_gross_tax` (money), `listed_securities_special_levy` (money), `savings_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `gross_tax` (money)

**`BizkaiaSavingsScale`**

- entradas: `savings_taxable_base` (money)
- internos: —
- sub-scopes: `progressive_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `savings_average_tax_rate` (optional of decimal), `savings_gross_tax` (money), `savings_scale` (list of Fiscal_math.ScaleBracket)

### `Bizkaia_settlement` — `src/ccaa/2026/bizkaia/bizkaia_settlement.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaListedSecuritiesSpecialLevy`**

- entradas: `option_for_the_special_levy` (boolean), `transmission_value_of_listed_securities` (money)
- internos: —
- sub-scopes: —
- salidas: `listed_securities_special_levy` (money)

**`BizkaiaSettlement`**

- entradas: `net_tax` (money), `non_resident_tax_paid_on_residence_change` (money), `territory` (Fiscal_types.BasqueHistoricalTerritory), `withholdings_and_payments_on_account` (money)
- internos: —
- sub-scopes: —
- salidas: `differential_tax` (money), `residence_territory` (Fiscal_types.ForalTerritory)

### `Bizkaia_social_security_deductions` — `src/ccaa/2026/bizkaia/bizkaia_social_security_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaPreferenceSocialPlanDeduction`**

- entradas: `annual_gross_salary` (money), `contributions_and_employer_contributions` (money), `contributions_from_collective_bargaining_reducing_the_tax_base` (money), `taxpayer_age` (integer)
- internos: —
- sub-scopes: —
- salidas: `preference_social_plan_deduction` (money)

**`BizkaiaSelfEmployedEmploymentPlanDeduction`**

- entradas: `contribution_to_preference_social_plan` (boolean), `contributions_reducing_the_tax_base` (money), `taxpayer_age` (integer)
- internos: —
- sub-scopes: —
- salidas: `self_employed_employment_plan_deduction` (money)

### `Bizkaia_social_security_reductions` — `src/ccaa/2026/bizkaia/bizkaia_social_security_reductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaSocialSecurityReduction`**

- entradas: `disability_system_contributions_by_third_parties` (money), `disability_system_own_contributions` (money), `employer_contributions` (money), `individual_contributions` (money), `prior_years_excess_of_letter_a` (money), `prior_years_excess_of_letter_c` (money), `self_employed_employment_system_contributions` (money), `spouse_contributions` (money)
- internos: `joint_limit_available` (money)
- sub-scopes: —
- salidas: `disabled_person_reduction` (money), `social_security_reduction` (money)

### `Bizkaia_tax_liability` — `src/ccaa/2026/bizkaia/bizkaia_tax_liability.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaTaxLiability`**

- entradas: `general_scale_gross_tax` (money), `gross_tax` (money), `total_deductions` (money)
- internos: `general_scale_after_reduction` (money)
- sub-scopes: —
- salidas: `gross_tax_after_reduction` (money), `net_tax` (money)

### `Bizkaia_taxable_base` — `src/ccaa/2026/bizkaia/bizkaia_taxable_base.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BizkaiaTaxableBase`**

- entradas: `compensatory_pension_and_alimony_payments` (money), `disabled_person_reduction` (money), `general_tax_base` (money), `joint_filing_reduction` (money), `payer_and_recipient_live_together` (boolean), `prior_years_negative_general_taxable_base` (money), `savings_tax_base` (money), `social_security_reduction` (money)
- internos: `alimony_reduction_in_general_base` (money), `alimony_reduction_remainder` (money)
- sub-scopes: —
- salidas: `general_taxable_base` (money), `savings_taxable_base` (money)

### `Canarias_birth_and_large_family_deductions` — `src/ccaa/2026/canarias/canarias_birth_and_large_family_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasBirthOrAdoptionDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `newborn_children` (list of CanariasNewbornChild), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `child_deductions` (list of decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money)

**`CanariasLargeFamilyDeduction`**

- entradas: `large_family_category` (CanariasLargeFamilyCategory), `member_with_disability_at_least_65_percent` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: —
- sub-scopes: —
- salidas: `large_family_deduction` (money)

#### Estructuras

**`CanariasNewbornChild`**

- datos: `birth_order` (integer), `continuous_coexistence_since_birth` (boolean), `disability_level` (Fiscal_types.DisabilityLevel)

#### Enumeraciones

**`CanariasLargeFamilyCategory`**

- variantes: `General`, `Special`

### `Canarias_built_heritage_and_home_investment_deductions` — `src/ccaa/2026/canarias/canarias_built_heritage_and_home_investment_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasBuiltHeritageRestorationDeduction`**

- entradas: `regional_gross_tax` (money), `restoration_expenses` (money)
- internos: `deduction_before_limit` (decimal), `quota_limit` (money)
- sub-scopes: —
- salidas: `built_heritage_restoration_deduction` (money)

**`CanariasPrimaryResidenceInvestmentDeduction`**

- entradas: `general_tax_base` (money), `investment_amount` (money), `savings_tax_base` (money), `taxpayer_completed_age` (integer)
- internos: `applicable_rate` (decimal), `contributor_tax_base` (money), `limited_base` (money)
- sub-scopes: —
- salidas: `primary_residence_investment_deduction` (money)

### `Canarias_company_investment_deduction` — `src/ccaa/2026/canarias/canarias_company_investment_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasCompanyInvestmentDeduction`**

- entradas: `general_investment_amount` (money), `labour_company_or_cooperative_investment_amount` (money), `university_or_research_company_investment_amount` (money)
- internos: `general_investment_deduction` (decimal), `labour_investment_deduction` (decimal), `university_investment_deduction` (decimal)
- sub-scopes: —
- salidas: `company_investment_deduction` (money)

### `Canarias_cultural_and_nonprofit_donations` — `src/ccaa/2026/canarias/canarias_cultural_and_nonprofit_donations.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasCulturalDonationsDeduction`**

- entradas: `cultural_company_donation_base` (money), `higher_education_access_donation_base` (money), `public_administration_donation_base` (money), `regional_gross_tax` (money), `scientific_company_donation_base` (money), `technology_based_capital_contribution_base` (money), `university_or_research_donation_base` (money)
- internos: `cultural_deduction_before_limit` (decimal), `limited_donation_bases` (list of money), `quota_limit` (money)
- sub-scopes: —
- salidas: `cultural_donations_deduction` (money)

**`CanariasNonProfitDonationsDeduction`**

- entradas: `donation_recipients` (list of CanariasDonationRecipient), `general_taxable_base` (money), `savings_taxable_base` (money)
- internos: `base_scale_factor` (decimal), `contributor_taxable_base` (money), `deduction_base_limit` (money), `donations_deduction_before_limit` (decimal), `recipient_base_sum` (money)
- sub-scopes: —
- salidas: `non_profit_donations_deduction` (money)

#### Estructuras

**`CanariasDonationRecipient`**

- datos: `deduction_base` (money), `repeated_donation_to_same_entity` (boolean)

### `Canarias_deduction_limits` — `src/ccaa/2026/canarias/canarias_deduction_limits.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasAidReducedDeductionBase`**

- entradas: `exempt_public_aid_covering_expenses` (money), `gross_deductible_expenses` (money)
- internos: —
- sub-scopes: —
- salidas: `deductible_base` (money)

**`CanariasDeductionIncomeLimit`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money)
- internos: `contributor_tax_base` (money), `income_threshold` (money)
- sub-scopes: —
- salidas: `income_limit_met` (boolean)

**`CanariasDeductionsTotalLimit`**

- entradas: `regional_deductions` (list of money), `regional_gross_tax` (money)
- internos: `deductions_limit` (money), `regional_deductions_sum` (decimal)
- sub-scopes: —
- salidas: `applied_regional_deductions_total` (money)

### `Canarias_ecological_and_heritage_donations` — `src/ccaa/2026/canarias/canarias_ecological_and_heritage_donations.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasEcologicalDonationsDeduction`**

- entradas: `donation_amount` (money), `regional_gross_tax` (money)
- internos: `annual_limit` (money), `donation_deduction_before_limits` (decimal), `quota_limit` (money)
- sub-scopes: —
- salidas: `ecological_donations_deduction` (money)

**`CanariasHeritageDonationsDeduction`**

- entradas: `donation_amount` (money), `regional_gross_tax` (money)
- internos: `annual_limit` (money), `donation_deduction_before_limits` (decimal), `quota_limit` (money)
- sub-scopes: —
- salidas: `heritage_donations_deduction` (money)

### `Canarias_foster_care_and_childcare_deductions` — `src/ccaa/2026/canarias/canarias_foster_care_and_childcare_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasChildcareDeduction`**

- entradas: `childcare_expenses` (list of CanariasChildcareExpense), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money)
- internos: `childcare_amounts` (list of decimal), `income_limit_met` (boolean), `period_share` (decimal)
- sub-scopes: —
- salidas: `childcare_deduction` (money)

**`CanariasFosterCareDeduction`**

- entradas: `fostered_minors` (list of CanariasFosteredMinor)
- internos: `foster_care_amounts` (list of decimal)
- sub-scopes: —
- salidas: `foster_care_deduction` (money)

#### Estructuras

**`CanariasChildcareExpense`**

- datos: `deductible_expenses` (money), `months_meeting_requirements` (integer), `taxpayers_sharing_deduction` (integer)

**`CanariasFosteredMinor`**

- datos: `adopted_within_period` (boolean), `foster_care_days_in_period` (integer), `taxpayers_sharing_deduction` (integer)

### `Canarias_health_and_care_deductions` — `src/ccaa/2026/canarias/canarias_health_and_care_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasDisabledDependentDeduction`**

- entradas: `disabled_dependant_requires_assistance` (boolean), `disabled_dependants_count` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `household_employee_contributions` (money), `savings_tax_base` (money)
- internos: `assistance_contributions_deduction` (decimal), `dependants_deduction` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `disabled_dependent_deduction` (money)

**`CanariasHouseholdEmployeeContributionsDeduction`**

- entradas: `entitled_to_descendants_allowance` (boolean), `household_employee_contributions` (money), `receives_employment_or_business_income` (boolean), `taxpayer_completed_age` (integer), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel)
- internos: `contributions_deduction` (decimal), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `household_employee_contributions_deduction` (money)

**`CanariasIllnessExpenseDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `medical_devices_expenses` (money), `medical_expenses` (money), `savings_tax_base` (money), `taxpayer_completed_age` (integer), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel)
- internos: `annual_limit` (money), `deduction_before_limit` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `illness_expense_deduction` (money)

### `Canarias_home_works_deductions` — `src/ccaa/2026/canarias/canarias_home_works_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasDisabilityHomeAdaptationDeduction`**

- entradas: `adaptation_expenses` (money), `cohabiting_disabled_person_completed_age` (integer), `cohabiting_disabled_person_level` (Fiscal_types.DisabilityLevel), `cohabiting_disabled_person_non_exempt_income` (money), `taxpayer_completed_age` (integer), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `taxpayers_sharing_deduction_base` (integer)
- internos: `applicable_rate` (decimal), `limited_base` (money), `prorated_maximum_base` (money)
- sub-scopes: —
- salidas: `disability_home_adaptation_deduction` (money)

**`CanariasEnergyRehabilitationDeduction`**

- entradas: `regional_gross_tax` (money), `rehabilitation_expenses` (money)
- internos: `deduction_before_limit` (decimal), `limited_base` (money), `quota_limit` (money)
- sub-scopes: —
- salidas: `energy_rehabilitation_deduction` (money)

**`CanariasHousingDeductionsCap`**

- entradas: `housing_deductions` (list of money), `regional_gross_tax` (money)
- internos: `apportionment_factor` (decimal), `housing_deductions_limit` (money), `housing_deductions_sum` (decimal)
- sub-scopes: —
- salidas: `applied_housing_deductions` (list of money), `applied_housing_deductions_total` (money)

### `Canarias_landlord_expense_deductions` — `src/ccaa/2026/canarias/canarias_landlord_expense_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasRentDefaultInsuranceDeduction`**

- entradas: `insurance_premiums` (money), `monthly_rent` (money)
- internos: `deduction_before_limit` (decimal), `monthly_rent_limit_met` (boolean)
- sub-scopes: —
- salidas: `rent_default_insurance_deduction` (money)

**`CanariasRentalPropertyPreparationDeduction`**

- entradas: `rented_properties` (list of CanariasRentedPropertyExpense)
- internos: `property_deductions` (list of decimal)
- sub-scopes: —
- salidas: `rental_property_preparation_deduction` (money)

#### Estructuras

**`CanariasRentedPropertyExpense`**

- datos: `deductible_expenses` (money), `ownership_share` (decimal)

### `Canarias_minimum` — `src/ccaa/2026/canarias/canarias_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`CanariasAscendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`CanariasDescendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`CanariasDisabilityAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `taxpayer_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_disability_allowance` (money), `descendants_disability_allowance` (money), `taxpayer_disability_allowance` (money)
- sub-scopes: —
- salidas: `regional_disability_allowance` (money)

**`CanariasPersonalAndFamilyAllowance`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`CanariasTaxpayerAllowance`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `over_65_increase` (money), `over_75_increase` (money), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Canarias_personal_circumstances_deductions` — `src/ccaa/2026/canarias/canarias_personal_circumstances_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasSingleParentFamilyDeduction`**

- entradas: `cohabitation_days_in_period` (integer), `cohabits_with_other_people` (boolean), `dependent_descendants_count` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money)
- internos: `cohabitation_condition_met` (boolean), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `single_parent_family_deduction` (money)

**`CanariasTaxpayerCircumstancesDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers` (list of CanariasTaxpayerCircumstance)
- internos: `circumstance_amounts` (list of money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `taxpayer_circumstances_deduction` (money)

#### Estructuras

**`CanariasTaxpayerCircumstance`**

- datos: `completed_age` (integer), `disability_level` (Fiscal_types.DisabilityLevel)

### `Canarias_primary_residence_rent_deductions` — `src/ccaa/2026/canarias/canarias_primary_residence_rent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasDeedInLieuRentDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `rent_paid` (money), `savings_tax_base` (money)
- internos: `annual_maximum` (money), `deduction_before_limit` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `deed_in_lieu_rent_deduction` (money)

**`CanariasPrimaryResidenceRentDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `housing_subsidies_received` (money), `rent_paid` (money), `savings_tax_base` (money), `taxpayer_completed_age` (integer)
- internos: `annual_maximum` (money), `deduction_before_limit` (decimal), `income_limit_met` (boolean), `net_income_for_ten_percent_test` (decimal), `rent_exceeds_ten_percent_of_income` (boolean)
- sub-scopes: —
- salidas: `primary_residence_rent_deduction` (money)

### `Canarias_relocation_and_unemployment_deductions` — `src/ccaa/2026/canarias/canarias_relocation_and_unemployment_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasIslandRelocationDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `regional_gross_tax_from_employment_and_business_income` (money), `relocating_contributors_count` (integer), `savings_tax_base` (money)
- internos: `income_limit_met` (boolean), `relocation_amount` (decimal)
- sub-scopes: —
- salidas: `island_relocation_deduction` (money)

**`CanariasUnemployedDeduction`**

- entradas: `employment_income_in_tax_base` (money), `general_tax_base` (money), `gross_employment_income` (money), `legal_unemployment_months` (integer), `savings_tax_base` (money), `unemployed_contributors_count` (integer)
- internos: `income_conditions_met` (boolean), `unemployment_period_met` (boolean)
- sub-scopes: —
- salidas: `unemployed_deduction` (money)

### `Canarias_rental_market_placement_deduction` — `src/ccaa/2026/canarias/canarias_rental_market_placement_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasRentalMarketPlacementDeduction`**

- entradas: `placed_properties` (list of CanariasPropertyPlacedInRentalMarket)
- internos: `prorated_deductions` (list of decimal)
- sub-scopes: —
- salidas: `rental_market_placement_deduction` (money)

#### Estructuras

**`CanariasPropertyPlacedInRentalMarket`**

- datos: `ownership_share` (decimal)

### `Canarias_scale` — `src/ccaa/2026/canarias/canarias_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`CanariasGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`CanariasGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `CanariasGeneralScale`), `minimum_allocation_scope` (scope `CanariasMinimumAllocation`), `savings_scale_scope` (scope `CanariasSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`CanariasMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`CanariasSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Canarias_study_expense_deductions` — `src/ccaa/2026/canarias/canarias_study_expense_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CanariasHigherEducationDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `regional_gross_tax` (money), `savings_tax_base` (money), `students` (list of CanariasHigherEducationStudent), `taxpayer_taxable_base` (money)
- internos: `income_limit_met` (boolean), `quota_limit` (money), `student_deductions` (list of decimal), `study_deduction_before_limit` (decimal)
- sub-scopes: —
- salidas: `higher_education_deduction` (money)

**`CanariasNonHigherEducationDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `school_expenses` (list of CanariasSchoolExpense)
- internos: `deduction_limit` (decimal), `entitled_descendants_count` (integer), `income_limit_met` (boolean), `school_expense_deduction` (decimal), `taxpayers_sharing_limit` (integer)
- sub-scopes: —
- salidas: `non_higher_education_deduction` (money)

#### Estructuras

**`CanariasHigherEducationStudent`**

- datos: `completed_age` (integer), `economically_dependent` (boolean), `full_course_or_minimum_30_credits` (boolean), `moved_domicile_within_the_island` (boolean), `public_offering_on_residence_island` (boolean), `single` (boolean), `student_income` (money), `studies_outside_residence_island` (boolean), `taxpayers_sharing_deduction` (integer)

**`CanariasSchoolExpense`**

- datos: `deductible_expenses` (money), `taxpayers_sharing_deduction` (integer)

### `Canarias_tax_liability` — `src/ccaa/2026/canarias/canarias_tax_liability.catala_en.md`

Dependencias: `Canarias_deduction_limits`, `Canarias_home_works_deductions`, `Canarias_scale`, `Fiscal_types`

#### Scopes

**`CanariasTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `housing_deductions` (list of money), `other_regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `applied_housing_deductions_total` (money), `regional_deductions` (list of money), `regional_deductions_total` (money), `regional_half_of_article_68_deductions` (money), `regional_net_tax_liability_before_floor` (money)
- sub-scopes: `gross_tax_scope` (scope `Canarias_scale.CanariasGrossTax`), `housing_cap_scope` (scope `Canarias_home_works_deductions.CanariasHousingDeductionsCap`), `total_limit_scope` (scope `Canarias_deduction_limits.CanariasDeductionsTotalLimit`)
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `Cantabria_childcare_deductions` — `src/ccaa/2026/cantabria/cantabria_childcare_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaChildcareDeduction`**

- entradas: `children` (list of CantabriaChildcareExpense)
- internos: `deduction_amount` (decimal), `rate_and_shared_cap` (decimal)
- sub-scopes: —
- salidas: `childcare_deduction` (money)

**`CantabriaDepopulationChildcareDeduction`**

- entradas: `children` (list of CantabriaChildcareExpense), `residence_in_depopulation_municipality` (boolean)
- internos: `deduction_amount` (decimal), `rate_and_shared_cap` (decimal)
- sub-scopes: —
- salidas: `depopulation_childcare_deduction` (money)

#### Estructuras

**`CantabriaChildcareExpense`**

- datos: `deductible_expense` (money), `total_deductible_expense_for_child` (money)

### `Cantabria_depopulation_relocation_deductions` — `src/ccaa/2026/cantabria/cantabria_depopulation_relocation_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaDepopulationRelocationDeduction`**

- entradas: `moved_to_depopulation_municipality_for_work` (boolean), `regional_gross_tax_from_employment_and_business_income` (money), `relocating_contributors` (integer)
- internos: `deduction_before_limit` (money)
- sub-scopes: —
- salidas: `depopulation_relocation_deduction` (money)

**`CantabriaDepopulationStudiesDeduction`**

- entradas: `eligible_studying_children` (integer), `prorated_share` (decimal)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `depopulation_studies_deduction` (money)

### `Cantabria_depopulation_residence_deduction` — `src/ccaa/2026/cantabria/cantabria_depopulation_residence_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaDepopulationResidenceDeduction`**

- entradas: `accrual_date` (date), `qualifying_contributors` (integer), `regional_gross_tax` (money), `resided_whole_year_in_depopulation_municipality` (boolean), `taxpayer_birth_date` (date)
- internos: `deduction_per_contributor` (money), `requirements_met` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `depopulation_residence_deduction` (money)

### `Cantabria_donations_deduction` — `src/ccaa/2026/cantabria/cantabria_donations_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaDonationsDeduction`**

- entradas: `donations_base_limit` (money), `fondo_cantabria_coopera_donation_base` (money), `foundation_and_association_donation_base` (money)
- internos: `allocation_factor` (decimal), `deduction_amount` (decimal), `eligible_donation_base` (money), `total_donation_base` (money)
- sub-scopes: —
- salidas: `donations_deduction` (money)

### `Cantabria_education_deduction` — `src/ccaa/2026/cantabria/cantabria_education_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaEducationDeduction`**

- entradas: `extracurricular_language_expenses_paid` (money), `prorated_share` (decimal), `textbook_expenses_paid` (money)
- internos: `deduction_amount` (decimal), `education_deduction_before_cap` (decimal)
- sub-scopes: —
- salidas: `education_deduction` (money)

### `Cantabria_family_care_and_birth_deductions` — `src/ccaa/2026/cantabria/cantabria_family_care_and_birth_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaBirthOrAdoptionDeduction`**

- entradas: `children` (list of CantabriaBirthOrAdoption), `prorated_share` (decimal)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money)

**`CantabriaFamilyCareDeduction`**

- entradas: `ascendants_over_seventy` (integer), `descendants_under_three` (integer), `relatives_with_disability_at_least_65` (integer)
- internos: `family_members_count` (integer)
- sub-scopes: —
- salidas: `family_care_deduction` (money)

#### Estructuras

**`CantabriaBirthOrAdoption`**

- datos: `child_with_disability_at_least_33` (boolean)

### `Cantabria_foster_and_single_parent_deductions` — `src/ccaa/2026/cantabria/cantabria_foster_and_single_parent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaFosterCareDeduction`**

- entradas: `maximum_simultaneous_fostered_minors` (integer), `prorated_share` (decimal)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `foster_care_deduction` (money)

**`CantabriaSingleParentFamilyDeduction`**

- entradas: `single_parent_family_holder` (boolean), `taxpayer_income_minus_allowance` (money)
- internos: `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `single_parent_family_deduction` (money)

### `Cantabria_health_expense_deductions` — `src/ccaa/2026/cantabria/cantabria_health_expense_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaAlsExpenseDeduction`**

- entradas: `als_expenses_paid` (money), `taxpayers_with_right_for_same_expenses` (integer)
- internos: `prorated_deduction` (decimal)
- sub-scopes: —
- salidas: `als_expense_deduction` (money)

**`CantabriaHealthExpenseDeduction`**

- entradas: `declarants_with_disability_at_least_65` (integer), `filing_mode` (Fiscal_types.FilingMode), `health_service_fees_paid` (money), `taxpayer_income_minus_allowance` (money)
- internos: `applicable_cap` (money), `deduction_before_cap` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `health_expense_deduction` (money)

**`CantabriaRareDiseaseExpenseDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `rare_disease_expenses_paid` (money), `taxpayer_income_minus_allowance` (money), `taxpayers_with_right_for_same_expenses` (integer)
- internos: `applicable_cap` (money), `income_limit_met` (boolean), `prorated_deduction` (decimal)
- sub-scopes: —
- salidas: `rare_disease_expense_deduction` (money)

### `Cantabria_home_improvement_deduction` — `src/ccaa/2026/cantabria/cantabria_home_improvement_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaHomeImprovementDeduction`**

- entradas: `declarants_with_disability_at_least_65` (integer), `filing_mode` (Fiscal_types.FilingMode), `qualifying_works_expenses_paid` (money)
- internos: `applicable_cap` (money), `deduction_before_cap` (decimal)
- sub-scopes: —
- salidas: `home_improvement_deduction` (money)

### `Cantabria_household_employee_deduction` — `src/ccaa/2026/cantabria/cantabria_household_employee_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaHouseholdEmployeeDeduction`**

- entradas: `household_employee_social_security_contributions` (money), `prorated_share` (decimal), `requirements_met` (boolean)
- internos: `deduction_amount` (decimal), `deduction_before_cap` (decimal)
- sub-scopes: —
- salidas: `household_employee_deduction` (money)

### `Cantabria_investment_deductions` — `src/ccaa/2026/cantabria/cantabria_investment_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaNewCompanyInvestmentDeduction`**

- entradas: `company_share_investment_amount` (money)
- internos: `deduction_before_cap` (decimal)
- sub-scopes: —
- salidas: `new_company_investment_deduction` (money)

**`CantabriaSocialEconomyDeduction`**

- entradas: `donations_for_economic_activity` (money), `donations_for_promotion_and_dissemination` (money), `partnership_contributions` (money)
- internos: `deduction_before_cap` (decimal)
- sub-scopes: —
- salidas: `social_economy_deduction` (money)

### `Cantabria_new_residents_deductions` — `src/ccaa/2026/cantabria/cantabria_new_residents_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaForeignNewTaxpayerInvestmentDeduction`**

- entradas: `acquired_assets_value` (money), `requirements_met` (boolean)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `foreign_new_taxpayer_investment_deduction` (money)

**`CantabriaNewResidentRelocationDeduction`**

- entradas: `relocation_expenses_paid` (money), `relocation_for_employment_reasons` (boolean), `requirements_met` (boolean)
- internos: `applicable_cap` (money), `applicable_percentage` (decimal), `deduction_before_cap` (decimal)
- sub-scopes: —
- salidas: `new_resident_relocation_deduction` (money)

### `Cantabria_rent_deductions` — `src/ccaa/2026/cantabria/cantabria_rent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaDepopulationRentDeduction`**

- entradas: `dwelling_in_depopulation_municipality` (boolean), `filing_mode` (Fiscal_types.FilingMode), `rent_amounts_paid` (money)
- internos: `applicable_cap` (money), `deduction_before_cap` (decimal)
- sub-scopes: —
- salidas: `depopulation_rent_deduction` (money)

**`CantabriaPrimaryResidenceRentDeduction`**

- entradas: `accrual_date` (date), `children_in_taxpayer_personal_and_family_allowance` (integer), `disability_level` (Fiscal_types.DisabilityLevel), `filing_mode` (Fiscal_types.FilingMode), `rent_amounts_paid` (money), `taxpayer_birth_date` (date), `taxpayer_income` (money)
- internos: `age_requirement_met` (boolean), `applicable_cap` (money), `deduction_before_cap` (decimal), `disability_exonerates_from_age_requirement` (boolean), `rent_exceeds_ten_percent_of_income` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `primary_residence_rent_deduction` (money)

### `Cantabria_scale` — `src/ccaa/2026/cantabria/cantabria_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`CantabriaGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`CantabriaGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `CantabriaGeneralScale`), `minimum_allocation_scope` (scope `CantabriaMinimumAllocation`), `savings_scale_scope` (scope `CantabriaSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`CantabriaMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`CantabriaSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Cantabria_sport_and_environment_deductions` — `src/ccaa/2026/cantabria/cantabria_sport_and_environment_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaEnvironmentalCommitmentDeduction`**

- entradas: `taxpayers_with_right_to_the_deduction` (integer), `waste_collection_fee_paid` (money)
- internos: `prorated_deduction` (decimal)
- sub-scopes: —
- salidas: `environmental_commitment_deduction` (money)

**`CantabriaSportDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `sport_and_physical_activity_expenses_paid` (money), `taxpayer_income_minus_allowance` (money), `taxpayers_with_right_to_the_deduction` (integer)
- internos: `income_limit_met` (boolean), `prorated_deduction` (decimal)
- sub-scopes: —
- salidas: `sport_deduction` (money)

### `Cantabria_tax_liability` — `src/ccaa/2026/cantabria/cantabria_tax_liability.catala_en.md`

Dependencias: `Cantabria_scale`, `Fiscal_types`

#### Scopes

**`CantabriaTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `regional_deductions_total` (money), `regional_half_of_article_68_deductions` (money), `regional_net_tax_liability_before_floor` (money)
- sub-scopes: `gross_tax_scope` (scope `Cantabria_scale.CantabriaGrossTax`)
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `Cantabria_vacant_dwelling_deduction` — `src/ccaa/2026/cantabria/cantabria_vacant_dwelling_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaVacantDwellingRentalDeduction`**

- entradas: `qualifying_vacant_dwellings` (list of CantabriaVacantDwellingLease)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `vacant_dwelling_rental_deduction` (money)

#### Estructuras

**`CantabriaVacantDwellingLease`**

- datos: `ownership_share` (decimal)

### `Cantabria_young_home_acquisition_deduction` — `src/ccaa/2026/cantabria/cantabria_young_home_acquisition_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CantabriaYoungHomeAcquisitionDeduction`**

- entradas: `accrual_date` (date), `acquisition_or_rehabilitation_expenses_paid` (money), `filing_mode` (Fiscal_types.FilingMode), `taxpayer_birth_date` (date), `taxpayer_income_minus_allowance` (money)
- internos: `deduction_before_cap` (decimal), `requirements_met` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `young_home_acquisition_deduction` (money)

**`CantabriaYoungHomeDepositDeduction`**

- entradas: `accrual_date` (date), `deposits_in_qualifying_accounts` (money), `filing_mode` (Fiscal_types.FilingMode), `taxpayer_birth_date` (date), `taxpayer_income_minus_allowance` (money)
- internos: `deduction_before_cap` (decimal), `requirements_met` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `young_home_deposit_deduction` (money)

### `CastileLaMancha_assistance_dog_deduction` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_assistance_dog_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaAssistanceDogDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `veterinary_expenses_paid` (money)
- internos: `deduction_coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `assistance_dog_deduction` (money)

### `CastileLaMancha_birth_and_family_deductions` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_birth_and_family_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaBirthOrAdoptionDeduction`**

- entradas: `children_per_birth` (list of integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `proration_share` (decimal), `savings_tax_base` (money)
- internos: `amount_per_birth` (money), `birth_deduction_before_sharing` (money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money)

**`CastileLaManchaLargeFamilyDeduction`**

- entradas: `family_member_with_disability_at_least_65` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_special_category` (boolean), `large_family_title` (boolean), `proration_share` (decimal), `savings_tax_base` (money)
- internos: `income_limit_met` (boolean), `large_family_amount` (money)
- sub-scopes: —
- salidas: `large_family_deduction` (money)

**`CastileLaManchaSingleParentFamilyDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `proration_share` (decimal), `savings_tax_base` (money), `single_parent_family` (boolean)
- internos: `income_limit_met` (boolean), `single_parent_amount` (money)
- sub-scopes: —
- salidas: `single_parent_family_deduction` (money)

### `CastileLaMancha_disability_and_elderly_deductions` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_disability_and_elderly_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaDependentDisabilityDeduction`**

- entradas: `dependents_with_disability_at_least_65` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `proration_share` (decimal), `savings_tax_base` (money)
- internos: `dependent_disability_amount` (money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `dependent_disability_deduction` (money)

**`CastileLaManchaElderlyDeduction`**

- entradas: `ascendants_over_75_generating_deduction` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `proration_share` (decimal), `savings_tax_base` (money), `taxpayer_age` (integer), `taxpayer_days_in_residential_care_home` (integer), `taxpayer_temporary_stay_for_convalescence` (boolean)
- internos: `care_amount` (money), `elderly_amount` (money), `income_limit_met` (boolean), `taxpayer_over_75_requirement_met` (boolean)
- sub-scopes: —
- salidas: `elderly_care_deduction` (money), `taxpayer_over_75_deduction` (money)

**`CastileLaManchaTaxpayerDisabilityDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel)
- internos: `disability_amount` (money), `income_limit_met` (boolean), `taxpayer_requirement_met` (boolean)
- sub-scopes: —
- salidas: `taxpayer_disability_deduction` (money)

### `CastileLaMancha_donations_deductions` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_donations_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaCulturalHeritageDonationsDeduction`**

- entradas: `conservation_amounts_paid` (money), `cultural_goods_donations_amount` (money), `cultural_patronage_donations_amount` (money), `cultural_patronage_tax_credit_applied` (boolean), `general_taxable_base` (money), `savings_taxable_base` (money)
- internos: `combined_taxable_base` (money), `cultural_heritage_deduction_before_credit` (money), `deduction_coefficient` (decimal), `limited_bases` (money), `maximum_base` (money), `total_bases` (money)
- sub-scopes: —
- salidas: `cultural_heritage_donations_deduction` (money)

**`CastileLaManchaDevelopmentCooperationDonationsDeduction`**

- entradas: `donations_amount` (money), `general_taxable_base` (money), `savings_taxable_base` (money)
- internos: `combined_taxable_base` (money), `deduction_coefficient` (decimal), `limited_base` (money), `maximum_base` (money)
- sub-scopes: —
- salidas: `development_cooperation_donations_deduction` (money)

**`CastileLaManchaResearchDonationsDeduction`**

- entradas: `donations_amount` (money), `regional_gross_tax` (money)
- internos: `deduction_coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `research_donations_deduction` (money)

### `CastileLaMancha_education_deductions` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_education_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaChildcareDeduction`**

- entradas: `childcare_expenses_paid` (money), `childcare_scholarships_received` (money), `children_in_childcare` (integer), `children_reaching_three_years` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `aggregate_limit` (money), `deduction_before_limit` (money), `deduction_coefficient` (decimal), `income_limit_met` (boolean), `net_expenses` (money), `per_child_limit` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `childcare_deduction` (money)

**`CastileLaManchaEducationExpensesDeduction`**

- entradas: `children_generating_deduction` (integer), `descendants_allowance` (money), `educational_activity_amounts_paid` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `savings_tax_base` (money), `scholarships_and_grants_received` (money), `textbook_amounts_paid` (money)
- internos: `aggregate_limit` (money), `deduction_coefficient` (decimal), `gross_deduction` (money), `income_after_descendants_allowance` (money), `net_deduction` (money), `per_child_limit` (money)
- sub-scopes: —
- salidas: `education_expenses_deduction` (money)

### `CastileLaMancha_family_rent_deductions` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_family_rent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaDisabledTenantRentDeduction`**

- entradas: `descendants_allowance` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `lease_days_in_period` (integer), `period_days` (integer), `rent_deduction_base` (money), `savings_tax_base` (money), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `taxpayers_sharing_deduction` (integer)
- internos: `day_share` (decimal), `deduction_coefficient` (decimal), `income_after_descendants_allowance` (money), `income_limit_met` (boolean), `prorated_limit` (money), `sharing_share` (decimal), `taxpayer_requirement_met` (boolean)
- sub-scopes: —
- salidas: `disabled_tenant_rent_deduction` (money)

**`CastileLaManchaLargeFamilyRentDeduction`**

- entradas: `descendants_allowance` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `lease_days_in_period` (integer), `period_days` (integer), `rent_deduction_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `day_share` (decimal), `deduction_coefficient` (decimal), `income_after_descendants_allowance` (money), `income_limit_met` (boolean), `prorated_limit` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `large_family_rent_deduction` (money)

**`CastileLaManchaSingleParentRentDeduction`**

- entradas: `descendants_allowance` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `lease_days_in_period` (integer), `period_days` (integer), `rent_deduction_base` (money), `savings_tax_base` (money), `single_parent_family` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `day_share` (decimal), `deduction_coefficient` (decimal), `income_after_descendants_allowance` (money), `income_limit_met` (boolean), `prorated_limit` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `single_parent_rent_deduction` (money)

### `CastileLaMancha_foster_care_deductions` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_foster_care_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaElderlyFosterCareDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `fostered_persons_over_65_or_disabled` (integer), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `elderly_foster_care_amount` (money), `income_limit_met` (boolean), `per_person_amount` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `elderly_foster_care_deduction` (money)

**`CastileLaManchaFosterCareDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `fostered_minors` (integer), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `first_minor_amount` (money), `following_minors_amount` (money), `foster_care_amount` (money), `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `foster_care_deduction` (money)

### `CastileLaMancha_housing_deductions` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_housing_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaFirstHomeInterestDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `mortgage_interest_amounts_paid` (money), `savings_tax_base` (money), `taxpayer_age` (integer), `variable_interest_loan` (boolean)
- internos: `age_requirement_met` (boolean), `combined_tax_base` (money), `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `first_home_interest_deduction` (money)

**`CastileLaManchaHomeSavingsAccountDeduction`**

- entradas: `account_balance_increase_met` (boolean), `account_deposits_amounts` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayer_age` (integer)
- internos: `age_requirement_met` (boolean), `combined_tax_base` (money), `deduction_coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `home_savings_deduction` (money)

**`CastileLaManchaRuralHomeAcquisitionDeduction`**

- entradas: `housing_investment_amounts_paid` (money), `municipality_in_article_12_zone` (boolean), `municipality_population` (integer), `ownership_share` (decimal), `patrimony_increase_met` (boolean), `previous_deducted_investment_amounts` (money), `regional_subsidies_received` (money)
- internos: `deduction_base` (money), `deduction_coefficient` (decimal), `maximum_annual_base` (money), `maximum_total_base` (money)
- sub-scopes: —
- salidas: `rural_home_acquisition_deduction` (money)

### `CastileLaMancha_investment_deductions` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_investment_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaCompanySharesInvestmentDeduction`**

- entradas: `investment_requirements_met` (boolean), `shares_investment_amounts` (money)
- internos: `deduction_coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `company_shares_investment_deduction` (money)

**`CastileLaManchaSocialEconomyInvestmentDeduction`**

- entradas: `investment_requirements_met` (boolean), `social_economy_investment_amounts` (money)
- internos: `deduction_coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `social_economy_investment_deduction` (money)

### `CastileLaMancha_relocation_deduction` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_relocation_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaRelocationDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_taxable_base` (money), `regional_gross_tax_on_employment_and_business_income` (money), `relocating_taxpayers` (integer), `savings_taxable_base` (money)
- internos: `combined_taxable_base` (money), `gross_amount` (money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `relocation_deduction` (money)

### `CastileLaMancha_rent_deductions` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_rent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaDebtReliefTenantRentDeduction`**

- entradas: `debt_relief_adjudication` (boolean), `descendants_allowance` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `lease_days_in_period` (integer), `period_days` (integer), `rent_deduction_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `day_share` (decimal), `deduction_coefficient` (decimal), `income_after_descendants_allowance` (money), `income_limit_met` (boolean), `prorated_limit` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `debt_relief_rent_deduction` (money)

**`CastileLaManchaYoungTenantRentDeduction`**

- entradas: `descendants_allowance` (money), `distance_to_large_municipality_km` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `municipality_population` (integer), `nearest_large_municipality_population` (integer), `rent_deduction_base` (money), `savings_tax_base` (money), `taxpayer_age` (integer)
- internos: `age_requirement_met` (boolean), `deduction_coefficient` (decimal), `income_after_descendants_allowance` (money), `income_limit_met` (boolean), `maximum_deduction` (money), `rural_municipality_requirement_met` (boolean)
- sub-scopes: —
- salidas: `young_tenant_rent_deduction` (money)

### `CastileLaMancha_rural_residence_deduction` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_rural_residence_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileLaManchaRuralResidenceDeduction`**

- entradas: `depopulation_risk_zone` (boolean), `extreme_depopulation_zone` (boolean), `intense_depopulation_zone` (boolean), `joint_filing_other_spouse_deduction` (money), `municipality_population` (integer), `regional_gross_tax` (money)
- internos: `deduction_percentage` (decimal), `own_deduction` (money)
- sub-scopes: —
- salidas: `rural_residence_deduction` (money)

### `CastileLaMancha_scale` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`CastileLaManchaGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`CastileLaManchaGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `CastileLaManchaGeneralScale`), `minimum_allocation_scope` (scope `CastileLaManchaMinimumAllocation`), `savings_scale_scope` (scope `CastileLaManchaSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`CastileLaManchaMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`CastileLaManchaSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `CastileLaMancha_tax_liability` — `src/ccaa/2026/castilla_la_mancha/castilelamancha_tax_liability.catala_en.md`

Dependencias: `CastileLaMancha_scale`, `Fiscal_types`

#### Scopes

**`CastileLaManchaTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `regional_deductions_total` (money), `regional_half_of_article_68_deductions` (money), `regional_net_tax_liability_before_floor` (money)
- sub-scopes: `gross_tax_scope` (scope `CastileLaMancha_scale.CastileLaManchaGrossTax`)
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `CastileAndLeon_birth_and_adoption_deductions` — `src/ccaa/2026/castilla_y_leon/castileandleon_birth_and_adoption_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonBirthOrAdoptionDeduction`**

- entradas: `born_or_adopted_children` (list of CastileAndLeonNewChild), `municipality_population` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `child_amounts` (list of money), `rural_municipality` (boolean), `sharing_share` (decimal), `total_amount` (money)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money), `birth_or_adoption_deduction_per_child` (list of money)

#### Estructuras

**`CastileAndLeonNewChild`**

- datos: `birth_order` (integer), `died_before_accrual_date` (boolean), `disability_level` (Fiscal_types.DisabilityLevel), `public_birth_aid_received` (boolean)

### `CastileAndLeon_childcare_deductions` — `src/ccaa/2026/castilla_y_leon/castileandleon_childcare_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonHouseholdEmployeeChildcareDeduction`**

- entradas: `analogous_public_aid_received` (boolean), `child_under_four_at_accrual_date` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `household_employee_expenses` (money), `household_employee_registered_with_social_security` (boolean), `parents_registered_with_social_security` (boolean), `public_subventions_received` (money), `savings_tax_base` (money), `state_personal_and_family_allowance` (money), `taxpayers_sharing_deduction` (integer)
- internos: `deduction_before_global_cap` (money), `global_expense_cap` (money), `income_limit_met` (boolean), `maximum_deduction` (money), `prorated_expenses` (decimal), `requirements_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `household_employee_childcare_deduction` (money)

**`CastileAndLeonNurseryChildcareDeduction`**

- entradas: `analogous_public_aid_received` (boolean), `child_under_four_at_accrual_date` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `nursery_expenses` (money), `nursery_registered_for_work_life_balance` (boolean), `other_parent_deduction` (money), `parents_registered_with_social_security` (boolean), `public_aids_received` (money), `savings_tax_base` (money), `state_maternity_increment` (money), `state_personal_and_family_allowance` (money), `taxpayers_sharing_deduction` (integer)
- internos: `deduction_before_global_cap` (money), `global_expense_cap` (money), `income_limit_met` (boolean), `maximum_deduction` (money), `prorated_expenses` (decimal), `requirements_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `nursery_childcare_deduction` (money)

### `CastileAndLeon_disability_deduction` — `src/ccaa/2026/castilla_y_leon/castileandleon_disability_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonDisabilityDeduction`**

- entradas: `accrual_date` (date), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `public_or_concerted_residence_user` (boolean), `savings_tax_base` (money), `state_personal_and_family_allowance` (money), `taxpayer_birth_date` (date), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel)
- internos: `income_limit_met` (boolean), `requirements_met` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `disability_deduction` (money)

### `CastileAndLeon_donations_deductions` — `src/ccaa/2026/castilla_y_leon/castileandleon_donations_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonFoundationDonationDeduction`**

- entradas: `donated_amounts` (money), `donation_requirements_met` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `state_personal_and_family_allowance` (money)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `foundation_donation_deduction` (money)

**`CastileAndLeonNaturalSpaceDonationDeduction`**

- entradas: `donated_amounts` (money), `donation_requirements_met` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `state_personal_and_family_allowance` (money)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `natural_space_donation_deduction` (money)

**`CastileAndLeonResearchDonationDeduction`**

- entradas: `donated_amounts` (money), `donation_requirements_met` (boolean)
- internos: `coefficient` (decimal)
- sub-scopes: —
- salidas: `research_donation_deduction` (money)

### `CastileAndLeon_electric_vehicle_deduction` — `src/ccaa/2026/castilla_y_leon/castileandleon_electric_vehicle_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonElectricVehicleDeduction`**

- entradas: `state_electric_vehicle_deduction` (money), `vehicle_acquisition_amount` (money), `vehicle_affected_to_professional_activity` (boolean), `vehicle_held_for_four_years` (boolean), `vehicle_registered_in_tax_period` (boolean), `vehicle_value_including_taxes` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `electric_vehicle_deduction` (money)

### `CastileAndLeon_entrepreneurship_deduction` — `src/ccaa/2026/castilla_y_leon/castileandleon_entrepreneurship_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonEntrepreneurshipDeduction`**

- entradas: `acquired_capital_percentage` (decimal), `dependent_self_employed_contracts` (integer), `entity_certificate_provided` (boolean), `family_collaborator_registrations` (integer), `holding_company_requirements_met` (boolean), `holding_period_years` (integer), `investment_amount` (money), `payroll_increment_person_years` (decimal)
- internos: `coefficient` (decimal), `deductible_investment` (money), `maximum_computable_investment` (money), `maximum_deduction` (money), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `entrepreneurship_deduction` (money)

### `CastileAndLeon_heritage_deductions` — `src/ccaa/2026/castilla_y_leon/castileandleon_heritage_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonHeritageDonationDeduction`**

- entradas: `donated_amounts` (money), `donation_requirements_met` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `state_personal_and_family_allowance` (money)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `heritage_donation_deduction` (money)

**`CastileAndLeonHeritageInvestmentDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `heritage_investment_amounts` (money), `property_registered_or_declared` (boolean), `savings_tax_base` (money), `state_personal_and_family_allowance` (money), `works_authorised_by_competent_body` (boolean)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `heritage_investment_deduction` (money)

### `CastileAndLeon_household_employee_contributions_deduction` — `src/ccaa/2026/castilla_y_leon/castileandleon_household_employee_contributions_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonHouseholdEmployeeContributionsDeduction`**

- entradas: `analogous_public_aid_received` (boolean), `child_under_four_at_accrual_date` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `household_employee_social_security_contributions` (money), `savings_tax_base` (money), `state_personal_and_family_allowance` (money), `taxpayers_sharing_deduction` (integer)
- internos: `income_limit_met` (boolean), `maximum_deduction` (money), `prorated_contributions` (decimal), `requirements_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `household_employee_contributions_deduction` (money)

### `CastileAndLeon_housing_deductions` — `src/ccaa/2026/castilla_y_leon/castileandleon_housing_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonRuralHousingRehabilitationForLeaseDeduction`**

- entradas: `distance_to_provincial_capital_km` (integer), `housing_value_for_acquisition_tax` (money), `leased_to_non_relatives_for_five_years` (boolean), `legal_deposit_lodged` (boolean), `monthly_rent` (money), `municipality_population` (integer), `offered_for_rent_when_vacant` (boolean), `rehabilitation_amounts` (money)
- internos: `coefficient` (decimal), `maximum_deduction_base` (money), `municipality_requirement_met` (boolean), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `rural_housing_rehabilitation_for_lease_deduction` (money)

**`CastileAndLeonRuralYouthHousingAcquisitionDeduction`**

- entradas: `accrual_date` (date), `acquisition_or_rehabilitation_date` (date), `distance_to_provincial_capital_km` (integer), `filing_mode` (Fiscal_types.FilingMode), `first_dwelling` (boolean), `general_tax_base` (money), `housing_acquisition_or_rehabilitation_amounts` (money), `housing_value_for_acquisition_tax` (money), `municipality_population` (integer), `new_construction_or_rehabilitation` (boolean), `savings_tax_base` (money), `state_personal_and_family_allowance` (money), `taxpayer_birth_date` (date)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction_base` (money), `municipality_requirement_met` (boolean), `requirements_met` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `rural_youth_housing_acquisition_deduction` (money)

**`CastileAndLeonSubsidisedRehabilitationDeduction`**

- entradas: `dwelling_in_castile_and_leon` (boolean), `habitual_residence` (boolean), `rehabilitation_investment_amounts` (money), `subsidised_by_housing_plan` (boolean), `subsidy_payment_received_in_tax_period` (boolean)
- internos: `coefficient` (decimal), `maximum_deduction_base` (money), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `subsidised_rehabilitation_deduction` (money)

### `CastileAndLeon_large_family_deduction` — `src/ccaa/2026/castilla_y_leon/castileandleon_large_family_deduction.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`CastileAndLeonLargeFamilyDeduction`**

- entradas: `allowance_generating_descendants` (list of Minimo_personal.Descendant), `large_family_title` (boolean), `spouse_disability_level` (Fiscal_types.DisabilityLevel), `taxpayers_sharing_deduction` (integer)
- internos: `base_amount` (money), `descendants_count` (integer), `disability_increase` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `large_family_deduction` (money)

### `CastileAndLeon_minimum` — `src/ccaa/2026/castilla_y_leon/castileandleon_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`CastileAndLeonAscendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`CastileAndLeonDescendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`CastileAndLeonDisabilityAllowance`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`CastileAndLeonPersonalAndFamilyAllowance`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`CastileAndLeonTaxpayerAllowance`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `CastileAndLeon_multiple_birth_and_adoption_expenses_deductions` — `src/ccaa/2026/castilla_y_leon/castileandleon_multiple_birth_and_adoption_expenses_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonAdoptionExpensesDeduction`**

- entradas: `adoption_registered_in_tax_period` (boolean), `international_adoption` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `base_amount` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `adoption_expenses_deduction` (money)

**`CastileAndLeonMultipleBirthDeduction`**

- entradas: `birth_or_adoption_deduction_amounts` (list of money), `last_multiple_birth_or_adoption_year` (integer), `tax_year` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `additional_deduction_applies` (boolean), `additional_multiple_birth_amount` (decimal), `children_count` (integer), `multiple_birth_amount` (decimal), `multiple_birth_percentage` (decimal), `sharing_share` (decimal), `years_since_last_multiple_birth` (integer)
- sub-scopes: —
- salidas: `multiple_birth_deduction` (money)

### `CastileAndLeon_scale` — `src/ccaa/2026/castilla_y_leon/castileandleon_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`CastileAndLeonGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`CastileAndLeonGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `CastileAndLeonGeneralScale`), `minimum_allocation_scope` (scope `CastileAndLeonMinimumAllocation`), `savings_scale_scope` (scope `CastileAndLeonSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`CastileAndLeonMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`CastileAndLeonSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `CastileAndLeon_tax_liability` — `src/ccaa/2026/castilla_y_leon/castileandleon_tax_liability.catala_en.md`

Dependencias: `CastileAndLeon_scale`, `Fiscal_types`

#### Scopes

**`CastileAndLeonTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `regional_deductions_total` (money), `regional_half_of_article_68_deductions` (money), `regional_net_tax_liability_before_floor` (money)
- sub-scopes: `gross_tax_scope` (scope `CastileAndLeon_scale.CastileAndLeonGrossTax`)
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `CastileAndLeon_young_tenant_deductions` — `src/ccaa/2026/castilla_y_leon/castileandleon_young_tenant_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CastileAndLeonYoungTenantDeduction`**

- entradas: `accrual_date` (date), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `rent_contracts` (list of CastileAndLeonRentContract), `savings_tax_base` (money), `state_personal_and_family_allowance` (money), `taxpayer_birth_date` (date)
- internos: `contract_amounts` (list of money), `income_limit_met` (boolean), `joint_maximum_deduction` (money), `rents_net_of_aids_limit` (money), `taxpayer_age` (integer), `total_public_housing_aid` (money), `total_rent_amount_paid` (money)
- sub-scopes: —
- salidas: `young_tenant_deduction` (money)

#### Estructuras

**`CastileAndLeonRentContract`**

- datos: `distance_to_provincial_capital_km` (integer), `municipality_population` (integer), `public_housing_aid_received` (money), `rent_amount_paid` (money)

### `Catalonia_angel_investor_deduction` — `src/ccaa/2026/cataluna/catalonia_angel_investor_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaAngelInvestorDeduction`**

- entradas: `investment_amount` (money), `university_or_research_created_or_participated_company` (boolean)
- internos: `applicable_percentage` (decimal), `deduction_before_cap` (decimal), `maximum_amount` (money)
- sub-scopes: —
- salidas: `angel_investor_deduction` (money)

### `Catalonia_birth_and_foster_deductions` — `src/ccaa/2026/cataluna/catalonia_birth_and_foster_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaBirthOrAdoptionDeduction`**

- entradas: `children_born_or_adopted_in_period` (integer), `filing_mode` (Fiscal_types.FilingMode), `fostered_minors_not_adopted_in_period` (integer), `single_parent_family` (boolean)
- internos: `amount_per_child` (money), `children_generating_deduction` (integer), `individual_declaration_amount` (money), `joint_declaration_amount` (money), `single_parent_family_amount` (money)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money), `foster_care_deduction` (money)

### `Catalonia_cooperative_deduction` — `src/ccaa/2026/cataluna/catalonia_cooperative_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaCooperativeDeduction`**

- entradas: `capital_contributions_to_cooperative` (money), `contribution_to_touristic_housing_cooperative` (boolean)
- internos: `deduction_before_cap` (decimal), `maximum_amount` (money)
- sub-scopes: —
- salidas: `cooperative_deduction` (money)

### `Catalonia_environment_and_forest_deductions` — `src/ccaa/2026/cataluna/catalonia_environment_and_forest_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaEnvironmentDonationsDeduction`**

- entradas: `environment_donations_paid` (money), `regional_gross_tax` (money)
- internos: `deduction_before_cap` (decimal), `maximum_deduction` (decimal)
- sub-scopes: —
- salidas: `environment_donations_deduction` (money)

**`CataloniaForestInvestmentDeduction`**

- entradas: `forest_investment_paid` (money), `regional_gross_tax` (money)
- internos: `deduction_before_cap` (decimal), `maximum_deduction` (decimal)
- sub-scopes: —
- salidas: `forest_investment_deduction` (money)

### `Catalonia_housing_deductions` — `src/ccaa/2026/cataluna/catalonia_housing_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaPrimaryResidenceInvestmentDeduction`**

- entradas: `accrual_date` (date), `acquisition_or_payments_before_30_july_2011` (boolean), `days_registered_as_unemployed` (integer), `disability_adaptation_works_amounts_paid` (money), `disability_level` (Fiscal_types.DisabilityLevel), `family_unit_includes_at_least_one_child` (boolean), `housing_investment_amounts_paid` (money), `taxpayer_birth_date` (date), `taxpayer_income_minus_allowance` (money)
- internos: `adaptation_works_deduction` (decimal), `applicable_percentage` (decimal), `circumstances_of_section_2_met` (boolean), `income_limit_met` (boolean), `investment_deduction` (decimal), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `primary_residence_investment_deduction` (money)

**`CataloniaRehabilitationDeduction`**

- entradas: `rehabilitation_amounts_paid` (money)
- internos: `deduction_amount` (decimal), `deduction_base` (money)
- sub-scopes: —
- salidas: `rehabilitation_deduction` (money)

### `Catalonia_language_and_research_donations_deductions` — `src/ccaa/2026/cataluna/catalonia_language_and_research_donations_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaLanguageDonationsDeduction`**

- entradas: `donations_to_catalan_language_entities` (money), `regional_gross_tax` (money)
- internos: `deduction_before_cap` (decimal), `maximum_deduction` (decimal)
- sub-scopes: —
- salidas: `language_donations_deduction` (money)

**`CataloniaResearchDonationsDeduction`**

- entradas: `donations_to_research_entities` (money), `regional_gross_tax` (money), `state_donations_deduction_for_same_donations` (money)
- internos: `combined_rate_limit` (decimal), `deduction_before_cap` (decimal), `maximum_deduction` (decimal)
- sub-scopes: —
- salidas: `research_donations_deduction` (money)

### `Catalonia_master_loan_and_multipayer_deductions` — `src/ccaa/2026/cataluna/catalonia_master_loan_and_multipayer_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaMasterLoanInterestDeduction`**

- entradas: `ageur_loan_interest_paid` (money)
- internos: —
- sub-scopes: —
- salidas: `master_loan_interest_deduction` (money)

**`CataloniaMultiplePayersDeduction`**

- entradas: `regional_gross_tax` (money), `special_withholding_procedure_applies` (boolean), `state_gross_tax` (money)
- internos: `deduction_applies` (boolean), `gross_tax_difference` (money)
- sub-scopes: —
- salidas: `multiple_payers_deduction` (money)

### `Catalonia_minimum` — `src/ccaa/2026/cataluna/catalonia_minimum.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaPersonalAndFamilyAllowance`**

- entradas: `regional_taxpayer_personal_allowance` (money), `state_ascendants_allowance` (money), `state_descendants_allowance` (money), `state_disability_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`CataloniaTaxpayerAllowance`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `regional_general_taxpayer_allowance` (money), `taxpayer_age` (integer), `taxpayer_age_increase` (money)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Catalonia_rent_deductions` — `src/ccaa/2026/cataluna/catalonia_rent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaGenderViolenceRentDeduction`**

- entradas: `disability_level` (Fiscal_types.DisabilityLevel), `gender_violence_victim_accredited` (boolean), `has_dependent_minor_child` (boolean), `rent_amounts_paid` (money), `taxpayer_income_minus_allowance` (money), `years_applying_deduction` (integer)
- internos: `applicable_cap` (money), `applicable_percentage` (decimal), `deduction_after_income_limit` (decimal), `enhanced_percentage_and_cap` (boolean)
- sub-scopes: —
- salidas: `gender_violence_rent_deduction` (money)

**`CataloniaPrimaryResidenceRentDeduction`**

- entradas: `accrual_date` (date), `days_registered_as_unemployed` (integer), `disability_level` (Fiscal_types.DisabilityLevel), `family_unit_income_minus_allowance` (money), `filing_mode` (Fiscal_types.FilingMode), `large_or_single_parent_family` (boolean), `taxpayer_birth_date` (date), `taxpayer_income_minus_allowance` (money), `taxpayers_with_right_for_same_dwelling` (integer), `total_dwelling_rent_expenditure` (money), `widow_or_widower_aged_65_or_over` (boolean)
- internos: `applicable_cap` (money), `circumstances_of_letter_a_met` (boolean), `dwelling_dividend` (decimal), `income_limit_met` (boolean), `prorated_deduction` (decimal), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `primary_residence_rent_deduction` (money)

### `Catalonia_scale` — `src/ccaa/2026/cataluna/catalonia_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`CataloniaGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`CataloniaGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `CataloniaGeneralScale`), `minimum_allocation_scope` (scope `CataloniaMinimumAllocation`), `savings_scale_scope` (scope `CataloniaSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`CataloniaMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`CataloniaSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Catalonia_tax_liability` — `src/ccaa/2026/cataluna/catalonia_tax_liability.catala_en.md`

Dependencias: `Catalonia_scale`, `Fiscal_types`

#### Scopes

**`CataloniaTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `regional_deductions_total` (money), `regional_half_of_article_68_deductions` (money), `regional_net_tax_liability_before_floor` (money)
- sub-scopes: `gross_tax_scope` (scope `Catalonia_scale.CataloniaGrossTax`)
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `Catalonia_thalidomide_deduction` — `src/ccaa/2026/cataluna/catalonia_thalidomide_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaThalidomideDeduction`**

- entradas: `public_aid_in_general_base` (money), `regional_general_average_tax_rate` (decimal)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `thalidomide_deduction` (money)

### `Catalonia_widowhood_and_celiac_deductions` — `src/ccaa/2026/cataluna/catalonia_widowhood_and_celiac_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CataloniaCeliacDeduction`**

- entradas: `celiac_deduction_in_force` (boolean), `celiac_family_members` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `prorated_amount` (decimal), `total_amount` (money)
- sub-scopes: —
- salidas: `celiac_deduction` (money)

**`CataloniaWidowhoodDeduction`**

- entradas: `dependent_descendants_computing_for_allowance` (boolean), `years_since_widowhood` (integer)
- internos: `deduction_applies` (boolean), `general_amount` (money), `with_dependent_descendants_amount` (money)
- sub-scopes: —
- salidas: `widowhood_deduction` (money)

### `Valencia_birth_and_foster_deductions` — `src/ccaa/2026/comunitat_valenciana/valencia_birth_and_foster_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaBirthOrAdoptionDeduction`**

- entradas: `child_position_among_qualifying_children` (integer), `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean), `periods_since_birth_or_adoption` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `sharing_share` (decimal)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money)

**`ValenciaFosterCareDeduction`**

- entradas: `deduction_amount_coefficient` (decimal), `fostered_minors` (list of ValenciaFosteredMinor), `general_income_limit_met` (boolean), `period_days` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `fostered_minor_amounts` (list of decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `foster_care_deduction` (money)

#### Estructuras

**`ValenciaFosteredMinor`**

- datos: `adopted_within_period` (boolean), `days_in_period` (integer), `kept_more_than_183_days` (boolean), `position_among_fostered_minors` (integer)

### `Valencia_business_investment_deduction` — `src/ccaa/2026/comunitat_valenciana/valencia_business_investment_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaBusinessInvestmentDeduction`**

- entradas: `additional_increment_conditions_met` (boolean), `investment_amount` (money), `public_subsidy_amount` (money)
- internos: `additional_deduction` (decimal), `base_deduction` (decimal), `deductible_investment` (money)
- sub-scopes: —
- salidas: `business_investment_deduction` (money)

### `Valencia_childcare_and_reconciliation_deductions` — `src/ccaa/2026/comunitat_valenciana/valencia_childcare_and_reconciliation_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaChildcareDeduction`**

- entradas: `children` (list of ValenciaChildcareExpense), `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean), `parents_work_for_third_parties` (boolean), `period_days` (integer)
- internos: `childcare_amounts` (list of decimal)
- sub-scopes: —
- salidas: `childcare_deduction` (money)

**`ValenciaWorkFamilyReconciliationDeduction`**

- entradas: `deduction_amount_coefficient` (decimal), `eligible_children_count` (integer), `general_income_limit_met` (boolean), `qualifying_months` (integer), `social_security_contributions_in_age_window` (money), `taxpayers_sharing_deduction` (integer)
- internos: `monthly_share` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `work_family_reconciliation_deduction` (money)

#### Estructuras

**`ValenciaChildcareExpense`**

- datos: `childcare_amount` (money), `days_under_three` (integer), `taxpayers_sharing_deduction` (integer)

### `Valencia_cultural_and_music_deductions` — `src/ccaa/2026/comunitat_valenciana/valencia_cultural_and_music_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaCulturalVoucherDeduction`**

- entradas: `combined_taxable_base` (money), `culture_voucher_amount` (money)
- internos: `deductible_voucher_amount` (money)
- sub-scopes: —
- salidas: `cultural_voucher_deduction` (money)

**`ValenciaMusicalEducationDeduction`**

- entradas: `high_income_deduction_coefficient` (decimal), `high_income_limit_met` (boolean), `musical_expenses_amount` (money), `taxpayers_sharing_deduction` (integer)
- internos: `deductible_musical_amount` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `musical_education_deduction` (money)

### `Valencia_cultural_patronage_donations` — `src/ccaa/2026/comunitat_valenciana/valencia_cultural_patronage_donations.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaCulturalPatronageDonationsDeduction`**

- entradas: `arms_length_market_value` (money), `donation_or_loan_value` (money), `donations_base_limit` (money), `state_article_68_3_a_deduction_applied` (boolean)
- internos: `deductible_value` (money), `first_bracket_amount` (decimal), `remaining_bracket_amount` (decimal)
- sub-scopes: —
- salidas: `cultural_patronage_donations_deduction` (money)

**`ValenciaDonationsBaseLimit`**

- entradas: `general_taxable_base` (money), `savings_taxable_base` (money)
- internos: `combined_taxable_base` (decimal)
- sub-scopes: —
- salidas: `donations_base_limit` (money)

**`ValenciaValencianLanguageDonationsDeduction`**

- entradas: `donation_amount` (money), `donations_base_limit` (money)
- internos: `deductible_donation` (money), `first_bracket_amount` (decimal), `remaining_bracket_amount` (decimal)
- sub-scopes: —
- salidas: `valencian_language_donations_deduction` (money)

### `Valencia_deduction_limits` — `src/ccaa/2026/comunitat_valenciana/valencia_deduction_limits.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaDeductionsIncomeLimits`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_taxable_base` (money), `savings_taxable_base` (money)
- internos: `combined_taxable_base` (money), `general_limit` (money), `general_phase_out_floor` (money), `general_phase_out_width` (money), `high_income_floor` (money), `high_income_limit` (money), `high_income_width` (money), `special_category_floor` (money), `special_category_limit` (money), `special_category_width` (money)
- sub-scopes: —
- salidas: `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean), `high_income_deduction_coefficient` (decimal), `high_income_limit_met` (boolean), `special_category_deduction_coefficient` (decimal), `special_category_income_limit_met` (boolean)

### `Valencia_depopulation_residence_deduction` — `src/ccaa/2026/comunitat_valenciana/valencia_depopulation_residence_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaDepopulationResidenceDeduction`**

- entradas: `descendants` (list of ValenciaDepopulationDescendant), `municipality_beneficiary_of_depopulation_fund` (boolean), `resident_in_depopulation_risk_municipality` (boolean)
- internos: `descendant_increment` (decimal)
- sub-scopes: —
- salidas: `depopulation_descendant_increment` (money), `depopulation_residence_deduction` (money)

#### Estructuras

**`ValenciaDepopulationDescendant`**

- datos: `taxpayers_sharing_increment` (integer)

### `Valencia_disabled_and_ascendants_deductions` — `src/ccaa/2026/comunitat_valenciana/valencia_disabled_and_ascendants_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaAscendantsDeduction`**

- entradas: `accrual_date` (date), `ascendants` (list of ValenciaAscendantWithDeduction), `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean)
- internos: `qualifying_ascendant_amounts` (list of decimal)
- sub-scopes: —
- salidas: `ascendants_deduction` (money)

**`ValenciaDisabledTaxpayerDeduction`**

- entradas: `age_at_accrual` (integer), `deduction_amount_coefficient` (decimal), `disability_level` (Fiscal_types.DisabilityLevel), `general_income_limit_met` (boolean), `receives_exempt_disability_benefit` (boolean)
- internos: —
- sub-scopes: —
- salidas: `disabled_taxpayer_deduction` (money)

#### Estructuras

**`ValenciaAscendantWithDeduction`**

- datos: `ascendant_birth_date` (date), `cohabited_at_least_half_period` (boolean), `declaration_income` (money), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `non_exempt_annual_income` (money), `permanent_intellectual_or_mental_disability` (boolean), `taxpayers_sharing_deduction` (integer)

### `Valencia_ecological_and_heritage_donations` — `src/ccaa/2026/comunitat_valenciana/valencia_ecological_and_heritage_donations.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaEcologicalDonationsDeduction`**

- entradas: `donation_amount` (money)
- internos: `deductible_donation` (money), `first_bracket_amount` (decimal), `remaining_bracket_amount` (decimal)
- sub-scopes: —
- salidas: `ecological_donations_deduction` (money)

**`ValenciaHeritageConservationDeduction`**

- entradas: `conservation_amount` (money), `donations_base_limit` (money)
- internos: `deductible_conservation_amount` (money), `first_bracket_amount` (decimal), `remaining_bracket_amount` (decimal)
- sub-scopes: —
- salidas: `heritage_conservation_deduction` (money)

**`ValenciaHeritageDonationsDeduction`**

- entradas: `cash_donation_value` (money), `donations_base_limit` (money), `in_kind_donation_value` (money)
- internos: `deductible_donation_value` (money), `first_bracket_amount` (decimal), `remaining_bracket_amount` (decimal)
- sub-scopes: —
- salidas: `heritage_donations_deduction` (money)

### `Valencia_electric_vehicle_deduction` — `src/ccaa/2026/comunitat_valenciana/valencia_electric_vehicle_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaElectricVehicleDeduction`**

- entradas: `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean), `maximum_subsidised_amount` (money), `public_subsidy_amount` (money), `vehicle_amount` (money)
- internos: `maximum_deductible_base` (money)
- sub-scopes: —
- salidas: `electric_vehicle_deduction` (money)

### `Valencia_energy_installation_deduction` — `src/ccaa/2026/comunitat_valenciana/valencia_energy_installation_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaEnergyInstallationDeduction`**

- entradas: `investment_amount` (money), `mandatory_by_building_code` (boolean), `public_subsidy_amount` (money), `second_residence` (boolean)
- internos: `deductible_base` (money), `deduction_percentage` (decimal)
- sub-scopes: —
- salidas: `energy_installation_deduction` (money)

### `Valencia_family_structure_deductions` — `src/ccaa/2026/comunitat_valenciana/valencia_family_structure_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaDisabledChildBirthDeduction`**

- entradas: `another_person_generating_the_deduction` (boolean), `deduction_amount_coefficient` (decimal), `disabled_children_count` (integer), `general_income_limit_met` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `sharing_share` (decimal)
- sub-scopes: —
- salidas: `disabled_child_birth_deduction` (money)

**`ValenciaLargeOrSingleParentFamilyDeduction`**

- entradas: `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean), `large_or_single_parent_family_title` (boolean), `special_category` (boolean), `special_category_deduction_coefficient` (decimal), `special_category_income_limit_met` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `sharing_share` (decimal)
- sub-scopes: —
- salidas: `large_or_single_parent_family_deduction` (money)

**`ValenciaMultipleBirthDeduction`**

- entradas: `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean), `multiple_birth_or_adoption_events` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `sharing_share` (decimal)
- sub-scopes: —
- salidas: `multiple_birth_deduction` (money)

### `Valencia_fertility_treatment_deduction` — `src/ccaa/2026/comunitat_valenciana/valencia_fertility_treatment_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaFertilityTreatmentDeduction`**

- entradas: `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean), `taxpayer_age` (integer), `treatment_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `fertility_treatment_deduction` (money)

### `Valencia_health_and_sport_deductions` — `src/ccaa/2026/comunitat_valenciana/valencia_health_and_sport_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaHealthExpensesDeduction`**

- entradas: `acquired_brain_damage_or_alzheimer_expense` (money), `chronic_or_rare_disease_expense` (money), `graduated_lenses_expense` (money), `high_income_deduction_coefficient` (decimal), `high_income_limit_met` (boolean), `large_or_single_parent_family` (boolean), `mental_health_expense` (money), `oral_health_expense` (money), `taxpayers_sharing_deduction` (integer)
- internos: `concept_amounts` (list of decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `health_expenses_deduction` (money)

**`ValenciaSportDeduction`**

- entradas: `disability_level` (Fiscal_types.DisabilityLevel), `high_income_deduction_coefficient` (decimal), `high_income_limit_met` (boolean), `sport_expenses_amount` (money), `taxpayer_age` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `deduction_percentage` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `sport_deduction` (money)

### `Valencia_home_acquisition_deductions` — `src/ccaa/2026/comunitat_valenciana/valencia_home_acquisition_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaDisabledHomeAcquisitionDeduction`**

- entradas: `acquisition_amount_excluding_interest` (money), `deduction_amount_coefficient` (decimal), `disability_level` (Fiscal_types.DisabilityLevel), `general_income_limit_met` (boolean), `permanent_intellectual_or_mental_disability` (boolean), `wealth_increase_covers_investment` (boolean)
- internos: —
- sub-scopes: —
- salidas: `disabled_home_acquisition_deduction` (money)

**`ValenciaPublicAidHomeDeduction`**

- entradas: `imputation_years` (integer), `public_aid_amount` (money), `regional_general_average_tax_rate` (optional of decimal), `urban_rehabilitation_area_aid` (boolean), `wealth_increase_covers_investment` (boolean)
- internos: `deductible_aid_amount` (decimal)
- sub-scopes: —
- salidas: `public_aid_home_deduction` (money)

**`ValenciaYoungFirstHomeDeduction`**

- entradas: `acquisition_amount_excluding_interest` (money), `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean), `taxpayer_age` (integer), `wealth_increase_covers_investment` (boolean)
- internos: —
- sub-scopes: —
- salidas: `young_first_home_deduction` (money)

### `Valencia_home_lease_deductions` — `src/ccaa/2026/comunitat_valenciana/valencia_home_lease_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaPrimaryResidenceLeaseDeduction`**

- entradas: `deduction_amount_coefficient` (decimal), `disability_level` (Fiscal_types.DisabilityLevel), `entitled_to_home_investment_deduction` (boolean), `gender_violence_victim` (boolean), `general_income_limit_met` (boolean), `lease_days_within_period` (integer), `period_days` (integer), `permanent_intellectual_or_mental_disability` (boolean), `rent_amount` (money), `taxpayer_age` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `applicable_limit` (decimal), `applicable_percentage` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `primary_residence_lease_deduction` (money)

**`ValenciaWorkRelocationLeaseDeduction`**

- entradas: `deduction_amount_coefficient` (decimal), `distance_from_previous_residence_km` (integer), `general_income_limit_met` (boolean), `lease_days_within_period` (integer), `period_days` (integer), `rent_amount` (money), `rent_reimbursed_by_employer` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `sharing_share` (decimal)
- sub-scopes: —
- salidas: `work_relocation_lease_deduction` (money)

### `Valencia_home_works_deduction` — `src/ccaa/2026/comunitat_valenciana/valencia_home_works_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaHomeWorksDeduction`**

- entradas: `accessibility_works_for_disability_at_least_33` (boolean), `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean), `ownership_percentage` (decimal), `public_subsidy_amount` (money), `renewable_energy_investment_under_letter_o` (boolean), `works_amount` (money)
- internos: `deduction_percentage` (decimal), `weighted_base_limit` (money)
- sub-scopes: —
- salidas: `home_works_deduction` (money)

### `Valencia_household_employee_deduction` — `src/ccaa/2026/comunitat_valenciana/valencia_household_employee_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaHouseholdEmployeeDeduction`**

- entradas: `deduction_amount_coefficient` (decimal), `dependent_ascendants` (integer), `dependent_minors_under_five` (integer), `general_income_limit_met` (boolean), `household_employee_contributions` (money), `single_parent_family` (boolean), `taxpayer_works_for_third_parties` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `ascendants_limit` (decimal), `deduction_limit` (decimal), `descendants_limit` (decimal)
- sub-scopes: —
- salidas: `household_employee_deduction` (money)

### `Valencia_housing_loan_cost_deduction` — `src/ccaa/2026/comunitat_valenciana/valencia_housing_loan_cost_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaHousingLoanCostDeduction`**

- entradas: `days_from_concession_to_year_end` (integer), `deduction_amount_coefficient` (decimal), `general_income_limit_met` (boolean), `interest_paid_in_period` (money), `interest_paid_in_previous_year` (money), `loan_constituted_in_previous_year` (boolean), `state_home_investment_deduction_applied` (boolean)
- internos: `positive_difference` (decimal), `previous_year_reference_interest` (decimal)
- sub-scopes: —
- salidas: `housing_loan_cost_increase_deduction` (money)

### `Valencia_minimum` — `src/ccaa/2026/comunitat_valenciana/valencia_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`ValenciaAscendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`ValenciaDescendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`ValenciaDisabilityAllowance`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`ValenciaPersonalAndFamilyAllowance`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`ValenciaTaxpayerAllowance`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Valencia_rental_income_deduction` — `src/ccaa/2026/comunitat_valenciana/valencia_rental_income_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaRentalIncomeDeduction`**

- entradas: `contract_started_in_period` (boolean), `deposit_paid_to_generalitat` (boolean), `gross_rental_income` (money), `monthly_rent_within_reference_price` (boolean), `previous_lease_duration_months` (integer), `tenant_differs_from_previous_contract` (boolean), `wealth_increase_covers_investment` (boolean)
- internos: `deductible_rental_income` (money)
- sub-scopes: —
- salidas: `rental_income_deduction` (money)

### `Valencia_scale` — `src/ccaa/2026/comunitat_valenciana/valencia_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`ValenciaGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `full_scale_gross_tax` (money), `minimum_scale_gross_tax` (money), `scale_base` (money)
- sub-scopes: —
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`ValenciaGrossTax`**

- entradas: `general_base_regional_gross_tax` (money), `savings_base_regional_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`ValenciaMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`ValenciaSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `art_76_scale` (list of Fiscal_math.ScaleBracket), `full_scale_gross_tax` (money), `minimum_scale_gross_tax` (money)
- sub-scopes: —
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Valencia_school_materials_deduction` — `src/ccaa/2026/comunitat_valenciana/valencia_school_materials_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaSchoolMaterialsDeduction`**

- entradas: `days_meeting_unemployment_requirement` (integer), `deduction_amount_coefficient` (decimal), `eligible_children_count` (integer), `general_income_limit_met` (boolean), `period_days` (integer), `taxpayers_sharing_deduction` (integer), `unemployed_and_registered` (boolean)
- internos: `sharing_share` (decimal), `unemployment_days_share` (decimal)
- sub-scopes: —
- salidas: `school_materials_deduction` (money)

### `Valencia_tax_liability` — `src/ccaa/2026/comunitat_valenciana/valencia_tax_liability.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ValenciaTaxLiability`**

- entradas: `additional_provision_48_deduction_imputed_to_regional_quota` (money), `article_68_2_to_68_5_deductions` (money), `family_unit_tax_bases_sum` (money), `general_base_regional_gross_tax` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_base_regional_gross_tax` (money), `state_personal_and_family_allowance` (money), `two_or_more_allowance_generating_descendants` (boolean)
- internos: `half_of_article_68_2_to_68_5_deductions` (decimal), `multi_descendant_deduction_base` (decimal), `regional_deductions_total` (decimal), `regional_net_tax_liability_before_floor` (decimal)
- sub-scopes: —
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_multi_descendant_deduction` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `Extremadura_als_deductions` — `src/ccaa/2026/extremadura/extremadura_als_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraAlsPatientAndFamilyDeduction`**

- entradas: `descendant_or_ascendant_diagnosed_with_als` (boolean), `spouse_or_partner_diagnosed_with_als` (boolean), `taxpayer_diagnosed_with_als` (boolean), `taxpayers_sharing_relative_deduction` (integer), `taxpayers_sharing_spouse_deduction` (integer)
- internos: `amount_per_diagnosed_person` (money), `relative_share` (decimal), `spouse_or_partner_share` (decimal)
- sub-scopes: —
- salidas: `als_patient_and_family_deduction` (money)

**`ExtremaduraAlsSubsidyDeduction`**

- entradas: `als_subsidy_in_taxable_base` (money), `regional_general_average_tax_rate` (optional of decimal)
- internos: —
- sub-scopes: —
- salidas: `als_subsidy_deduction` (money)

### `Extremadura_birth_and_foster_deductions` — `src/ccaa/2026/extremadura/extremadura_birth_and_foster_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraBirthOrAdoptionDeduction`**

- entradas: `birth_or_adoption_ordinals` (list of integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_child` (list of money), `income_limit_met` (boolean), `sharing_share` (decimal), `total_amount` (money)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money)

**`ExtremaduraFosterCareDeduction`**

- entradas: `foster_care_cohabitation_days` (list of integer), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_minor` (list of money), `sharing_share` (decimal), `total_amount` (money)
- sub-scopes: —
- salidas: `foster_care_deduction` (money)

**`ExtremaduraMultipleBirthDeduction`**

- entradas: `children_count` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `municipality_population` (integer), `savings_tax_base` (money), `single_parent_with_two_children` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_child` (money), `article_12_bis_applies` (boolean), `income_limit_met` (boolean), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `multiple_birth_deduction` (money)

### `Extremadura_business_investment_deduction` — `src/ccaa/2026/extremadura/extremadura_business_investment_deduction.catala_en.md`

Dependencias: —

#### Scopes

**`ExtremaduraCompanyInvestmentDeduction`**

- entradas: `investment_amounts` (money), `requirements_met` (boolean)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `company_investment_deduction` (money)

### `Extremadura_care_deductions` — `src/ccaa/2026/extremadura/extremadura_care_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraChildCareDeduction`**

- entradas: `child_care_expenses` (money), `family_unit_child_care_expenses` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `municipality_population` (integer), `requirements_met` (boolean), `savings_tax_base` (money), `single_parent_with_two_children` (boolean)
- internos: `article_12_bis_applies` (boolean), `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money), `prorated_maximum_deduction` (money)
- sub-scopes: —
- salidas: `child_care_deduction` (money)

**`ExtremaduraDisabledRelativeCareDeduction`**

- entradas: `disabled_relatives` (list of ExtremaduraDisabledRelative), `double_iprem` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `municipality_population` (integer), `savings_tax_base` (money), `single_parent_with_two_children` (boolean)
- internos: `amount_per_relative` (list of money), `article_12_bis_applies` (boolean), `income_limit_met` (boolean), `prorated_amounts` (list of decimal), `qualifying_relatives` (list of ExtremaduraDisabledRelative)
- sub-scopes: —
- salidas: `disabled_relative_care_deduction` (money)

#### Estructuras

**`ExtremaduraDisabledRelative`**

- datos: `cohabitation_at_least_half_period` (boolean), `dependency_assistance_pending_payment` (boolean), `disability_level` (Fiscal_types.DisabilityLevel), `judicial_incapacitation_or_representative_curatorship` (boolean), `patrimony_return_filing_obligation` (boolean), `relative_income` (money), `taxpayers_sharing_deduction` (integer)

### `Extremadura_deduction_limits` — `src/ccaa/2026/extremadura/extremadura_deduction_limits.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraDeductionsIncomeLimit`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `municipality_population` (integer), `savings_tax_base` (money), `single_parent_with_two_children` (boolean)
- internos: —
- sub-scopes: —
- salidas: `applicable_income_limit` (money), `article_12_bis_applies` (boolean), `income_limit_met` (boolean)

### `Extremadura_employment_and_widowhood_deductions` — `src/ccaa/2026/extremadura/extremadura_employment_and_widowhood_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraEmploymentIncomeDeduction`**

- entradas: `gross_employment_income` (money), `other_net_income_and_imputed_income` (money)
- internos: `amount` (money), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `employment_income_deduction` (money)

**`ExtremaduraWidowhoodDeduction`**

- entradas: `convicted_of_gender_violence_against_deceased_spouse` (boolean), `dependent_descendants_computing_for_allowance` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `municipality_population` (integer), `savings_tax_base` (money), `single_parent_with_two_children` (boolean), `widowed_taxpayer` (boolean)
- internos: `article_12_bis_applies` (boolean), `base_amount` (money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `widowhood_deduction` (money)

### `Extremadura_patronage_donations_deduction` — `src/ccaa/2026/extremadura/extremadura_patronage_donations_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraCulturalAndSportsPatronageDeduction`**

- entradas: `cultural_entity_donations` (money), `requirements_met` (boolean), `sports_sponsorship_donations` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `cultural_and_sports_patronage_deduction` (money)

### `Extremadura_primary_housing_deductions` — `src/ccaa/2026/extremadura/extremadura_primary_housing_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraPrimaryResidenceRentDeduction`**

- entradas: `accrual_date` (date), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `judicial_incapacitation_or_representative_curatorship` (boolean), `large_family_or_single_parent_with_two_children` (boolean), `large_family_title` (boolean), `municipality_population` (integer), `no_housing_investment_deduction_right` (boolean), `no_other_dwelling_within_75_km` (boolean), `rent_amounts_paid` (money), `rental_in_extremadura_and_tax_justified` (boolean), `savings_tax_base` (money), `single_parent_with_two_children` (boolean), `taxpayer_birth_date` (date), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `taxpayers_sharing_deduction` (integer)
- internos: `article_12_bis_applies` (boolean), `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money), `prorated_maximum_deduction` (money), `subjective_requirement_met` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `primary_residence_rent_deduction` (money)

**`ExtremaduraYoungOrTerrorismVictimHousingDeduction`**

- entradas: `accrual_date` (date), `filing_mode` (Fiscal_types.FilingMode), `first_housing` (boolean), `general_tax_base` (money), `housing_acquisition_or_rehabilitation_amounts` (money), `large_family_title` (boolean), `municipality_population` (integer), `protected_housing_with_maximum_legal_price` (boolean), `residence_in_extremadura` (boolean), `savings_tax_base` (money), `single_parent_with_two_children` (boolean), `taxpayer_birth_date` (date), `victim_of_terrorism_or_affected_person` (boolean)
- internos: `age_requirement_met` (boolean), `article_12_bis_applies` (boolean), `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction_base` (money), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `young_or_terrorism_victim_housing_deduction` (money)

### `Extremadura_relocation_deduction` — `src/ccaa/2026/extremadura/extremadura_relocation_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraRelocationDeduction`**

- entradas: `accrual_date` (date), `regional_gross_tax` (money), `relocation_requirements_met` (boolean), `taxpayer_birth_date` (date)
- internos: `age_requirement_met` (boolean), `coefficient` (decimal), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `relocation_deduction` (money)

### `Extremadura_rural_housing_deductions` — `src/ccaa/2026/extremadura/extremadura_rural_housing_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraRuralPrimaryResidenceDeduction`**

- entradas: `accrual_date` (date), `acquisition_or_rehabilitation_date` (date), `housing_acquisition_or_rehabilitation_amounts` (money), `municipality_population` (integer), `patrimony_increase_verified` (boolean), `public_subsidies_received` (money)
- internos: `coefficient` (decimal), `deduction_base` (money), `maximum_annual_deduction_base` (money), `maximum_total_deduction_base` (money)
- sub-scopes: —
- salidas: `rural_primary_residence_deduction` (money)

**`ExtremaduraYoungMortgageInterestDeduction`**

- entradas: `accrual_date` (date), `filing_mode` (Fiscal_types.FilingMode), `first_housing` (boolean), `general_tax_base` (money), `large_family_title` (boolean), `mortgage_interest_paid` (money), `municipality_population` (integer), `residence_in_extremadura` (boolean), `savings_tax_base` (money), `single_parent_with_two_children` (boolean), `taxpayer_birth_date` (date)
- internos: `age_requirement_met` (boolean), `article_12_bis_applies` (boolean), `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction_base` (money), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `young_mortgage_interest_deduction` (money)

### `Extremadura_scale` — `src/ccaa/2026/extremadura/extremadura_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`ExtremaduraGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`ExtremaduraGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `ExtremaduraGeneralScale`), `minimum_allocation_scope` (scope `ExtremaduraMinimumAllocation`), `savings_scale_scope` (scope `ExtremaduraSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`ExtremaduraMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`ExtremaduraSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Extremadura_school_materials_deduction` — `src/ccaa/2026/extremadura/extremadura_school_materials_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraSchoolMaterialsDeduction`**

- entradas: `accrual_date` (date), `descendants_birth_dates` (list of date), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `municipality_population` (integer), `savings_tax_base` (money), `single_parent_with_two_children` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_descendant` (money), `article_12_bis_applies` (boolean), `income_limit_met` (boolean), `qualifying_descendants_count` (integer), `school_age_descendants` (list of date), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `school_materials_deduction` (money)

### `Extremadura_small_municipality_deduction` — `src/ccaa/2026/extremadura/extremadura_small_municipality_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraSmallMunicipalityResidenceDeduction`**

- entradas: `contributor_total_taxable_base` (money), `family_unit_total_taxable_bases` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `municipality_population` (integer), `regional_gross_tax` (money), `savings_tax_base` (money), `single_parent_with_two_children` (boolean)
- internos: `article_12_bis_applies` (boolean), `attribution_share` (decimal), `coefficient` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `small_municipality_residence_deduction` (money)

### `Extremadura_tax_liability` — `src/ccaa/2026/extremadura/extremadura_tax_liability.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `regional_deductions` (list of money), `regional_general_gross_tax` (money), `regional_savings_gross_tax` (money)
- internos: `regional_deductions_total` (money), `regional_gross_tax` (money), `regional_half_of_article_68_deductions` (money), `regional_net_tax_liability_before_floor` (money)
- sub-scopes: —
- salidas: `regional_net_tax_liability` (money)

### `Extremadura_vacant_housing_and_rehabilitation_deductions` — `src/ccaa/2026/extremadura/extremadura_vacant_housing_and_rehabilitation_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraRuralRehabilitationForLeaseDeduction`**

- entradas: `period_days` (integer), `qualifying_days` (integer), `rehabilitation_investment_amounts` (money)
- internos: `coefficient` (decimal), `day_share` (decimal), `maximum_deduction_base` (money)
- sub-scopes: —
- salidas: `rural_rehabilitation_for_lease_deduction` (money)

**`ExtremaduraVacantHousingLeaseDeduction`**

- entradas: `net_reduced_rental_income` (money), `requirements_met` (boolean)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `vacant_housing_lease_deduction` (money)

### `Extremadura_veterinary_expenses_deduction` — `src/ccaa/2026/extremadura/extremadura_veterinary_expenses_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ExtremaduraVeterinaryExpensesDeduction`**

- entradas: `assistance_dog_veterinary_expenses` (money), `companion_animal_veterinary_expenses` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money), `veterinary_expenses_total` (money)
- sub-scopes: —
- salidas: `veterinary_expenses_deduction` (money)

### `Galicia_assistance_and_internet_deductions` — `src/ccaa/2026/galicia/galicia_assistance_and_internet_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`GaliciaDisabledSeniorAssistanceDeduction`**

- entradas: `accrual_date` (date), `filing_mode` (Fiscal_types.FilingMode), `public_or_concerted_residence_user` (boolean), `requires_assistance_or_reduced_mobility` (boolean), `tax_base_minus_personal_and_family_allowance` (money), `taxpayer_birth_date` (date), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `third_party_assistance_deduction_base` (money)
- internos: `coefficient` (decimal), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `disabled_senior_assistance_deduction` (money)

**`GaliciaHighSpeedInternetDeduction`**

- entradas: `contract_subscribed_in_period` (boolean), `internet_deduction_base` (money), `line_for_sole_household_use` (boolean), `provider_change_or_previous_lines` (boolean)
- internos: `coefficient` (decimal)
- sub-scopes: —
- salidas: `high_speed_internet_deduction` (money)

### `Galicia_birth_deduction` — `src/ccaa/2026/galicia/galicia_birth_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`GaliciaBirthOrAdoptionDeduction`**

- entradas: `child_disability_level` (Fiscal_types.DisabilityLevel), `child_position_among_qualifying_children` (integer), `multiple_birth` (boolean), `municipality_from_merger_or_incorporation` (boolean), `municipality_population` (integer), `periods_since_birth_or_adoption` (integer), `tax_base_minus_personal_and_family_allowance` (money), `taxpayers_sharing_deduction` (integer)
- internos: `base_deduction_amount` (money), `increment_coefficient` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money)

### `Galicia_care_and_rent_deductions` — `src/ccaa/2026/galicia/galicia_care_and_rent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`GaliciaChildcareDeduction`**

- entradas: `both_parents_registered_in_social_security` (boolean), `childcare_deduction_base` (money), `children_aged_three_or_less` (integer), `filing_mode` (Fiscal_types.FilingMode), `household_employee_registered_in_social_security` (boolean), `tax_base_minus_personal_and_family_allowance` (money), `taxpayers_sharing_deduction` (integer)
- internos: `coefficient` (decimal), `maximum_deduction` (money), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `childcare_deduction` (money)

**`GaliciaPrimaryResidenceRentDeduction`**

- entradas: `accrual_date` (date), `deposit_or_denunciation_evidence` (boolean), `filing_mode` (Fiscal_types.FilingMode), `lease_contract_date` (date), `minor_children_count` (integer), `rent_deduction_base` (money), `tax_base_before_minimum_reductions` (money), `taxpayer_birth_date` (date), `taxpayers_sharing_deduction` (integer), `tenant_disability_level` (Fiscal_types.DisabilityLevel)
- internos: `coefficient` (decimal), `disability_coefficient` (decimal), `maximum_deduction` (money), `sharing_share` (decimal), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `primary_residence_rent_deduction` (money)

### `Galicia_donations_and_agrarian_deductions` — `src/ccaa/2026/galicia/galicia_donations_and_agrarian_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaAgrarianCompanyInvestmentDeduction`**

- entradas: `investment_deduction_base` (money), `requirements_met` (boolean)
- internos: `coefficient` (decimal)
- sub-scopes: —
- salidas: `agrarian_company_investment_deduction` (money)

**`GaliciaResearchDonationsDeduction`**

- entradas: `donation_deduction_base` (money), `regional_gross_tax` (money)
- internos: `coefficient` (decimal), `donation_limit` (money)
- sub-scopes: —
- salidas: `research_donations_deduction` (money)

### `Galicia_empty_dwelling_deductions` — `src/ccaa/2026/galicia/galicia_empty_dwelling_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaEmptyDwellingLeaseDeduction`**

- entradas: `monthly_rent` (money), `ownership_share` (decimal), `regional_gross_tax` (money), `requirements_met` (boolean), `vacant_dwellings_leased` (integer)
- internos: `deduction_before_share` (money)
- sub-scopes: —
- salidas: `empty_dwelling_lease_deduction` (money)

**`GaliciaEmptyDwellingRefurbishmentDeduction`**

- entradas: `dwellings_leased_in_period` (integer), `regional_gross_tax` (money), `requirements_met` (boolean), `works_deduction_base` (money)
- internos: `coefficient` (decimal), `deduction_before_quota_limit` (money), `maximum_deduction_base` (money)
- sub-scopes: —
- salidas: `empty_dwelling_refurbishment_deduction` (money)

### `Galicia_energy_deductions` — `src/ccaa/2026/galicia/galicia_energy_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaEnergyEfficiencyWorksDeduction`**

- entradas: `certificate_fees_and_rates` (money), `ownership_share` (decimal), `requirements_met` (boolean), `works_deduction_base` (money)
- internos: `coefficient` (decimal), `maximum_deduction_base` (money), `prorated_certificate_fees` (money)
- sub-scopes: —
- salidas: `energy_efficiency_works_deduction` (money)

**`GaliciaRenewableClimatizationDeduction`**

- entradas: `installation_deduction_base` (money), `ownership_share` (decimal), `requirements_met` (boolean)
- internos: `coefficient` (decimal)
- sub-scopes: —
- salidas: `renewable_climatization_deduction` (money)

### `Galicia_family_deductions` — `src/ccaa/2026/galicia/galicia_family_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaChildrenFamilyDeduction`**

- entradas: `descendants_generating_allowance` (integer), `large_family_special_category` (boolean), `large_family_title` (boolean), `qualifying_children_count` (integer), `taxpayer_or_descendant_disability_at_least_65` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `disability_coefficient` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `large_family_deduction` (money), `two_descendants_family_deduction` (money)

**`GaliciaFosterCareDeduction`**

- entradas: `fostered_minors_count` (integer), `preadoptive_fostered_minors_adopted_in_period` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `sharing_share` (decimal)
- sub-scopes: —
- salidas: `foster_care_deduction` (money)

### `Galicia_heritage_and_village_deductions` — `src/ccaa/2026/galicia/galicia_heritage_and_village_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaHistoricCentreRehabilitationDeduction`**

- entradas: `rehabilitation_deduction_base` (money), `requirements_met` (boolean)
- internos: `coefficient` (decimal)
- sub-scopes: —
- salidas: `historic_centre_rehabilitation_deduction` (money)

**`GaliciaModelVillageHousingDeduction`**

- entradas: `acquisition_deduction_base` (money), `housing_is_habitual_residence` (boolean), `requirements_met` (boolean)
- internos: `coefficient` (decimal), `maximum_deduction_base` (money)
- sub-scopes: —
- salidas: `model_village_housing_deduction` (money)

### `Galicia_isd_agrarian_and_forest_reductions` — `src/ccaa/2026/galicia/galicia_isd_agrarian_and_forest_reductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaIsdAgrarianExploitationReduction`**

- entradas: `donated_agrarian_exploitation_value` (money), `donee_keeps_exploitation_and_farmer_condition_five_years` (boolean), `donee_relationship_within_allowed_degrees` (boolean), `donor_completed_age` (integer), `donor_permanent_absolute_or_greater_disability` (boolean), `donor_was_professional_farmer_and_lost_condition` (boolean), `exploitation_activity_over_two_years` (boolean)
- internos: —
- sub-scopes: —
- salidas: `agrarian_exploitation_reduction` (money), `agrarian_exploitation_reduction_applies` (boolean)

**`GaliciaIsdForestLandReduction`**

- entradas: `association_certificate_provided` (boolean), `forest_plots_value` (money), `ownership_kept_for_remaining_commitment_term` (boolean), `plots_in_forest_owners_joint_management_association` (boolean)
- internos: —
- sub-scopes: —
- salidas: `forest_land_reduction` (money), `forest_land_reduction_applies` (boolean)

**`GaliciaIsdRuralLandReduction`**

- entradas: `acquisition_formalized_in_public_deed` (boolean), `construction_affect_to_operating_exploitation` (boolean), `construction_incorporated_to_land_management_instruments` (boolean), `construction_on_rural_land_value` (money), `donee_relationship_within_allowed_degrees` (boolean), `plots_kept_out_of_abandonment_five_years` (boolean), `plots_not_abandoned_or_abandonment_reverted_within_one_year` (boolean), `rural_plots_value` (money)
- internos: `reduction_eligible_value` (money)
- sub-scopes: —
- salidas: `rural_land_reduction` (money), `rural_land_reduction_applies` (boolean)

### `Galicia_isd_donation_reduction_rules` — `src/ccaa/2026/galicia/galicia_isd_donation_reduction_rules.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaIsdDonationReductionRules`**

- entradas: `asset_or_right_value` (money), `charges_and_encumbrances_amount` (money), `proportional_deductible_debts_amount` (money), `reduction_requested_by_taxpayer` (boolean), `state_reduction_based_on_asset_nature` (boolean)
- internos: —
- sub-scopes: —
- salidas: `reduction_base` (money), `regional_reductions_available` (boolean)

### `Galicia_isd_home_and_family_business_reductions` — `src/ccaa/2026/galicia/galicia_isd_home_and_family_business_reductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaIsdFamilyBusinessReduction`**

- entradas: `assets_covered_by_wealth_tax_business_exemption` (boolean), `business_activity_period_over_two_years` (boolean), `donated_business_acquisition_value` (money), `donee_keeps_assets_and_exemption_five_years` (boolean), `donee_relationship_within_allowed_degrees` (boolean), `donor_ceased_director_functions_within_one_year` (boolean), `donor_completed_age` (integer), `donor_permanent_absolute_or_greater_disability` (boolean), `management_centre_kept_five_years` (boolean), `management_centre_or_tax_domicile_in_galicia` (boolean)
- internos: —
- sub-scopes: —
- salidas: `family_business_reduction` (money), `family_business_reduction_applies` (boolean)

**`GaliciaIsdFirstHomeDonationReduction`**

- entradas: `donation_amount` (money), `donation_formalized_in_public_deed` (boolean), `donation_paid_pending_price_or_third_party_financing` (boolean), `donee_completed_age` (integer), `donee_income_tax_base_minus_allowance` (money), `donee_is_gender_violence_victim` (boolean), `donee_owns_another_home` (boolean), `first_donation_date` (date), `home_acquisition_date` (optional of date), `home_is_donee_first_habitational_home` (boolean), `home_located_in_galicia` (boolean), `previous_donations_to_same_donee_amount` (money), `purpose_declaration_simultaneous_with_donation` (boolean)
- internos: `acquisition_deadline` (date), `donations_within_limit` (boolean), `donee_income_within_limit` (boolean), `home_acquired_within_deadline` (boolean), `qualifying_donee` (boolean)
- sub-scopes: —
- salidas: `first_home_donation_reduction` (money), `first_home_donation_reduction_applies` (boolean)

### `Galicia_isd_inheritance_liquidation` — `src/ccaa/2026/galicia/galicia_isd_inheritance_liquidation.catala_en.md`

Dependencias: `Fiscal_types`, `Galicia_isd_multiplier_coefficient`, `Galicia_isd_tariff`, `Isd_state_tariff_and_tax`

#### Scopes

**`GaliciaIsdInheritanceLiquidation`**

- entradas: `accumulated_previous_taxable_bases` (money), `completed_age` (integer), `life_insurance_reduction` (money), `other_compatible_reductions` (money), `preexisting_wealth` (money), `previous_disability_reduction` (money), `previous_relationship_reduction` (money), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup), `taxable_base` (money), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel)
- internos: `current_tax_exact` (decimal), `theoretical_tax_exact` (decimal)
- sub-scopes: `coefficient_scope` (scope `Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient`), `tariff_scope` (scope `Galicia_isd_tariff.GaliciaIsdTariff`)
- salidas: `disability_reduction` (money), `gross_tax` (money), `group_i_deduction` (money), `multiplier_coefficient` (decimal), `net_tax` (money), `reduced_taxable_base` (money), `relationship_reduction` (money), `tax_liability` (money), `theoretical_taxable_base` (money)

**`GaliciaSuccessionTitle`**

- entradas: `agreement_date` (optional of date), `deceased_on` (optional of date), `succession_kind` (GaliciaSuccessionKind)
- internos: —
- sub-scopes: —
- salidas: `accrual_date` (optional of date), `present_transfer` (boolean), `transferor_gain_or_loss_excluded` (boolean)

#### Enumeraciones

**`GaliciaSuccessionKind`**

- variantes: `OrdinaryInheritance`, `PresentImprovementAgreement`, `DeferredImprovementAgreement`, `ApartacionAgreement`

### `Galicia_isd_multiplier_coefficient` — `src/ccaa/2026/galicia/galicia_isd_multiplier_coefficient.catala_en.md`

Dependencias: `Isd_state_tariff_and_tax`

#### Scopes

**`GaliciaIsdDonationTaxLiability`**

- entradas: `gross_tax` (money), `preexisting_wealth` (money), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup)
- internos: —
- sub-scopes: `coefficient_scope` (scope `GaliciaIsdMultiplierCoefficient`)
- salidas: `multiplier_coefficient` (decimal), `tax_liability` (money)

**`GaliciaIsdMultiplierCoefficient`**

- entradas: `preexisting_wealth` (money), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup)
- internos: `applicable_coefficient` (decimal)
- sub-scopes: —
- salidas: `multiplier_coefficient` (decimal)

### `Galicia_isd_new_business_and_fire_reductions` — `src/ccaa/2026/galicia/galicia_isd_new_business_and_fire_reductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaIsdNewBusinessReduction`**

- entradas: `acceptance_formalized_in_public_deed_with_purpose` (boolean), `activity_and_investment_level_maintained` (boolean), `business_constituted_or_acquired_within_six_months` (boolean), `donation_amount` (money), `donee_disability_degree_at_least_33` (boolean), `donee_income_tax_base_minus_allowance` (money), `donee_net_wealth_excluding_habitual_home` (money), `employment_contract_maintained_four_years` (boolean), `management_centre_kept_four_years` (boolean), `management_centre_or_tax_domicile_in_galicia` (boolean), `previous_donations_to_same_donee_amount` (money)
- internos: `donations_within_statutory_limit` (boolean), `statutory_limit` (money)
- sub-scopes: —
- salidas: `new_business_reduction` (money), `new_business_reduction_applies` (boolean)

**`GaliciaIsdWildfireRepairReduction`**

- entradas: `acquisition_formalized_in_public_deed` (boolean), `donated_amount` (money), `donation_date` (date), `donee_previous_wealth` (money), `goods_destined_to_repair_within_twelve_months` (boolean), `previous_reductions_to_same_taxpayer_amount` (money), `public_aid_and_insurance_received` (money), `suffered_damage_amount` (money)
- internos: `damage_not_covered_amount` (money), `donation_within_eligibility_dates` (boolean), `reduction_limit` (money)
- sub-scopes: —
- salidas: `wildfire_repair_reduction` (money), `wildfire_repair_reduction_applies` (boolean)

### `Galicia_isd_ordinary_liquidation` — `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md`

Dependencias: `Galicia_isd_multiplier_coefficient`, `Galicia_isd_tariff`, `Isd_donation_reductions`, `Isd_donation_taxable_base`, `Isd_state_tariff_and_tax`, `Isd_transfer_and_taxable_event`

#### Scopes

**`GaliciaIsdOrdinaryLiquidation`**

- entradas: `asset_value` (money), `assets_covered_by_article_20_6` (boolean), `deductible_charges` (money), `deductible_debts` (money), `donation_formalized_in_public_deed` (boolean), `donee_acceptance_proven` (boolean), `donee_bears_charge_below_value` (boolean), `liberality_proven` (boolean), `merit_or_service_rendered_to_donor` (boolean), `onerous_consideration_paid` (boolean), `preexisting_wealth` (money), `real_estate_located_abroad` (boolean), `real_obligation_to_contribute` (boolean), `recipient_is_legal_person` (boolean), `recipient_is_physical_person` (boolean), `regional_coefficients_approved` (boolean), `regional_reductions` (list of Isd_donation_reductions.IsdDonationReduction), `regional_reductions_regulated` (boolean), `regional_regulation_applicable` (boolean), `regional_scale_approved` (boolean), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup), `service_constitutes_payable_debt` (boolean), `state_reductions` (list of Isd_donation_reductions.IsdDonationReduction), `taxpayer_or_donor_not_resident` (boolean), `title_is_succession_or_life_insurance` (boolean)
- internos: `applicable_coefficient` (decimal), `applicable_gross_tax` (money), `applicable_tax_liability` (money), `donation_transfer` (boolean), `lucrative_inter_vivos_transfer` (boolean), `ordinary_galicia_resident_scope` (boolean), `recipient_facts_coherent` (boolean), `regional_coefficient_applies` (boolean), `regional_tariff_applies` (boolean)
- sub-scopes: `base_scope` (scope `Isd_donation_taxable_base.IsdDonationTaxableBase`), `classification_scope` (scope `Isd_transfer_and_taxable_event.IsdTransferClassification`), `reductions_scope` (scope `Isd_donation_reductions.IsdDonationTaxableBaseReductions`), `regional_tariff_scope` (scope `Galicia_isd_tariff.GaliciaIsdTariff`), `regional_tax_scope` (scope `Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability`), `state_coefficient_scope` (scope `Isd_state_tariff_and_tax.IsdMultiplierCoefficient`), `state_tariff_scope` (scope `Isd_state_tariff_and_tax.IsdStateTariff`), `taxable_event_scope` (scope `Isd_transfer_and_taxable_event.IsdDonationTaxableEvent`)
- salidas: `gross_tax` (optional of money), `liquidation_status` (IsdOrdinaryLiquidationStatus), `multiplier_coefficient` (optional of decimal), `tariff_origin` (optional of IsdOrdinaryTariffOrigin), `tax_liability` (optional of money), `taxable_base` (optional of money), `taxable_base_after_reductions` (optional of money), `transfer_nature` (Isd_transfer_and_taxable_event.IsdTransferNature)

#### Enumeraciones

**`IsdOrdinaryLiquidationStatus`**

- variantes: `Determined`, `NotSubjectArticle3Two`, `Indeterminate`

**`IsdOrdinaryTariffOrigin`**

- variantes: `StateTariff`, `GaliciaRegionalTariff`

### `Galicia_isd_tariff` — `src/ccaa/2026/galicia/galicia_isd_tariff.catala_en.md`

Dependencias: `Fiscal_math`, `Isd_state_tariff_and_tax`

#### Scopes

**`GaliciaIsdTariff`**

- entradas: `donation_formalized_in_public_deed` (boolean), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup), `taxable_base` (money)
- internos: `donation_scale` (list of Fiscal_math.ScaleBracket), `general_scale` (list of Fiscal_math.ScaleBracket), `groups_iii_and_iv_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `scale_scope` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `applicable_scale` (list of Fiscal_math.ScaleBracket), `gross_tax` (money)

### `Galicia_market_and_project_deductions` — `src/ccaa/2026/galicia/galicia_market_and_project_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaExpansionMarketInvestmentDeduction`**

- entradas: `investment_deduction_base` (money), `requirements_met` (boolean)
- internos: `coefficient` (decimal), `instalment_share` (decimal), `total_deduction` (decimal)
- sub-scopes: —
- salidas: `expansion_market_investment_deduction` (money)

**`GaliciaSpecialInterestProjectInvestmentDeduction`**

- entradas: `investment_deduction_base` (money), `requirements_met` (boolean)
- internos: `coefficient` (decimal), `maximum_deduction_base` (money)
- sub-scopes: —
- salidas: `special_interest_project_investment_deduction` (money)

### `Galicia_minimum` — `src/ccaa/2026/galicia/galicia_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`GaliciaAscendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`GaliciaDescendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`GaliciaDisabilityAllowance`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`GaliciaPersonalAndFamilyAllowance`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`GaliciaTaxpayerAllowance`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Galicia_new_company_deductions` — `src/ccaa/2026/galicia/galicia_new_company_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaNewCompanyFinancingDeduction`**

- entradas: `innovative_technology_or_university_entity` (boolean), `investment_deduction_base` (money), `loaned_or_guaranteed_deduction_base` (money), `participation_and_entity_requirements_met` (boolean)
- internos: `coefficient` (decimal)
- sub-scopes: —
- salidas: `new_company_financing_deduction` (money)

**`GaliciaNewCompanyInvestmentDeduction`**

- entradas: `innovative_technology_or_university_entity` (boolean), `investment_deduction_base` (money), `participation_and_entity_requirements_met` (boolean)
- internos: `additional_coefficient` (decimal), `coefficient` (decimal)
- sub-scopes: —
- salidas: `new_company_investment_deduction` (money)

### `Galicia_scale` — `src/ccaa/2026/galicia/galicia_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`GaliciaGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`GaliciaGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `GaliciaGeneralScale`), `minimum_allocation_scope` (scope `GaliciaMinimumAllocation`), `savings_scale_scope` (scope `GaliciaSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`GaliciaMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`GaliciaSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Galicia_school_materials_deduction` — `src/ccaa/2026/galicia/galicia_school_materials_deduction.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaSchoolMaterialsDeduction`**

- entradas: `computable_family_members` (decimal), `descendants` (list of GaliciaSchoolMaterialsExpense), `family_income` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money), `per_capita_family_income` (decimal)
- sub-scopes: —
- salidas: `school_materials_deduction` (money)

#### Estructuras

**`GaliciaSchoolMaterialsExpense`**

- datos: `deductible_expense` (money), `public_scholarship_for_same_school_year` (boolean)

### `Galicia_subsidy_deductions` — `src/ccaa/2026/galicia/galicia_subsidy_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`GaliciaAlsSubsidyDeduction`**

- entradas: `regional_general_average_tax_rate` (optional of decimal), `subsidy_deduction_base` (money)
- internos: —
- sub-scopes: —
- salidas: `als_subsidy_deduction` (money)

**`GaliciaForestFireSubsidyDeduction`**

- entradas: `regional_general_average_tax_rate` (optional of decimal), `subsidy_deduction_base` (money)
- internos: —
- sub-scopes: —
- salidas: `forest_fire_subsidy_deduction` (money)

**`GaliciaThalidomideAidDeduction`**

- entradas: `regional_general_average_tax_rate` (optional of decimal), `subsidy_deduction_base` (money)
- internos: —
- sub-scopes: —
- salidas: `thalidomide_aid_deduction` (money)

### `Galicia_tax_liability` — `src/ccaa/2026/galicia/galicia_tax_liability.catala_en.md`

Dependencias: `Galicia_scale`

#### Scopes

**`GaliciaTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `regional_deductions_total` (money), `regional_half_of_article_68_deductions` (money), `regional_net_tax_liability_before_floor` (money)
- sub-scopes: `gross_tax_scope` (scope `Galicia_scale.GaliciaGrossTax`)
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `BalearicIslands_birth_and_adoption_deductions` — `src/ccaa/2026/illes_balears/balearicislands_birth_and_adoption_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsAdoptionDeduction`**

- entradas: `adopted_child_order` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_or_single_parent_category` (boolean), `regional_birth_public_aid_received` (boolean), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `full_deduction` (decimal), `income_limit` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `adoption_deduction` (money)

**`BalearicIslandsBirthDeduction`**

- entradas: `both_parents_entitled_and_separate_filing` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_or_single_parent_category` (boolean), `newborn_child_order` (integer), `regional_birth_public_aid_received` (boolean), `savings_tax_base` (money)
- internos: `applicable_deduction` (decimal), `full_deduction` (decimal), `income_limit` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `birth_deduction` (money)

### `BalearicIslands_care_deductions` — `src/ccaa/2026/illes_balears/balearicislands_care_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsChildcareDeduction`**

- entradas: `accrual_date` (date), `care_employee_registered_with_social_security` (boolean), `childcare_expenses` (money), `days_under_six` (integer), `disability_level` (Fiscal_types.DisabilityLevel), `entitled_to_disability_allowance` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_general_or_single_parent_category` (boolean), `large_family_special_category` (boolean), `paid_by_means_other_than_cash` (boolean), `period_days` (integer), `savings_tax_base` (money), `self_employment_days_in_period` (integer), `taxpayer_birth_date` (date), `taxpayer_works_for_third_parties_or_self_employed` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `deduction_amount` (decimal), `deduction_rate` (decimal), `enhanced_rate_applies` (boolean), `income_limit` (decimal), `income_limit_met` (boolean), `maximum_deduction` (decimal), `requirements_met` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `childcare_deduction` (money)

**`BalearicIslandsElderlyOrDisabledCareDeduction`**

- entradas: `care_expenses` (money), `care_recipients` (list of BalearicIslandsCareRecipient), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money)
- internos: `deduction_per_recipient` (list of decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `elderly_or_disabled_care_deduction` (money)

#### Estructuras

**`BalearicIslandsCareRecipient`**

- datos: `care_expenses` (money), `taxpayers_sharing_deduction` (integer)

### `BalearicIslands_company_investment_deduction` — `src/ccaa/2026/illes_balears/balearicislands_company_investment_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsCompanyInvestmentDeduction`**

- entradas: `investments` (list of BalearicIslandsCompanyInvestment), `tax_year` (integer)
- internos: `annual_cap` (decimal), `pending_deduction_per_investment` (list of decimal), `university_participation_present` (boolean)
- sub-scopes: —
- salidas: `company_investment_deduction` (money)

#### Estructuras

**`BalearicIslandsCompanyInvestment`**

- datos: `deduction_applied_in_prior_years` (money), `invested_amount` (money), `investment_year` (integer), `university_or_research_center_participated` (boolean)

### `BalearicIslands_cultural_and_research_donations_deductions` — `src/ccaa/2026/illes_balears/balearicislands_cultural_and_research_donations_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsCulturalPatronageDeduction`**

- entradas: `contract_days` (integer), `cultural_patronage_amount` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `own_project_of_the_administration` (boolean), `savings_tax_base` (money)
- internos: `generic_deduction` (decimal), `income_limit_met` (boolean), `own_project_deduction` (decimal)
- sub-scopes: —
- salidas: `cultural_patronage_deduction` (money), `cultural_patronage_own_project_deduction` (money)

**`BalearicIslandsResearchDonationsDeduction`**

- entradas: `regional_gross_tax` (money), `requirements_met` (boolean), `research_donations_amount` (money)
- internos: `donation_deduction` (decimal), `gross_tax_cap` (decimal)
- sub-scopes: —
- salidas: `research_donations_deduction` (money)

**`BalearicIslandsSportsPatronageDeduction`**

- entradas: `contract_days` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `sports_patronage_amount` (money)
- internos: `deduction_amount` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `sports_patronage_deduction` (money)

### `BalearicIslands_disability_and_ela_deductions` — `src/ccaa/2026/illes_balears/balearicislands_disability_and_ela_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsDisabilityDeduction`**

- entradas: `disabled_family_members` (list of BalearicIslandsDisabledFamilyMember), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money)
- internos: `amount_per_member` (list of money), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `disability_deduction` (money)

**`BalearicIslandsElaExpensesDeduction`**

- entradas: `ela_expenses` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money)
- internos: `deductible_expenses` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `ela_expenses_deduction` (money)

#### Estructuras

**`BalearicIslandsDisabledFamilyMember`**

- datos: `disability_level` (Fiscal_types.DisabilityLevel), `disability_type` (BalearicIslandsDisabilityType)

#### Enumeraciones

**`BalearicIslandsDisabilityType`**

- variantes: `PhysicalOrSensory`, `Intellectual`

### `BalearicIslands_education_deductions` — `src/ccaa/2026/illes_balears/balearicislands_education_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsForeignLanguageLearningDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `language_expenses` (list of money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `aggregate_cap` (decimal), `deductible_expenses` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `foreign_language_learning_deduction` (money)

**`BalearicIslandsHigherEducationAwayFromIslandDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `qualifying_descendants_count` (integer), `regional_gross_tax` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `deduction_before_cap` (decimal), `gross_tax_cap` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `higher_education_away_from_island_deduction` (money)

**`BalearicIslandsTextbooksDeduction`**

- entradas: `enhanced_cap_circumstances_met` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_general_or_single_parent_category` (boolean), `large_family_special_category` (boolean), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer), `textbook_expenses` (list of money)
- internos: `cap_per_child` (decimal), `deductible_expenses` (list of decimal), `deduction_per_child` (list of decimal), `income_limit` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `textbooks_deduction` (money)

### `BalearicIslands_home_sustainability_and_mortgage_deductions` — `src/ccaa/2026/illes_balears/balearicislands_home_sustainability_and_mortgage_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsSustainabilityInvestmentDeduction`**

- entradas: `energy_rating_improved` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `investment_amount` (money), `landlord_requirements_met` (boolean), `savings_tax_base` (money)
- internos: `deductible_base` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `sustainability_investment_deduction` (money)

**`BalearicIslandsVariableMortgageInterestDeduction`**

- entradas: `bank_certificate_available` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `interest_paid_in_previous_year` (money), `interest_paid_in_tax_year` (money), `savings_tax_base` (money)
- internos: `income_limit_met` (boolean), `interest_cost_increase` (decimal)
- sub-scopes: —
- salidas: `variable_mortgage_interest_deduction` (money)

### `BalearicIslands_landlord_and_occupied_home_deductions` — `src/ccaa/2026/illes_balears/balearicislands_landlord_and_occupied_home_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsIllegallyOccupiedHomeDeduction`**

- entradas: `deductible_expenses` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money)
- internos: `deductible_expenses_share` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `illegally_occupied_home_deduction` (money)

**`BalearicIslandsLandlordExpensesDeduction`**

- entradas: `expenses_paid` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `rented_to_public_administration` (boolean), `requirements_met` (boolean), `savings_tax_base` (money)
- internos: `deductible_expenses` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `landlord_expenses_deduction` (money)

**`BalearicIslandsLandlordInsurancePremiumDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `insurance_premiums_paid` (money), `requirements_met` (boolean), `savings_tax_base` (money)
- internos: `deductible_expenses` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `landlord_insurance_premium_deduction` (money)

**`BalearicIslandsLeaseRenewalDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `net_rental_income` (money), `period_days` (integer), `requirements_met` (boolean), `savings_tax_base` (money)
- internos: `deductible_income` (decimal), `income_limit_met` (boolean), `per_dwelling_cap` (decimal)
- sub-scopes: —
- salidas: `lease_renewal_deduction` (money)

### `BalearicIslands_language_and_third_sector_donations_deductions` — `src/ccaa/2026/illes_balears/balearicislands_language_and_third_sector_donations_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsCatalanLanguageDonationsDeduction`**

- entradas: `donations_amount` (money), `regional_gross_tax` (money), `requirements_met` (boolean)
- internos: `donation_deduction` (decimal), `gross_tax_cap` (decimal)
- sub-scopes: —
- salidas: `catalan_language_donations_deduction` (money)

**`BalearicIslandsThirdSectorDonationsDeduction`**

- entradas: `certificate_available` (boolean), `donations_amount` (money)
- internos: `deductible_base` (decimal)
- sub-scopes: —
- salidas: `third_sector_donations_deduction` (money)

### `BalearicIslands_minimum` — `src/ccaa/2026/illes_balears/balearicislands_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`BalearicIslandsAscendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `regional_ascendant_amounts` (list of money), `regional_ascendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`BalearicIslandsDescendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `regional_descendant_amounts` (list of money), `regional_descendants_prorated_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

**`BalearicIslandsDisabilityAllowance`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean)
- internos: `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Minimo_personal.Ascendant), `disability_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_ascendants_disability_allowance` (money), `regional_contributor_disability_allowance` (money), `regional_descendants_disability_allowance` (money), `regional_disability_allowance` (money)

**`BalearicIslandsPersonalAndFamilyAllowance`**

- entradas: `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

**`BalearicIslandsTaxpayerAllowance`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `BalearicIslands_rent_deductions` — `src/ccaa/2026/illes_balears/balearicislands_rent_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsJobRelocationRentDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `rent_paid` (money), `requirements_met` (boolean), `savings_tax_base` (money)
- internos: `deduction_amount` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `job_relocation_rent_deduction` (money)

**`BalearicIslandsPrimaryResidenceRentDeduction`**

- entradas: `enhanced_tier_circumstances_met` (boolean), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_general_or_single_parent_category` (boolean), `large_family_special_category` (boolean), `rent_paid` (money), `requirements_met` (boolean), `savings_tax_base` (money), `taxpayer_age` (integer), `taxpayer_carries_out_labour_or_professional_activity` (boolean)
- internos: `enhanced_tier_deduction` (decimal), `income_limit` (decimal), `income_limit_met` (boolean), `standard_tier_deduction` (decimal)
- sub-scopes: —
- salidas: `primary_residence_rent_deduction` (money)

### `BalearicIslands_scale` — `src/ccaa/2026/illes_balears/balearicislands_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`BalearicIslandsGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`BalearicIslandsGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)
- sub-scopes: `general_scale_scope` (scope `BalearicIslandsGeneralScale`), `minimum_allocation_scope` (scope `BalearicIslandsMinimumAllocation`), `savings_scale_scope` (scope `BalearicIslandsSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`BalearicIslandsMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`BalearicIslandsSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money), `regional_savings_scale_tax` (money)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `BalearicIslands_selfemployment_and_hard_to_fill_deductions` — `src/ccaa/2026/illes_balears/balearicislands_selfemployment_and_hard_to_fill_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsHardToFillPostDeduction`**

- entradas: `days_at_destination` (integer), `destination_island` (BalearicIslandsDestinationIsland), `eligible_expenses` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `period_days` (integer), `savings_tax_base` (money)
- internos: `annual_cap` (decimal), `deduction_amount` (decimal), `income_limit_met` (boolean), `island_adjustment_coefficient` (decimal)
- sub-scopes: —
- salidas: `hard_to_fill_post_deduction` (money)

**`BalearicIslandsSelfEmploymentStartupDeduction`**

- entradas: `activity_mainly_in_the_balearic_islands` (boolean), `filing_mode` (Fiscal_types.FilingMode), `first_time_census_registration` (boolean), `general_tax_base` (money), `remains_in_census_at_least_one_year` (boolean), `savings_tax_base` (money)
- internos: `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `selfemployment_startup_deduction` (money)

#### Enumeraciones

**`BalearicIslandsDestinationIsland`**

- variantes: `Mallorca`, `Formentera`, `OtherIsland`

### `BalearicIslands_subsidy_average_rate_deductions` — `src/ccaa/2026/illes_balears/balearicislands_subsidy_average_rate_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`BalearicIslandsCivilProtectionEmergencyAidDeduction`**

- entradas: `regional_general_average_tax_rate` (optional of decimal), `subsidy_included_in_regional_general_base` (money)
- internos: `applicable_average_tax_rate` (decimal)
- sub-scopes: —
- salidas: `civil_protection_emergency_aid_deduction` (money)

**`BalearicIslandsMiddleEastWarAidDeduction`**

- entradas: `business_net_income` (money), `includes_business_income` (boolean), `regional_general_average_tax_rate` (optional of decimal), `subsidy_included_in_regional_general_base` (money), `subsidy_share_of_gross_income` (decimal), `total_gross_income` (money)
- internos: `applicable_average_tax_rate` (decimal), `deduction_base` (decimal), `proportional_business_income` (decimal)
- sub-scopes: —
- salidas: `middle_east_war_aid_deduction` (money)

**`BalearicIslandsThalidomideAidDeduction`**

- entradas: `aid_included_in_regional_general_base` (money), `regional_general_average_tax_rate` (optional of decimal)
- internos: `applicable_average_tax_rate` (decimal)
- sub-scopes: —
- salidas: `thalidomide_aid_deduction` (money)

### `BalearicIslands_tax_liability` — `src/ccaa/2026/illes_balears/balearicislands_tax_liability.catala_en.md`

Dependencias: `BalearicIslands_scale`, `Fiscal_types`

#### Scopes

**`BalearicIslandsTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `regional_deductions_total` (money), `regional_half_of_article_68_deductions` (money), `regional_net_tax_liability_before_floor` (money)
- sub-scopes: `gross_tax_scope` (scope `BalearicIslands_scale.BalearicIslandsGrossTax`)
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `LaRioja_agrarian_and_celiac_deductions` — `src/ccaa/2026/la_rioja/larioja_agrarian_and_celiac_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaAgrarianFeesDeduction`**

- entradas: `fees_paid_by_contributor` (list of money)
- internos: `deduction_amounts` (list of decimal), `deduction_limit` (money)
- sub-scopes: —
- salidas: `agrarian_fees_deduction` (money)

**`LaRiojaCeliacDeduction`**

- entradas: `family_members` (list of LaRiojaCeliacFamilyMember)
- internos: `member_amounts` (list of decimal)
- sub-scopes: —
- salidas: `celiac_deduction` (money)

#### Estructuras

**`LaRiojaCeliacFamilyMember`**

- datos: `celiac_condition_certified` (boolean), `taxpayers_sharing_deduction` (integer)

### `LaRioja_birth_and_adoption_deduction` — `src/ccaa/2026/la_rioja/larioja_birth_and_adoption_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaBirthOrAdoptionDeduction`**

- entradas: `born_or_adopted_children` (list of LaRiojaBornOrAdoptedChild), `filing_mode` (Fiscal_types.FilingMode), `taxpayers_sharing_deduction` (integer)
- internos: `child_deduction_amounts` (list of decimal)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money)

#### Estructuras

**`LaRiojaBornOrAdoptedChild`**

- datos: `child_order` (integer), `multiple_birth` (boolean), `other_parent_child_order` (optional of integer)

### `LaRioja_childcare_deductions` — `src/ccaa/2026/la_rioja/larioja_childcare_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaChildcareDeduction`**

- entradas: `children` (list of LaRiojaChildcareExpense), `income_limit_met` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `child_amounts` (list of decimal)
- sub-scopes: —
- salidas: `childcare_deduction` (money)

**`LaRiojaSmallMunicipalityChildcareDeduction`**

- entradas: `children` (list of LaRiojaChildcareExpense), `income_limit_met` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `child_amounts` (list of decimal)
- sub-scopes: —
- salidas: `small_municipality_childcare_deduction` (money)

**`LaRiojaUnderThreeMonthlyDeduction`**

- entradas: `children` (list of LaRiojaUnderThreeChildMonths), `taxpayers_sharing_deduction` (integer)
- internos: `child_amounts` (list of decimal)
- sub-scopes: —
- salidas: `under_three_monthly_deduction` (money)

#### Estructuras

**`LaRiojaChildcareExpense`**

- datos: `deductible_childcare_expenses` (money)

**`LaRiojaUnderThreeChildMonths`**

- datos: `qualifying_months` (integer)

### `LaRioja_deduction_limits` — `src/ccaa/2026/la_rioja/larioja_deduction_limits.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaDeductionsIncomeLimits`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_taxable_base` (money), `savings_taxable_base` (money)
- internos: `general_base_limit` (money)
- sub-scopes: —
- salidas: `income_limit_met` (boolean)

### `LaRioja_emancipated_young_deductions` — `src/ccaa/2026/la_rioja/larioja_emancipated_young_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaInternetAccessDeduction`**

- entradas: `accrual_date` (date), `annual_expenses` (money), `income_limit_met` (boolean), `resident_in_small_municipality` (boolean), `single_parent_family_unit` (boolean), `taxpayer_birth_date` (date), `taxpayers_sharing_deduction` (integer)
- internos: `applicable_rate` (decimal), `deduction_before_proration` (decimal), `young_taxpayer` (boolean)
- sub-scopes: —
- salidas: `internet_access_deduction` (money)

**`LaRiojaUtilitiesDeduction`**

- entradas: `accrual_date` (date), `annual_expenses` (money), `income_limit_met` (boolean), `resident_in_small_municipality` (boolean), `single_parent_family_unit` (boolean), `taxpayer_birth_date` (date), `taxpayers_sharing_deduction` (integer)
- internos: `applicable_rate` (decimal), `deduction_before_proration` (decimal), `young_taxpayer` (boolean)
- sub-scopes: —
- salidas: `utilities_deduction` (money)

### `LaRioja_foster_care_deduction` — `src/ccaa/2026/la_rioja/larioja_foster_care_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaFosterCareDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `foster_placements` (list of LaRiojaFosterPlacement), `taxpayers_sharing_deduction` (integer)
- internos: `individual_placement_amounts` (list of decimal), `short_stays_amount` (decimal), `short_stays_total_days` (integer)
- sub-scopes: —
- salidas: `foster_care_deduction` (money)

#### Estructuras

**`LaRiojaFosterPlacement`**

- datos: `adopted_by_same_family_in_period` (boolean), `cohabitation_days` (integer)

### `LaRioja_minimum` — `src/ccaa/2026/la_rioja/larioja_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`LaRiojaDescendantsDisabilityAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `descendants_disability_amounts` (list of money), `descendants_prorated_disability_amounts` (list of decimal)
- sub-scopes: —
- salidas: `regional_descendants_disability_allowance` (money)

**`LaRiojaPersonalAndFamilyAllowance`**

- entradas: `regional_descendants_disability_allowance` (money), `state_descendants_disability_allowance` (money), `state_personal_and_family_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_personal_and_family_allowance` (money)

### `LaRioja_patronage_and_heritage_deductions` — `src/ccaa/2026/la_rioja/larioja_patronage_and_heritage_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaAuthorsCulturalGoodsDonationDeduction`**

- entradas: `cultural_goods_valuation` (money)
- internos: —
- sub-scopes: —
- salidas: `authors_cultural_goods_donation_deduction` (money)

**`LaRiojaCulturalCompaniesDonationsDeduction`**

- entradas: `donations_to_cultural_companies` (money)
- internos: —
- sub-scopes: —
- salidas: `cultural_companies_donations_deduction` (money)

**`LaRiojaHeritageConservationDeduction`**

- entradas: `conservation_amounts` (money)
- internos: —
- sub-scopes: —
- salidas: `heritage_conservation_deduction` (money)

**`LaRiojaPatronageDeductionsLimit`**

- entradas: `article_68_2_to_68_5_deductions` (money), `other_regional_deductions` (list of money), `regional_gross_tax` (money), `section_14_deductions` (list of money), `section_15_deduction` (money)
- internos: `available_net_tax_liability` (decimal), `half_of_article_68_2_to_68_5_deductions` (decimal), `section_14_total` (decimal), `thirty_percent_limit` (money), `total_before_limit` (decimal)
- sub-scopes: —
- salidas: `patronage_and_heritage_deductions_total` (money), `patronage_deductions_limit` (money), `section_14_deductions_total` (money)

**`LaRiojaPatronageDonationsDeduction`**

- entradas: `heritage_donations` (money), `promotion_donations` (money)
- internos: `heritage_donation_amount` (decimal), `joint_limit` (money), `promotion_donation_amount` (decimal)
- sub-scopes: —
- salidas: `heritage_patronage_donations_deduction` (money), `promotion_donations_deduction` (money)

### `LaRioja_rural_and_disability_works_deductions` — `src/ccaa/2026/la_rioja/larioja_rural_and_disability_works_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaDisabilityHomeWorksDeduction`**

- entradas: `amounts_satisfied` (money), `transitional_rehabilitation_deduction_base` (money)
- internos: `deduction_base` (money), `maximum_base` (money)
- sub-scopes: —
- salidas: `disability_home_works_deduction` (money)

**`LaRiojaRuralSecondHomeDeduction`**

- entradas: `amounts_invested` (money), `state_home_investment_deduction_base` (money)
- internos: `deduction_base` (money), `maximum_base` (money)
- sub-scopes: —
- salidas: `rural_second_home_deduction` (money)

### `LaRioja_scale` — `src/ccaa/2026/la_rioja/larioja_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`LaRiojaGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_minimum_in_general_base` (money), `regional_personal_and_family_allowance` (money)
- internos: `art_75_applies` (boolean), `full_scale_gross_tax` (money), `minimum_scale_gross_tax` (money), `scale_base` (money)
- sub-scopes: —
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`LaRiojaGrossTax`**

- entradas: `general_base_regional_gross_tax` (money), `savings_base_regional_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`LaRiojaMinimumAllocation`**

- entradas: `general_taxable_base` (money), `regional_personal_and_family_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `regional_minimum_in_general_base` (money), `regional_minimum_in_savings_base` (money)

**`LaRiojaSavingsScale`**

- entradas: `regional_minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `art_76_scale` (list of Fiscal_math.ScaleBracket), `full_scale_gross_tax` (money), `minimum_scale_gross_tax` (money)
- sub-scopes: —
- salidas: `regional_savings_gross_tax` (money), `regional_savings_scale` (list of Fiscal_math.ScaleBracket)

### `LaRioja_small_municipality_home_deduction` — `src/ccaa/2026/la_rioja/larioja_small_municipality_home_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaSmallMunicipalityHomeDeduction`**

- entradas: `amounts_satisfied` (money)
- internos: `deduction_base` (money), `maximum_base` (money)
- sub-scopes: —
- salidas: `small_municipality_home_deduction` (money)

### `LaRioja_sport_and_ela_deductions` — `src/ccaa/2026/la_rioja/larioja_sport_and_ela_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaElaDeduction`**

- entradas: `amounts_paid` (money), `taxpayers_sharing_deduction` (integer)
- internos: `deduction_before_proration` (decimal)
- sub-scopes: —
- salidas: `ela_deduction` (money)

**`LaRiojaSportDeduction`**

- entradas: `accrual_date` (date), `expenses` (list of LaRiojaSportExpense), `taxpayers_sharing_deduction` (integer)
- internos: `expense_amounts` (list of decimal)
- sub-scopes: —
- salidas: `sport_deduction` (money)

#### Estructuras

**`LaRiojaSportExpense`**

- datos: `amounts_paid` (money), `beneficiary_disability_level` (Fiscal_types.DisabilityLevel), `beneficiary_over_65` (boolean)

### `LaRioja_tax_liability` — `src/ccaa/2026/la_rioja/larioja_tax_liability.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `general_base_regional_gross_tax` (money), `patronage_and_heritage_deductions_total` (money), `regional_deductions` (list of money), `regional_personal_and_family_allowance` (money), `savings_base_regional_gross_tax` (money), `state_personal_and_family_allowance` (money)
- internos: `half_of_article_68_2_to_68_5_deductions` (decimal), `regional_deductions_total` (decimal), `regional_net_tax_liability_before_floor` (decimal)
- sub-scopes: —
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `LaRioja_transitional_home_deductions` — `src/ccaa/2026/la_rioja/larioja_transitional_home_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaTransitionalAcquisitionDeduction`**

- entradas: `accrual_date` (date), `amounts_satisfied` (money), `income_limit_met` (boolean), `state_home_investment_deduction_base` (money), `taxpayer_birth_date` (date)
- internos: `applicable_rate` (decimal), `deduction_base` (money), `maximum_base` (money), `young_taxpayer` (boolean)
- sub-scopes: —
- salidas: `transitional_acquisition_deduction` (money)

**`LaRiojaTransitionalRehabilitationDeduction`**

- entradas: `accrual_date` (date), `amounts_satisfied` (money), `filing_mode` (Fiscal_types.FilingMode), `income_limit_met` (boolean), `taxpayer_birth_date` (date)
- internos: `applicable_rate` (decimal), `deduction_base` (money), `maximum_base` (money), `young_taxpayer` (boolean)
- sub-scopes: —
- salidas: `transitional_rehabilitation_deduction` (money), `transitional_rehabilitation_deduction_base` (money)

### `LaRioja_vehicle_deductions` — `src/ccaa/2026/la_rioja/larioja_vehicle_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaBicycleDeduction`**

- entradas: `bicycles` (list of LaRiojaBicyclePurchase), `invoice_holders` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `bicycle_amounts` (list of decimal)
- sub-scopes: —
- salidas: `bicycle_deduction` (money)

**`LaRiojaElectricVehicleDeduction`**

- entradas: `purchases` (list of LaRiojaElectricVehiclePurchase), `state_electric_vehicle_deduction_in_force` (boolean)
- internos: `maximum_deduction` (money), `purchase_amounts` (list of decimal)
- sub-scopes: —
- salidas: `electric_vehicle_deduction` (money)

#### Estructuras

**`LaRiojaBicyclePurchase`**

- datos: `acquisition_amount` (money)

**`LaRiojaElectricVehiclePurchase`**

- datos: `acquisition_amount` (money), `category` (LaRiojaElectricVehicleCategory)

#### Enumeraciones

**`LaRiojaElectricVehicleCategory`**

- variantes: `PassengerCarM1`, `LightTruckN1`, `MopedL1e`, `TricycleL2e`, `LightQuadricycleL6e`, `HeavyQuadricycleL7e`, `MotorcycleL3e`, `TricycleL5e`, `PowerAssistedBicycle`

### `LaRioja_young_home_deductions` — `src/ccaa/2026/la_rioja/larioja_young_home_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LaRiojaYoungHomeInvestmentDeduction`**

- entradas: `accrual_date` (date), `amounts_satisfied` (money), `income_limit_met` (boolean), `taxpayer_birth_date` (date), `transitional_home_deduction_applies` (boolean)
- internos: `deduction_base` (money), `maximum_base` (money), `young_taxpayer` (boolean)
- sub-scopes: —
- salidas: `young_home_investment_deduction` (money)

**`LaRiojaYoungHomeRentDeduction`**

- entradas: `accrual_date` (date), `home_investment_deduction_applies` (boolean), `income_limit_met` (boolean), `rental_contracts` (list of LaRiojaRentalContract), `taxpayer_birth_date` (date), `taxpayers_sharing_deduction` (integer)
- internos: `contract_amounts` (list of decimal), `deduction_total` (decimal), `young_taxpayer` (boolean)
- sub-scopes: —
- salidas: `young_home_rent_deduction` (money)

#### Estructuras

**`LaRiojaRentalContract`**

- datos: `housing_in_small_municipality` (boolean), `non_subsidised_rent_paid` (money)

### `Isd_madrid_cash_donation_reduction` — `src/ccaa/2026/madrid/isd_madrid_cash_donation_reduction.catala_en.md`

Dependencias: `Fiscal_types`, `Isd_state_tariff_and_tax`

#### Scopes

**`IsdMadridCashDonationReduction`**

- entradas: `destination_manifested_in_donation_deed` (boolean), `donation_amount` (money), `donation_destined_to_eligible_purpose_within_one_year` (boolean), `donation_formalized_in_public_deed` (boolean), `donee_is_second_degree_collateral_by_consanguinity` (boolean), `previous_reductions_to_same_donee_amount` (money), `public_deed_formalized_after_voluntary_period` (boolean), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup)
- internos: `eligible_donee` (boolean), `formal_requirements_met` (boolean), `reduction_headroom` (money)
- sub-scopes: —
- salidas: `cash_donation_reduction` (money), `cash_donation_reduction_applies` (boolean)

### `Isd_madrid_donation_bonification_and_liability` — `src/ccaa/2026/madrid/isd_madrid_donation_bonification_and_liability.catala_en.md`

Dependencias: `Fiscal_types`, `Isd_state_tariff_and_tax`

#### Scopes

**`IsdMadridDonationTaxLiability`**

- entradas: `donation_formalized_in_public_deed` (boolean), `formalization_in_public_deed_required` (boolean), `proportion_of_assets_declared_in_self_assessment` (decimal), `public_deed_formalized_after_voluntary_period` (boolean), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup), `source_of_funds_justified_and_manifested_in_deed` (boolean), `tax_liability_before_bonification` (money), `taxable_base` (money), `transaction_in_cash_or_article_12_assets` (boolean)
- internos: —
- sub-scopes: `bonification_scope` (scope `IsdMadridInterVivosBonification`)
- salidas: `bonification_amount` (money), `bonification_rate` (decimal), `tax_liability` (money)

**`IsdMadridInterVivosBonification`**

- entradas: `donation_formalized_in_public_deed` (boolean), `formalization_in_public_deed_required` (boolean), `proportion_of_assets_declared_in_self_assessment` (decimal), `public_deed_formalized_after_voluntary_period` (boolean), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup), `source_of_funds_justified_and_manifested_in_deed` (boolean), `tax_liability_before_bonification` (money), `taxable_base` (money), `transaction_in_cash_or_article_12_assets` (boolean)
- internos: `bonification_factor` (decimal), `eligible_under_small_amount_rule` (boolean), `group_bonification_rate` (decimal), `self_assessment_exempt_under_small_amount_rule` (boolean)
- sub-scopes: —
- salidas: `bonification_amount` (money), `bonification_rate` (decimal), `self_assessment_exempt` (boolean)

### `Isd_madrid_inter_vivos_business_reductions` — `src/ccaa/2026/madrid/isd_madrid_inter_vivos_business_reductions.catala_en.md`

Dependencias: `Fiscal_types`, `Isd_state_tariff_and_tax`

#### Scopes

**`IsdMadridInterVivosBusinessReduction`**

- entradas: `business_net_value` (money), `donee_exercised_director_functions_four_years` (boolean), `donee_has_labour_contract_with_ten_years_seniority` (boolean), `donee_is_fourth_degree_collateral_by_consanguinity_or_affinity` (boolean), `donee_keeps_assets_and_affectation_five_years` (boolean), `donor_activity_income_exceeds_half_of_labour_and_economic_income` (boolean), `donor_exercised_activity_habitually_personally_and_directly` (boolean), `donor_permanent_absolute_or_greater_disability` (boolean), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup), `requirements_met_by_person_in_letter_a` (boolean), `taxpayer_opted_for_regional_reduction` (boolean)
- internos: `eligible_donee` (boolean), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `business_reduction` (money), `business_reduction_applies` (boolean)

**`IsdMadridInterVivosShareholdingReduction`**

- entradas: `donee_exercised_director_functions_four_years` (boolean), `donee_has_labour_contract_with_ten_years_seniority` (boolean), `donee_is_fourth_degree_collateral_by_consanguinity_or_affinity` (boolean), `donee_keeps_shares_five_years_and_entity_keeps_economic_activity` (boolean), `donor_or_family_member_exercises_director_functions_with_majority_income` (boolean), `donor_participation_at_least_five_percent_or_twenty_percent_with_family_group` (boolean), `entity_main_activity_is_not_asset_management` (boolean), `no_disposals_reducing_acquired_value_substantially` (boolean), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup), `shares_value_affected_to_business_activity` (money), `taxpayer_opted_for_regional_reduction` (boolean)
- internos: `eligible_donee` (boolean), `requirements_met` (boolean)
- sub-scopes: —
- salidas: `shareholding_reduction` (money), `shareholding_reduction_applies` (boolean)

### `Isd_madrid_relationship_assimilation` — `src/ccaa/2026/madrid/isd_madrid_relationship_assimilation.catala_en.md`

Dependencias: `Isd_state_tariff_and_tax`

#### Scopes

**`IsdMadridRelationshipAssimilation`**

- entradas: `donee_completed_age` (integer), `minor_under_guardianship_or_foster_care` (boolean), `registered_de_fact_union_with_donor` (boolean), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup)
- internos: `assimilated_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup)
- sub-scopes: —
- salidas: `assimilation_applied` (boolean), `effective_relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup)

### `Isd_madrid_tariff_and_coefficient` — `src/ccaa/2026/madrid/isd_madrid_tariff_and_coefficient.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`, `Isd_state_tariff_and_tax`

#### Scopes

**`IsdMadridMultiplierCoefficient`**

- entradas: `gross_tax` (money), `preexisting_wealth` (money), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup)
- internos: `applicable_coefficient` (decimal), `lower_band_maximum` (optional of money), `lower_coefficient` (decimal), `tax_with_lower_coefficient` (money)
- sub-scopes: —
- salidas: `excess_reduction` (money), `multiplier_coefficient` (decimal), `tax_liability` (money), `tax_with_multiplier` (money)

**`IsdMadridTariff`**

- entradas: `taxable_base` (money)
- internos: `nonnegative_taxable_base` (money), `unrounded_gross_tax` (decimal)
- sub-scopes: `scale_scope` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `applicable_scale` (list of Fiscal_math.ScaleBracket), `gross_tax` (money)

### `Madrid_ascendants_and_selfemployment_deductions` — `src/ccaa/2026/madrid/madrid_ascendants_and_selfemployment_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`MadridAscendantsCareDeduction`**

- entradas: `entitled_ascendants_count` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `ascendants_care_deduction` (money)

**`MadridYoungSelfEmploymentDeduction`**

- entradas: `activity_mainly_in_madrid` (boolean), `first_census_registration` (boolean), `registered_for_one_year` (boolean), `taxpayer_age` (integer)
- internos: —
- sub-scopes: —
- salidas: `young_selfemployment_deduction` (money)

### `Madrid_birth_and_adoption_deductions` — `src/ccaa/2026/madrid/madrid_birth_and_adoption_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MadridBirthOrAdoptionDeduction`**

- entradas: `article_4_income_limit_met` (boolean), `children_count` (integer), `family_unit_income_limit_met` (boolean), `filing_mode` (Fiscal_types.FilingMode), `first_period` (boolean), `lives_with_both_parents` (boolean), `multiple_birth_or_adoption` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `amount_coefficient` (decimal)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money)

**`MadridInternationalAdoptionDeduction`**

- entradas: `adopted_children_count` (integer), `filing_mode` (Fiscal_types.FilingMode), `lives_with_both_adoptive_parents` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `amount_coefficient` (decimal)
- sub-scopes: —
- salidas: `international_adoption_deduction` (money)

### `Madrid_deduction_limits` — `src/ccaa/2026/madrid/madrid_deduction_limits.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MadridDeductionsIncomeLimits`**

- entradas: `family_unit_members` (integer), `family_unit_tax_bases_sum` (money), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `general_taxable_base` (money), `savings_tax_base` (money), `savings_taxable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `article_4_income_limit_met` (boolean), `articles_10_to_13_bis_income_limit_met` (boolean), `articles_6_7_8_income_limit_met` (boolean), `donations_base_limit` (money), `family_unit_income_limit_met` (boolean)

### `Madrid_deferred_housing_deductions` — `src/ccaa/2026/madrid/madrid_deferred_housing_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`MadridBirthOrAdoptionHousingDeduction`**

- entradas: `acquisition_price` (money), `articles_10_to_13_bis_income_limit_met` (boolean)
- internos: `deduction_amount` (decimal), `deduction_tenths` (integer)
- sub-scopes: —
- salidas: `birth_or_adoption_housing_deduction` (money)

**`MadridDepopulationHousingAcquisitionDeduction`**

- entradas: `acquisition_price` (money), `articles_10_to_13_bis_income_limit_met` (boolean), `municipality_population` (integer), `residence_maintained` (boolean), `taxpayer_age` (integer)
- internos: `deduction_amount` (decimal), `deduction_tenths` (integer)
- sub-scopes: —
- salidas: `depopulation_housing_acquisition_deduction` (money)

### `Madrid_descendants_minimum` — `src/ccaa/2026/madrid/madrid_descendants_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`MadridDescendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_descendants` (list of Minimo_personal.Descendant)
- internos: `amount_per_descendant` (list of decimal), `entitled_descendants` (list of Minimo_personal.Descendant)
- sub-scopes: —
- salidas: `regional_descendants_allowance` (money)

### `Madrid_disability_minimum` — `src/ccaa/2026/madrid/madrid_disability_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`MadridDisabilityAllowance`**

- entradas: `allowance_generating_ascendants` (list of Minimo_personal.Ascendant), `allowance_generating_descendants` (list of Minimo_personal.Descendant), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `taxpayer_requires_assistance_or_reduced_mobility` (boolean)
- internos: `relative_amounts` (list of decimal), `taxpayer_amount` (decimal), `taxpayer_assistance_increase` (decimal)
- sub-scopes: —
- salidas: `regional_disability_allowance` (money)

### `Madrid_donations_deduction` — `src/ccaa/2026/madrid/madrid_donations_deduction.catala_en.md`

Dependencias: —

#### Scopes

**`MadridDonationsDeduction`**

- entradas: `donations_base_limit` (money), `donations_to_foundations` (money), `donations_to_sports_clubs` (money)
- internos: `deduction_amount` (decimal), `donations_base` (decimal)
- sub-scopes: —
- salidas: `donations_deduction` (money)

### `Madrid_education_deductions` — `src/ccaa/2026/madrid/madrid_education_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`MadridEducationExpensesDeduction`**

- entradas: `articles_10_to_13_bis_income_limit_met` (boolean), `students` (list of MadridStudentEducationExpenses)
- internos: `amount_per_student` (list of decimal)
- sub-scopes: —
- salidas: `education_expenses_deduction` (money)

**`MadridHouseholdEmployeeContributionsDeduction`**

- entradas: `articles_10_to_13_bis_income_limit_met` (boolean), `household_employee_contributions` (money), `large_family_titleholder` (boolean)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `household_employee_contributions_deduction` (money)

#### Estructuras

**`MadridStudentEducationExpenses`**

- datos: `first_cycle_infant_education` (boolean), `grants_covering_expenses` (money), `school_uniform_amount` (money), `schooling_and_languages_amount` (money), `taxpayers_sharing_deduction` (integer)

### `Madrid_foster_care_deductions` — `src/ccaa/2026/madrid/madrid_foster_care_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MadridFamilyFosterCareDeduction`**

- entradas: `articles_6_7_8_income_limit_met` (boolean), `fostered_minors` (list of MadridFosteredMinor)
- internos: `amount_per_minor` (list of decimal), `qualifying_minors` (list of MadridFosteredMinor)
- sub-scopes: —
- salidas: `family_foster_care_deduction` (money)

**`MadridUnpaidElderlyFosterCareDeduction`**

- entradas: `articles_6_7_8_income_limit_met` (boolean), `fostered_persons` (list of MadridFosteredPerson)
- internos: `amount_per_person` (list of decimal), `qualifying_persons` (list of MadridFosteredPerson)
- sub-scopes: —
- salidas: `unpaid_elderly_foster_care_deduction` (money)

#### Estructuras

**`MadridFosteredMinor`**

- datos: `adopted_during_period` (boolean), `foster_care_days` (integer), `taxpayers_sharing_deduction` (integer)

**`MadridFosteredPerson`**

- datos: `age` (integer), `disability_level` (Fiscal_types.DisabilityLevel), `foster_care_days` (integer), `received_regional_grants` (boolean), `relationship_degree` (integer), `taxpayers_sharing_deduction` (integer)

### `Madrid_housing_lease_deductions` — `src/ccaa/2026/madrid/madrid_housing_lease_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`MadridLeaseExpensesDeduction`**

- entradas: `lease_expenses_amount` (money)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `lease_expenses_deduction` (money)

**`MadridPrimaryResidenceLeaseDeduction`**

- entradas: `articles_6_7_8_income_limit_met` (boolean), `family_unit_income_limit_met` (boolean), `general_tax_base` (money), `rent_amounts_paid` (money), `savings_tax_base` (money), `taxpayer_age` (integer)
- internos: `deduction_amount` (decimal), `rent_over_twenty_percent` (boolean)
- sub-scopes: —
- salidas: `primary_residence_lease_deduction` (money)

### `Madrid_investment_deductions` — `src/ccaa/2026/madrid/madrid_investment_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`MadridMabInvestmentDeduction`**

- entradas: `investment_amount` (money), `requirements_met` (boolean)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `mab_investment_deduction` (money)

**`MadridNewEntityInvestmentDeduction`**

- entradas: `investments` (list of MadridEntityInvestment)
- internos: `amount_per_investment` (list of decimal)
- sub-scopes: —
- salidas: `new_entity_investment_deduction` (money)

**`MadridNewResidentInvestmentDeduction`**

- entradas: `acquisition_value` (money), `articles_15_and_17_deductions_applied` (boolean), `requirements_met` (boolean)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `new_resident_investment_deduction` (money)

#### Estructuras

**`MadridEntityInvestment`**

- datos: `investment_amount` (money), `requirements_met` (boolean), `university_or_research_entity` (boolean)

### `Madrid_large_family_deductions` — `src/ccaa/2026/madrid/madrid_large_family_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MadridLargeFamilyDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `large_family_category` (MadridLargeFamilyCategory), `regional_gross_tax` (money)
- internos: `annual_cap` (money), `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `large_family_deduction` (money)

**`MadridLowIncomeLargeFamilyDeduction`**

- entradas: `entitled_descendants_count` (integer), `general_tax_base` (money), `other_regional_deductions` (money), `regional_gross_tax` (money), `savings_tax_base` (money), `state_deductions_against_regional_gross_tax` (money)
- internos: `deduction_amount` (decimal), `remaining_regional_gross_tax` (decimal)
- sub-scopes: —
- salidas: `low_income_large_family_deduction` (money)

#### Enumeraciones

**`MadridLargeFamilyCategory`**

- variantes: `General`, `Special`

### `Madrid_mortgage_interest_deductions` — `src/ccaa/2026/madrid/madrid_mortgage_interest_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`MadridMortgageCostIncreaseDeduction`**

- entradas: `acquisition_price` (money), `article_12_deduction_applied` (boolean), `articles_10_to_13_bis_income_limit_met` (boolean), `interest_at_december_2022_euribor` (money), `interest_paid` (money)
- internos: `deduction_amount` (decimal), `excess_interest` (decimal)
- sub-scopes: —
- salidas: `mortgage_cost_increase_deduction` (money)

**`MadridYoungMortgageInterestDeduction`**

- entradas: `interest_paid` (money), `taxpayer_age` (integer)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `young_mortgage_interest_deduction` (money)

### `Madrid_regional_gross_tax` — `src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md`

Dependencias: `Fiscal_math`, `State_gross_tax`

#### Scopes

**`MadridGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `general_average_tax_rate` (optional of decimal), `general_base_regional_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`MadridGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_ascendants_allowance` (money), `regional_descendants_allowance` (money), `regional_disability_allowance` (money), `regional_taxpayer_personal_allowance` (money), `savings_taxable_base` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: `general_base_scale` (scope `MadridGeneralScale`), `savings_base_scale` (scope `MadridSavingsScale`)
- salidas: `minimum_in_general_base` (money), `minimum_in_savings_base` (money), `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_personal_and_family_allowance` (money), `regional_savings_gross_tax` (money)

**`MadridSavingsScale`**

- entradas: `minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `savings_scale_source` (scope `State_gross_tax.StateSavingsScale`)
- salidas: `savings_base_regional_gross_tax` (money)

### `Madrid_regional_settlement` — `src/ccaa/2026/madrid/madrid_regional_settlement.catala_en.md`

Dependencias: —

#### Scopes

**`MadridRegionalSettlement`**

- entradas: `article_68_2_to_68_5_deductions` (money), `general_base_regional_gross_tax` (money), `regional_personal_and_family_allowance` (money), `savings_base_regional_gross_tax` (money), `state_personal_and_family_allowance` (money), `total_regional_deductions` (money)
- internos: `half_of_article_68_2_to_68_5_deductions` (decimal), `total_deductions_against_regional_gross_tax` (decimal)
- sub-scopes: —
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money)

### `Madrid_studies_deductions` — `src/ccaa/2026/madrid/madrid_studies_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`MadridStudiesLoanInterestDeduction`**

- entradas: `study_loans` (list of MadridStudyLoan)
- internos: `interest_total` (decimal)
- sub-scopes: —
- salidas: `studies_loan_interest_deduction` (money)

**`MadridYoungStudiesDeduction`**

- entradas: `full_course_enrolled` (boolean), `registration_fees_paid` (money), `social_security_registered_days` (integer), `taxpayer_age` (integer)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `young_studies_deduction` (money)

#### Estructuras

**`MadridStudyLoan`**

- datos: `granted_by_credit_entity` (boolean), `interest_paid` (money)

### `Madrid_taxpayer_and_ascendants_minimum` — `src/ccaa/2026/madrid/madrid_taxpayer_and_ascendants_minimum.catala_en.md`

Dependencias: `Fiscal_types`, `Minimo_personal`

#### Scopes

**`MadridAscendantsAllowance`**

- entradas: `accrual_date` (date), `allowance_generating_ascendants` (list of Minimo_personal.Ascendant)
- internos: `amount_per_ascendant` (list of decimal), `ascendant_ages` (list of integer)
- sub-scopes: —
- salidas: `regional_ascendants_allowance` (money)

**`MadridTaxpayerPersonalAllowance`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `regional_taxpayer_personal_allowance` (money)

### `Madrid_vacant_and_depopulation_housing_deductions` — `src/ccaa/2026/madrid/madrid_vacant_and_depopulation_housing_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`MadridDepopulationResidenceChangeDeduction`**

- entradas: `articles_10_to_13_bis_income_limit_met` (boolean), `municipality_population` (integer), `residence_maintained` (boolean), `taxpayer_age` (integer)
- internos: —
- sub-scopes: —
- salidas: `depopulation_residence_change_deduction` (money)

**`MadridVacantHousingLeaseDeduction`**

- entradas: `lease_requirements_met` (boolean), `leased_dwellings_count` (integer), `owned_dwelling_count` (integer), `property_ownership_share` (decimal)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `vacant_housing_lease_deduction` (money)

### `Murcia_birth_and_disability_deductions` — `src/ccaa/2026/murcia/murcia_birth_and_disability_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaBirthOrAdoptionDeduction`**

- entradas: `child_birth_order` (integer), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `birth_or_adoption_deduction` (money)

**`MurciaTaxpayerDisabilityDeduction`**

- entradas: `general_tax_base` (money), `savings_tax_base` (money), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel)
- internos: `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `taxpayer_disability_deduction` (money)

### `Murcia_business_investment_deductions` — `src/ccaa/2026/murcia/murcia_business_investment_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaMabInvestmentDeduction`**

- entradas: `investment_amount` (money), `requirements_met` (boolean)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `mab_investment_deduction` (money)

**`MurciaNewEntityInvestmentDeduction`**

- entradas: `investment_amount` (money), `requirements_met` (boolean)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `new_entity_investment_deduction` (money)

**`MurciaSocialEconomyInvestmentDeduction`**

- entradas: `investment_amount` (money), `requirements_met` (boolean)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `social_economy_investment_deduction` (money)

### `Murcia_childcare_deduction` — `src/ccaa/2026/murcia/murcia_childcare_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaChildcareDeduction`**

- entradas: `descendants` (list of MurciaChildcareExpense), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_descendant` (list of decimal), `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction_per_descendant` (money)
- sub-scopes: —
- salidas: `childcare_deduction` (money)

#### Estructuras

**`MurciaChildcareExpense`**

- datos: `childcare_expense` (money), `public_scholarship_amount` (money)

### `Murcia_donations_deductions` — `src/ccaa/2026/murcia/murcia_donations_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaBiosanitaryResearchDonationDeduction`**

- entradas: `donations_to_biosanitary_research` (money), `regional_patronage_tax_credit_applied` (boolean), `state_donation_deduction_base` (money)
- internos: `coefficient` (decimal), `deductible_base` (decimal)
- sub-scopes: —
- salidas: `biosanitary_research_donation_deduction` (money)

**`MurciaCulturalHeritageAssetDonationDeduction`**

- entradas: `donated_asset_book_value` (money), `donated_asset_market_value` (money), `donated_asset_patrimonial_value` (money), `regional_patronage_tax_credit_applied` (boolean)
- internos: `book_or_patrimonial_value` (money), `coefficient` (decimal), `deductible_base` (money)
- sub-scopes: —
- salidas: `cultural_heritage_asset_donation_deduction` (money)

**`MurciaCulturalPatronageDonationDeduction`**

- entradas: `donations_to_cultural_patronage` (money), `regional_patronage_tax_credit_applied` (boolean), `state_donation_deduction_base` (money)
- internos: `coefficient` (decimal), `deductible_base` (decimal)
- sub-scopes: —
- salidas: `cultural_patronage_donation_deduction` (money)

### `Murcia_education_and_health_expense_deductions` — `src/ccaa/2026/murcia/murcia_education_and_health_expense_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaLanguageLearningDeduction`**

- entradas: `entitled_children` (list of MurciaLanguageCourseExpense), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_child` (list of decimal), `income_limit_met` (boolean), `maximum_deduction_per_child` (money)
- sub-scopes: —
- salidas: `language_learning_deduction` (money)

**`MurciaOpticalAidDeduction`**

- entradas: `optical_aid_expenses` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `optical_aid_deduction` (money)

**`MurciaRareDiseaseDeduction`**

- entradas: `rare_disease_expenses` (money)
- internos: `maximum_deduction` (money)
- sub-scopes: —
- salidas: `rare_disease_deduction` (money)

#### Estructuras

**`MurciaLanguageCourseExpense`**

- datos: `language_course_expense` (money)

### `Murcia_energy_and_electric_vehicle_deductions` — `src/ccaa/2026/murcia/murcia_energy_and_electric_vehicle_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaElectricVehiclePurchaseDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `public_subsidies_amount` (money), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer), `vehicle_acquisition_value` (money), `vehicle_kind` (MurciaElectricVehicleKind)
- internos: `coefficient` (decimal), `maximum_deduction` (money), `maximum_deduction_base` (money), `total_income` (money)
- sub-scopes: —
- salidas: `electric_vehicle_purchase_deduction` (money)

**`MurciaRenewableEnergyInstallationDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `installation_amounts` (money), `invested_share` (decimal), `public_subsidies_amount` (money), `savings_tax_base` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money), `maximum_deduction_base` (money), `total_income` (money)
- sub-scopes: —
- salidas: `renewable_energy_installation_deduction` (money)

#### Estructuras

**`MurciaElectricVehicleKind`**

- datos: `eight_or_nine_seat_bev` (boolean), `vehicle_category` (MurciaElectricVehicleCategory)

#### Enumeraciones

**`MurciaElectricVehicleCategory`**

- variantes: `PassengerCar`, `Motorcycle`, `Moped`

### `Murcia_foster_care_deduction` — `src/ccaa/2026/murcia/murcia_foster_care_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaUnpaidFosterCareDeduction`**

- entradas: `fostered_persons` (list of MurciaFosterCarePerson)
- internos: `amount_per_person` (list of decimal), `maximum_deduction_per_person` (money)
- sub-scopes: —
- salidas: `unpaid_foster_care_deduction` (money)

#### Estructuras

**`MurciaFosterCarePerson`**

- datos: `age` (integer), `cohabitation_days` (integer), `disability_level` (Fiscal_types.DisabilityLevel), `fourth_degree_or_closer_kinship` (boolean), `received_regional_subsidies` (boolean), `taxpayers_sharing_deduction` (integer)

### `Murcia_household_care_deductions` — `src/ccaa/2026/murcia/murcia_household_care_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaAscendantCareReconciliationDeduction`**

- entradas: `general_tax_base` (money), `household_employee_contributions` (money), `requirements_met` (boolean), `savings_tax_base` (money)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `ascendant_care_reconciliation_deduction` (money)

**`MurciaChildcareReconciliationDeduction`**

- entradas: `family_unit_tax_bases_sum` (money), `household_employee_contributions` (money), `requirements_met` (boolean)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `childcare_reconciliation_deduction` (money)

**`MurciaHouseholdCareDeductionLimit`**

- entradas: `ascendant_care_reconciliation_deduction` (money), `childcare_reconciliation_deduction` (money), `has_contracted_distinct_persons` (boolean)
- internos: `combined_deduction` (money)
- sub-scopes: —
- salidas: `combined_household_care_deductions` (money)

### `Murcia_housing_deductions` — `src/ccaa/2026/murcia/murcia_housing_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaHousingInvestmentDeduction`**

- entradas: `accrual_date` (date), `general_tax_base` (money), `housing_investment_amounts` (money), `savings_tax_base` (money), `state_housing_deduction_base` (money), `taxpayer_birth_date` (date)
- internos: `age_requirement_met` (boolean), `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money), `maximum_deduction_base` (money), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `housing_investment_deduction` (money)

**`MurciaLargeFamilyHousingDeduction`**

- entradas: `housing_acquisition_amounts` (money), `large_family_category` (MurciaLargeFamilyCategory)
- internos: `coefficient` (decimal), `maximum_deduction_base` (money)
- sub-scopes: —
- salidas: `large_family_housing_deduction` (money)

#### Enumeraciones

**`MurciaLargeFamilyCategory`**

- variantes: `General`, `Special`

### `Murcia_rent_deduction` — `src/ccaa/2026/murcia/murcia_rent_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaPrimaryResidenceRentDeduction`**

- entradas: `accrual_date` (date), `disability_level` (Fiscal_types.DisabilityLevel), `entitled_to_home_investment_deduction` (boolean), `general_tax_base` (money), `large_family_title` (boolean), `owns_over_half_of_another_dwelling` (boolean), `rent_amounts` (money), `savings_tax_base` (money), `state_personal_and_family_allowance` (money), `taxpayer_birth_date` (date), `taxpayers_sharing_deduction` (integer)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money), `subjective_requirement_met` (boolean), `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `primary_residence_rent_deduction` (money)

### `Murcia_scale` — `src/ccaa/2026/murcia/murcia_scale.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`, `State_gross_tax`

#### Scopes

**`MurciaGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `minimum_in_general_base` (money)
- internos: `art_75_applies` (boolean), `art_75_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_75_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `regional_general_average_tax_rate` (optional of decimal), `regional_general_gross_tax` (money), `regional_general_scale` (list of Fiscal_math.ScaleBracket)

**`MurciaGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `minimum_in_general_base` (money), `minimum_in_savings_base` (money)
- sub-scopes: `general_scale` (scope `MurciaGeneralScale`), `savings_scale` (scope `MurciaSavingsScale`)
- salidas: `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_savings_gross_tax` (money)

**`MurciaMinimumAllocation`**

- entradas: `general_taxable_base` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: —
- salidas: `minimum_in_general_base` (money), `minimum_in_savings_base` (money)

**`MurciaSavingsScale`**

- entradas: `minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: `regional_savings_minimum_tax` (money)
- sub-scopes: `savings_scale_source` (scope `State_gross_tax.StateSavingsScale`)
- salidas: `regional_savings_gross_tax` (money)

### `Murcia_school_materials_deduction` — `src/ccaa/2026/murcia/murcia_school_materials_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaSchoolMaterialsDeduction`**

- entradas: `descendants` (list of MurciaSchoolMaterialsDescendant), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `large_family_title` (boolean), `savings_tax_base` (money), `taxpayers_sharing_deduction` (integer)
- internos: `amount_per_descendant` (list of decimal), `income_limit_met` (boolean), `maximum_deduction_per_descendant` (money)
- sub-scopes: —
- salidas: `school_materials_deduction` (money)

#### Estructuras

**`MurciaSchoolMaterialsDescendant`**

- datos: `scholarship_amount` (money)

### `Murcia_single_parent_family_deduction` — `src/ccaa/2026/murcia/murcia_single_parent_family_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaSingleParentFamilyDeduction`**

- entradas: `dependent_descendants_income_limit_met` (boolean), `exempt_food_annuities` (money), `general_tax_base` (money), `savings_tax_base` (money), `single_parent_family` (boolean)
- internos: `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `single_parent_family_deduction` (money)

### `Murcia_sport_veterinary_and_internet_deductions` — `src/ccaa/2026/murcia/murcia_sport_veterinary_and_internet_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaInternetAccessDeduction`**

- entradas: `internet_access_amounts` (money), `municipality_population` (integer), `taxpayers_sharing_deduction` (integer)
- internos: `coefficient` (decimal), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `internet_access_deduction` (money)

**`MurciaSportAndHealthyActivitiesDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `sport_expenses` (money), `taxpayer_age` (integer)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `sport_and_healthy_activities_deduction` (money)

**`MurciaVeterinaryExpensesDeduction`**

- entradas: `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `savings_tax_base` (money), `veterinary_expenses` (money)
- internos: `coefficient` (decimal), `income_limit_met` (boolean), `maximum_deduction` (money)
- sub-scopes: —
- salidas: `veterinary_expenses_deduction` (money)

### `Murcia_tax_liability` — `src/ccaa/2026/murcia/murcia_tax_liability.catala_en.md`

Dependencias: `Fiscal_types`, `Murcia_scale`

#### Scopes

**`MurciaTaxLiability`**

- entradas: `article_68_2_to_68_5_deductions` (money), `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `regional_deductions` (list of money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `article_68_half_of_deductions` (decimal), `regional_deductions_total` (decimal), `regional_net_tax_liability_before_floor` (money), `total_deductions` (decimal)
- sub-scopes: `gross_tax_scope` (scope `Murcia_scale.MurciaGrossTax`)
- salidas: `regional_allowance_adjustment` (money), `regional_general_gross_tax` (money), `regional_gross_tax` (money), `regional_net_tax_liability` (money), `regional_personal_and_family_allowance` (money), `regional_savings_gross_tax` (money)

### `Murcia_transitional_housing_deductions` — `src/ccaa/2026/murcia/murcia_transitional_housing_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaPre2013HousingDeduction`**

- entradas: `housing_investment_amounts` (money)
- internos: `coefficient` (decimal), `maximum_deduction_base` (money)
- sub-scopes: —
- salidas: `pre2013_housing_deduction` (money)

**`MurciaTransitionalHousingDeduction`**

- entradas: `general_tax_base` (money), `housing_investment_amounts` (money), `new_construction_housing` (boolean), `savings_tax_base` (money), `state_personal_and_family_allowance` (money)
- internos: `coefficient` (decimal), `general_base_after_allowance` (money), `increased_rate_applies` (boolean)
- sub-scopes: —
- salidas: `transitional_housing_deduction` (money)

### `Murcia_water_and_charging_deductions` — `src/ccaa/2026/murcia/murcia_water_and_charging_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaElectricVehicleChargingPointDeduction`**

- entradas: `charging_point_installation_cost` (money), `public_subsidies_amount` (money), `taxpayers_sharing_deduction` (integer)
- internos: `coefficient` (decimal), `maximum_deduction_base` (money)
- sub-scopes: —
- salidas: `electric_vehicle_charging_point_deduction` (money)

**`MurciaWaterSavingDeviceDeduction`**

- entradas: `water_saving_device_investment` (money)
- internos: `coefficient` (decimal), `maximum_deduction` (money), `maximum_deduction_base` (money)
- sub-scopes: —
- salidas: `water_saving_device_deduction` (money)

### `Murcia_working_women_deduction` — `src/ccaa/2026/murcia/murcia_working_women_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`MurciaWorkingWomenDeduction`**

- entradas: `days_in_tax_period` (integer), `dependent_persons_count` (integer), `entitled_children` (list of MurciaWorkingWomanChild), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `requirements_met` (boolean), `savings_tax_base` (money)
- internos: `amount_per_child` (list of decimal), `apportionment_factor` (decimal), `dependent_person_amount` (decimal), `income_limit_met` (boolean)
- sub-scopes: —
- salidas: `working_women_deduction` (money)

#### Estructuras

**`MurciaWorkingWomanChild`**

- datos: `birth_order` (integer), `days_worked` (integer)

### `Navarre_assisted_relative_deduction` — `src/ccaa/2026/navarra/navarre_assisted_relative_deduction.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreAssistedRelativeDeduction`**

- entradas: `iprem` (money), `other_relative_applies_disability_minimum` (boolean), `prorating_share` (decimal), `relative_considered_assisted` (boolean), `relative_income` (money), `taxpayer_is_closest_degree_holder` (boolean), `taxpayer_is_spouse_or_stable_partner` (boolean)
- internos: `deduction_amount` (decimal)
- sub-scopes: —
- salidas: `assisted_relative_deduction` (money)

### `Navarre_attribution_regime` — `src/ccaa/2026/navarra/navarre_attribution_regime.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreAttributionRegime`**

- entradas: `attributed_income_amount` (money), `carryforward_negative_income` (money), `entity_carries_out_business_or_professional_activity` (boolean), `entity_is_income_attribution_regime` (boolean), `member_attribution_share` (decimal), `member_carries_out_activity` (boolean), `members_count` (integer), `negative_income_by_country_and_source` (money), `positive_income_by_country_and_source` (money)
- internos: `attributable_amount` (decimal), `equal_share` (decimal)
- sub-scopes: —
- salidas: `attributable_income_per_member` (money), `pending_negative_income` (money)

### `Navarre_business_assets` — `src/ccaa/2026/navarra/navarre_business_assets.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NavarreAffectedAssets`**

- entradas: `asset_is_equity_or_loan_instrument` (boolean), `asset_used_for_personal_leisure` (boolean), `asset_value` (money), `share_really_used_in_activity` (decimal)
- internos: —
- sub-scopes: —
- salidas: `affected_asset_value` (money)

**`NavarreBusinessIndividualization`**

- entradas: `business_income_amount` (money), `performs_habitual_personal_direct_management` (boolean)
- internos: —
- sub-scopes: —
- salidas: `individual_business_income` (money)

### `Navarre_business_estimation` — `src/ccaa/2026/navarra/navarre_business_estimation.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreBusinessNetIncome`**

- entradas: `activity_is_transport_of_goods` (boolean), `activity_volume_of_income` (money), `health_insurance_premium` (money), `hospitality_and_travel_expenses` (money), `insured_person_has_disability` (boolean), `mutualidad_premiums` (money), `net_turnover_previous_year` (money), `non_exempt_subsidies` (money), `positive_net_income` (money), `simplified_modality_eligible_activity` (boolean), `special_modality_eligible_activity` (boolean)
- internos: `applicable_reduction_rate` (decimal), `expenses_cap` (decimal)
- sub-scopes: —
- salidas: `deductible_business_expenses` (money), `net_business_income` (money), `reduction_rate` (decimal)

### `Navarre_business_income` — `src/ccaa/2026/navarra/navarre_business_income.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreBusinessIncome`**

- entradas: `activity_regularly_obtains_irregular_income` (boolean), `business_income_amount` (money), `deductible_expenses` (money), `employee_is_spouse_or_third_degree_relative` (boolean), `forest_cutting_period_years` (integer), `generation_period_years` (decimal), `gross_income_of_irregular_income` (money), `income_collected_in_installments` (boolean), `is_forestry_activity` (boolean), `is_real_estate_rental_activity` (boolean), `net_business_income_attributable_to_irregular_income` (money), `rental_with_full_time_employee` (boolean)
- internos: `irregular_reduction_rate` (decimal), `net_amount` (decimal), `rental_is_business_activity` (boolean)
- sub-scopes: —
- salidas: `business_income_before_reduction` (money), `net_business_income` (money)

### `Navarre_capital_gains` — `src/ccaa/2026/navarra/navarre_capital_gains.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NavarreCapitalGains`**

- entradas: `acquirer_family_participation_percentage` (decimal), `acquirer_maintenance_years` (integer), `acquirer_worked_in_company_years` (integer), `acquisition_value` (money), `aggregate_annual_onerous_transmissions` (money), `alteration_arises_from_transmission` (boolean), `capital_gain_amount` (money), `exceeds_award_in_community_dissolution` (boolean), `participations_acquired_years_ago` (integer), `prior_years_primary_residence_exemption_applied` (boolean), `property_is_primary_residence` (money), `taxable_gain_amount` (money), `transferor_completed_age` (integer), `transferor_exercised_activity_years` (integer), `transferor_severely_or_greatly_dependent` (boolean), `transmission_is_lucrative_inter_vivos_of_business` (boolean), `transmission_value` (money)
- internos: `exempt_gain` (decimal), `gain_amount` (decimal)
- sub-scopes: —
- salidas: `capital_gain_or_loss_amount` (money), `capital_gain_or_loss_balance` (money), `exempt_capital_gain` (money)

### `Navarre_capital_gains_exemptions` — `src/ccaa/2026/navarra/navarre_capital_gains_exemptions.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreReinvestmentExemption`**

- entradas: `annuity_contract_within_six_months` (boolean), `annuity_decrease_rate` (decimal), `annuity_is_insured` (boolean), `annuity_payment_is_annual` (boolean), `annuity_reinvestment_notified_to_insurer` (boolean), `annuity_starts_within_one_year` (boolean), `capital_gain_amount` (money), `home_reinvestment_amount` (money), `home_reinvestment_qualifies` (boolean), `prior_lifetime_annuity_reinvestments` (money), `reinvestment_amount` (money), `reinvestment_in_affected_assets` (boolean), `reinvestment_in_entrepreneurial_entity_within_one_year` (boolean), `taxpayer_completed_age` (integer), `taxpayer_is_annuity_beneficiary` (boolean), `transmission_proceeds` (money)
- internos: `exempt_amount` (decimal), `reinvestment_share` (decimal)
- sub-scopes: —
- salidas: `exempt_capital_gain` (money), `taxable_capital_gain` (money)

**`NavarreUnjustifiedIncreases`**

- entradas: `nonexistent_liability_amount` (money), `ownership_predates_prescription_period` (boolean), `unjustified_asset_market_value` (money)
- internos: —
- sub-scopes: —
- salidas: `unjustified_increase_in_general_base` (money)

### `Navarre_capital_gains_specifics` — `src/ccaa/2026/navarra/navarre_capital_gains_specifics.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreCapitalGainsSpecificRules`**

- entradas: `agreed_price` (money), `average_profits_last_three_years` (money), `capital_gain_valuation_case` (NavarreCapitalGainValuationCase), `collective_investment_is_redemption` (boolean), `damage_compensation_did_not_increase_wealth` (boolean), `damaged_part_of_acquisition_value` (money), `insurance_compensation` (money), `liquidation_value` (money), `market_value_contributed_asset` (money), `net_equity_value` (money), `nominal_value_received` (money), `quoted_price_at_transmission` (money), `real_right_acquisition_value` (money), `share_premium_received` (money), `years_of_real_right` (integer), `years_without_real_estate_income` (integer)
- internos: `capitalization_minimum` (decimal), `specific_transmission_amount` (decimal)
- sub-scopes: —
- salidas: `real_right_adjusted_acquisition_value` (money), `specific_capital_gain` (money), `specific_transmission_value` (money)

#### Enumeraciones

**`NavarreCapitalGainValuationCase`**

- variantes: `Other`, `ListedSecurity`, `UnlistedSecurityWithoutIndependentMarketProof`, `CollectiveInvestment`, `NonCashContribution`

### `Navarre_capital_gains_valuation` — `src/ccaa/2026/navarra/navarre_capital_gains_valuation.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NavarreCapitalGainsValuation`**

- entradas: `accumulated_depreciation` (money), `acquisition_expenses_and_taxes` (money), `improvements_cost` (money), `inheritance_tax_assessed_value` (money), `is_lucrative_acquisition` (boolean), `normal_market_value` (money), `pacto_sucesorio_with_present_effects` (boolean), `real_acquisition_price` (money), `real_transmission_price` (money), `transmission_expenses_and_taxes` (money), `years_since_pact_or_death` (integer)
- internos: `acquisition_amount` (decimal), `transmission_amount` (decimal)
- sub-scopes: —
- salidas: `acquisition_value` (money), `transmission_value` (money)

### `Navarre_capital_income` — `src/ccaa/2026/navarra/navarre_capital_income.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NavarreCapitalIncomeGross`**

- entradas: `assets_affected_to_business_activity` (boolean), `income_comes_from_transmission` (boolean), `market_price_of_goods_or_services` (money), `patrimonial_consideration` (money)
- internos: —
- sub-scopes: —
- salidas: `capital_income_gross` (money), `in_kind_capital_income` (money)

**`NavarreCapitalIncomeNet`**

- entradas: `capital_income_gross` (money), `deductible_expenses` (money)
- internos: `net_amount` (decimal)
- sub-scopes: `gross_scope` (scope `NavarreCapitalIncomeGross`)
- salidas: `net_capital_income` (money)

### `Navarre_care_deduction` — `src/ccaa/2026/navarra/navarre_care_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NavarreCareContributionsDeduction`**

- entradas: `cared_person_completed_age` (integer), `cared_person_gives_right_to_family_minimum` (boolean), `cared_person_is_descendant` (boolean), `employer_social_security_contributions` (money), `taxpayer_completed_age` (integer), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel)
- internos: `care_rate` (decimal)
- sub-scopes: —
- salidas: `care_deduction` (money), `cared_person_qualifies` (boolean)

### `Navarre_collective_investment_and_image_rights` — `src/ccaa/2026/navarra/navarre_collective_investment_and_image_rights.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreCollectiveInvestmentTaxation`**

- entradas: `acquisition_value` (money), `distributed_collective_investment_results` (money), `entity_resident_in_tax_haven` (boolean), `net_asset_value_at_year_end` (money), `number_of_shareholders` (integer), `prior_ownership_percentage` (decimal), `redemption_or_transfer_amount` (money), `redemption_or_transfer_occurred` (boolean), `reinvestment_in_eligible_institution` (boolean), `reinvestment_proceeds_remain_unavailable_to_taxpayer` (boolean), `sicav_capital_reduction_return` (money), `sicav_emission_premium_distribution` (money), `sicav_share_value_increase` (money), `sicav_undistributed_profits` (money), `tax_haven_difference_presumption_applies` (boolean)
- internos: `imputed_difference` (decimal), `sicav_capital_reduction_income_limit` (money)
- sub-scopes: —
- salidas: `collective_investment_gain` (money), `distributed_collective_investment_income` (money), `imputed_income_in_general_base` (money), `sicav_capital_reduction_income` (money), `sicav_emission_premium_income` (money)

**`NavarreImageRightsImputation`**

- entradas: `amount_obtained_by_taxpayer_for_first_assignment` (money), `employer_or_related_party_obtained_image_rights` (boolean), `employment_income` (money), `employment_relationship_exists` (boolean), `foreign_or_spanish_image_rights_tax_paid` (money), `image_rights_consideration` (money), `image_rights_tax_paid_in_tax_haven` (boolean), `image_rights_were_assigned` (boolean), `spanish_gross_tax_on_image_rights_income` (money), `withholding_on_imputation` (money)
- internos: —
- sub-scopes: —
- salidas: `image_rights_deduction_limit` (money), `image_rights_imputed_income` (money)

### `Navarre_deductions_limits` — `src/ccaa/2026/navarra/navarre_deductions_limits.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreDeductionBasesCap`**

- entradas: `charging_point_basis` (money), `donation_basis` (money), `electric_vehicle_basis` (money), `general_taxable_base` (money), `political_party_basis` (money), `renewable_energy_basis` (money), `savings_taxable_base` (money), `union_dues_basis` (money)
- internos: `applied_share` (decimal), `global_cap` (decimal)
- sub-scopes: —
- salidas: `applied_share_of_deduction_bases` (decimal), `deduction_bases_cap` (money)

**`NavarreDeductionsAgainstGrossTax`**

- entradas: `assisted_relative_deduction` (money), `business_activity_deduction` (money), `care_deduction` (money), `charging_point_deduction` (money), `electric_vehicle_deduction` (money), `employee_shareholding_deduction` (money), `energy_efficiency_deduction` (money), `family_minimum_deduction` (money), `housing_lease_deduction` (money), `personal_minimum_deduction` (money), `political_party_deduction` (money), `primary_residence_investment_deduction` (money), `renewable_energy_deduction` (money), `union_dues_deduction` (money), `work_deduction` (money)
- internos: `total_amount` (decimal)
- sub-scopes: —
- salidas: `total_deductions` (money)

### `Navarre_displaced_workers` — `src/ccaa/2026/navarra/navarre_displaced_workers.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreDisplacedWorkersRegime`**

- entradas: `assumes_functions_in_group_entity_abroad` (boolean), `employment_income_is_taxable_under_nonresident_income_tax` (boolean), `foreign_work_compensation` (money), `prior_employer_displacement_condition_is_satisfied` (boolean), `qualifying_employment_contract_or_displacement_letter` (boolean), `spouse_acquires_navarra_tax_residence_due_to_displacement` (boolean), `spouse_displacement_timing_qualifies` (boolean), `spouse_total_regime_taxable_bases` (money), `spouse_years_of_prior_residence_in_spain` (integer), `taxpayer_acquires_navarra_tax_residence_due_to_displacement` (boolean), `taxpayer_total_regime_taxable_bases` (money), `total_employment_compensation` (money), `work_benefits_spanish_employer_or_permanent_establishment` (boolean), `work_is_specially_qualified` (boolean), `works_effectively_in_spain` (boolean), `years_of_prior_residence_in_spain` (integer), `years_since_residence_change` (integer)
- internos: `foreign_work_limit` (decimal)
- sub-scopes: —
- salidas: `displaced_worker_regime_applies` (boolean), `spouse_regime_applies` (boolean)

### `Navarre_double_taxation_deduction` — `src/ccaa/2026/navarra/navarre_double_taxation_deduction.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreDoubleTaxationDeduction`**

- entradas: `foreign_income_general` (money), `foreign_income_savings` (money), `foreign_tax_paid` (money), `general_net_tax_liability` (money), `general_taxable_base` (money), `savings_net_tax_liability` (money), `savings_taxable_base` (money)
- internos: `general_effective_rate` (optional of decimal), `savings_effective_rate` (optional of decimal)
- sub-scopes: —
- salidas: `double_taxation_deduction` (money), `effective_average_tax_rate` (optional of decimal)

### `Navarre_employee_shareholding_deduction` — `src/ccaa/2026/navarra/navarre_employee_shareholding_deduction.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreEmployeeShareholdingDeduction`**

- entradas: `acquisition_amount` (money), `entity_is_patrimonial` (boolean), `family_participation_percentage` (decimal), `is_woman` (boolean), `maintenance_years` (integer), `participation_increase_amount` (money), `previously_applied_deduction` (money), `prior_transmission_within_five_years` (boolean), `shares_are_listed` (boolean), `worked_in_company_years` (integer)
- internos: `accumulated_cap` (decimal), `annual_cap` (decimal), `deduction_rate` (decimal)
- sub-scopes: —
- salidas: `employee_shareholding_carryforward` (money), `employee_shareholding_deduction` (money)

### `Navarre_employment_gross` — `src/ccaa/2026/navarra/navarre_employment_gross.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreEmploymentGrossIncome`**

- entradas: `alimony_annuity_received` (money), `director_fees` (money), `in_kind_income` (money), `public_pension_received` (money), `salary_and_complements` (money), `scholarship_under_labour_relation` (money)
- internos: `gross_amount` (decimal)
- sub-scopes: —
- salidas: `employment_income_gross` (money)

### `Navarre_employment_net` — `src/ccaa/2026/navarra/navarre_employment_net.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NavarreEmploymentNet`**

- entradas: `employment_income_gross` (money), `generation_period_years` (decimal), `irregular_employment_income` (money), `legal_defence_expenses` (money), `professional_body_fees` (money), `social_security_contributions` (money)
- internos: `deductible_expenses` (decimal), `irregular_reduction` (decimal)
- sub-scopes: —
- salidas: `deductible_employment_expenses` (money), `employment_income_reduction` (money), `net_employment_income` (money)

### `Navarre_energy_and_birth_deductions` — `src/ccaa/2026/navarra/navarre_energy_and_birth_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreBirthAndCareBenefitDeduction`**

- entradas: `benefit_split_share` (decimal), `birth_and_care_benefit_amount` (money), `maximum_social_security_benefit_per_descendant` (money), `taxpayer_income_including_exempt` (money)
- internos: `base_cap` (decimal), `deduction_rate` (decimal)
- sub-scopes: —
- salidas: `birth_and_care_deduction` (money), `deduction_percentage` (decimal)

**`NavarreIvpeeDeduction`**

- entradas: `co_ownership_share` (decimal), `installed_capacity_kw` (decimal), `ivpee_quota_paid` (money), `other_eligible_ivpee_quotas` (list of money)
- internos: `deductible_amount` (decimal)
- sub-scopes: —
- salidas: `installation_eligible` (boolean), `ivpee_deduction` (money)

### `Navarre_energy_efficiency_deduction` — `src/ccaa/2026/navarra/navarre_energy_efficiency_deduction.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreEnergyEfficiencyDeduction`**

- entradas: `building_energy_reduction` (decimal), `dwelling_affected_to_business_activity` (boolean), `energy_rating_a_or_b` (boolean), `heating_and_cooling_demand_reduction` (decimal), `non_renewable_primary_energy_reduction` (decimal), `ownership_share_in_owners_community` (decimal), `prior_years_deducted_amount` (money), `section_1_amounts_paid` (money), `section_1_and_2_work_relationship` (NavarreEnergyEfficiencyWorkRelationship), `section_2_amounts_paid` (money), `section_3_amounts_paid` (money), `section_3_certificate_before_2028` (boolean), `sections_1_and_2_certificate_before_2027` (boolean)
- internos: `section_1_deduction` (decimal), `section_2_deduction` (decimal), `section_3_deduction` (decimal)
- sub-scopes: —
- salidas: `energy_efficiency_deduction` (money)

#### Enumeraciones

**`NavarreEnergyEfficiencyWorkRelationship`**

- variantes: `DistinctWorks`, `SameWorkSection1Selected`, `SameWorkSection2Selected`

### `Navarre_energy_investment_deductions` — `src/ccaa/2026/navarra/navarre_energy_investment_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreChargingPointDeduction`**

- entradas: `charging_investment_amount` (money), `charging_power_kw` (decimal)
- internos: `basis_cap` (decimal), `deduction_rate` (decimal)
- sub-scopes: —
- salidas: `charging_point_deduction` (money)

**`NavarreElectricVehicleDeduction`**

- entradas: `electric_vehicle` (boolean), `family_unit` (boolean), `insurance_indemnity_received` (money), `plug_in_hybrid_vehicle` (boolean), `taxpayer_income_including_exempt` (money), `vehicle_category` (NavarreVehicleCategory), `vehicle_price` (money)
- internos: `basis_cap` (decimal), `deduction_rate` (decimal)
- sub-scopes: —
- salidas: `electric_vehicle_deduction` (money)

**`NavarreRenewableEnergyDeduction`**

- entradas: `connected_to_hydraulic_heating_system` (boolean), `grid_isolated_installation` (boolean), `installation_for_self_consumption` (boolean), `investment_above_mandatory_minimum` (money), `investment_amount` (money), `mandatory_by_building_code` (boolean), `microgrid_with_two_renewable_sources` (boolean), `no_greenhouse_gas_emissions` (boolean), `owners_community_investment` (boolean), `renewable_hydrogen_use_percentage` (decimal), `renewable_share_of_heat_pump` (decimal), `shared_self_consumption_or_energy_community` (boolean), `storage_capacity_kwh` (decimal)
- internos: `deduction_rate` (decimal)
- sub-scopes: —
- salidas: `renewable_energy_deduction` (money)

#### Enumeraciones

**`NavarreVehicleCategory`**

- variantes: `PassengerCarM1`, `LightTruckN1`, `MopedL1e`, `TricycleL2e`, `LightQuadricycleL6e`, `HeavyQuadricycleL7e`, `MotorcycleL3eL4eL5e`

### `Navarre_exempt_income` — `src/ccaa/2026/navarra/navarre_exempt_income.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`NavarreCappedExemptions`**

- entradas: `dismissal_indemnity` (money), `feaga_feader_aid` (money), `fleet_conversion_aid` (money), `foreign_work_income` (money), `invention_reward_income` (money), `legally_mandatory_dismissal_indemnity` (money), `share_purchase_income` (money)
- internos: —
- sub-scopes: —
- salidas: `exempt_agricultural_aids` (money), `exempt_dismissal_indemnity` (money), `exempt_foreign_work_income` (money), `exempt_invention_reward_income` (money), `exempt_share_purchase_income` (money)

**`NavarreExemptIncome`**

- entradas: `capped_exempt_income` (money), `uncapped_exempt_income` (money)
- internos: —
- sub-scopes: —
- salidas: `exempt_income_total` (money)

### `Navarre_family_unit` — `src/ccaa/2026/navarra/navarre_family_unit.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreFamilyUnit`**

- entradas: `all_members_wish_joint_filing` (boolean), `children_living_independently_with_consent_count` (integer), `children_minor_or_with_curatorship_count` (integer), `guardianship_or_foster_care_count` (integer), `joint_filing_elected` (boolean), `judicial_custody_count` (integer), `marital_status` (NavarreMaritalStatus), `member_death_date` (optional of date), `surviving_spouse_remarried_before_year_end` (boolean)
- internos: —
- sub-scopes: —
- salidas: `family_unit_member_count` (integer), `family_unit_type` (NavarreFamilyUnitType), `joint_filing_applies` (boolean)

#### Enumeraciones

**`NavarreFamilyUnitType`**

- variantes: `SpousesAndChildren`, `StablePartnerAndChildren`, `SingleParentAndChildren`

**`NavarreMaritalStatus`**

- variantes: `MarriedNotLegallySeparated`, `StablePartner`, `LegallySeparatedOrSingle`

### `Navarre_housing_access_deductions` — `src/ccaa/2026/navarra/navarre_housing_access_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreHousingAccessDeductions`**

- entradas: `advance_payment_requested` (boolean), `assets_value_excluding_business_assets` (money), `contract_holders_count` (integer), `family_unit_income` (money), `general_base_plus_exempt_income` (money), `housing_access_category` (NavarreHousingAccessCategory), `joint_filing` (boolean), `monthly_rent_paid` (money), `monthly_rent_price` (money), `prior_consecutive_access_deduction_years` (integer), `savings_base_declared` (money), `taxpayer_income` (money), `tenant_completed_age` (integer), `transfer_income_last_five_years` (money), `weighted_family_income_over_sara` (decimal)
- internos: `access_cap` (decimal), `access_rate` (decimal), `emancipation_cap` (decimal), `emancipation_rate` (decimal), `holders_share` (decimal)
- sub-scopes: —
- salidas: `emancipation_deduction` (money), `housing_access_deduction` (money)

#### Enumeraciones

**`NavarreHousingAccessCategory`**

- variantes: `NotEligible`, `SocialIntegrationProgram`, `HousingCensusOrProtectedTenant`

### `Navarre_housing_lease_deduction` — `src/ccaa/2026/navarra/navarre_housing_lease_deduction.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreHousingLeaseDeduction`**

- entradas: `both_parents_cohabit_or_shared_custody` (boolean), `rent_paid` (money), `single_parent_family_unit` (boolean), `taxpayer_completed_age` (integer), `taxpayer_income` (money)
- internos: `deduction_cap` (decimal), `deduction_rate` (decimal), `increase_applies` (boolean), `rent_over_income_ratio` (decimal)
- sub-scopes: —
- salidas: `housing_lease_deduction` (money), `rent_over_income_requirement_met` (boolean)

### `Navarre_in_kind_employment` — `src/ccaa/2026/navarra/navarre_in_kind_employment.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NavarreInKindExemptions`**

- entradas: `group_participation_after_delivery` (decimal), `health_insurance_beneficiary_has_disability` (boolean), `health_insurance_premium` (money), `shares_delivered_value` (money), `shares_for_business_plan_amount` (money), `transport_card_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `exempt_in_kind_income` (money)

**`NavarreInKindValuation`**

- entradas: `acquisition_value_dwelling` (money), `cadastral_value_dwelling` (money), `ordinary_discount_amount` (money), `other_labour_consideration` (money), `public_offer_price` (money), `retail_price` (money), `vehicle_cost` (money), `vehicle_use_years` (integer)
- internos: `discount_coefficient` (decimal), `housing_coefficient` (decimal), `vehicle_coefficient` (decimal)
- sub-scopes: —
- salidas: `discount_in_kind_valuation` (money), `housing_in_kind_valuation` (money), `in_kind_income_total` (money), `vehicle_in_kind_valuation` (money)

### `Navarre_income_estimation` — `src/ccaa/2026/navarra/navarre_income_estimation.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`NavarreDeemedIncome`**

- entradas: `arm_length_value` (money), `declared_consideration` (money), `legal_interest_rate` (decimal), `loan_accrued_interest` (money), `loan_principal` (money), `market_value` (money), `related_party_transaction_amount` (money)
- internos: `market_value_difference` (decimal)
- sub-scopes: —
- salidas: `deemed_income` (money), `estimated_loan_interest` (money), `related_party_adjustment` (money)

### `Navarre_income_individualization` — `src/ccaa/2026/navarra/navarre_income_individualization.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreCapitalIndividualization`**

- entradas: `capital_income_amount` (money), `ownership_share` (decimal)
- internos: —
- sub-scopes: —
- salidas: `individual_capital_income` (money)

**`NavarreEmploymentIndividualization`**

- entradas: `benefit_holder_is_taxpayer` (boolean), `employment_income_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `individual_employment_income` (money)

**`NavarrePatrimonialIndividualization`**

- entradas: `capital_variation_amount` (money), `taxpayer_ownership_share` (decimal), `unjustified_increase_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `individual_capital_variation` (money)

### `Navarre_joint_filing` — `src/ccaa/2026/navarra/navarre_joint_filing.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreJointFiling`**

- entradas: `both_parents_cohabit` (boolean), `family_unit_income` (money), `member_general_taxable_base` (list of money), `member_gross_tax` (list of money), `member_negative_balances` (list of money), `member_savings_taxable_base` (list of money), `shared_custody` (boolean), `single_parent_family_unit` (boolean)
- internos: `member_quota_sum` (decimal)
- sub-scopes: —
- salidas: `article_62_2_income_limit` (money), `article_75_minimum_personal_increment` (money), `family_unit_gross_tax` (money)

### `Navarre_movable_capital_gross` — `src/ccaa/2026/navarra/navarre_movable_capital_gross.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreMovableCapitalGross`**

- entradas: `accessory_expenses` (money), `acquisition_value_of_financial_assets` (money), `acquisition_value_of_shares` (money), `dividends_received` (money), `equity_value_last_closed_year` (money), `group_participation_percentage` (decimal), `holding_years` (integer), `homogeneous_assets_acquired_within_two_months` (boolean), `interest_income` (money), `share_premium_distribution` (money), `transfer_value_of_financial_assets` (money)
- internos: `premium_adjustment` (decimal)
- sub-scopes: —
- salidas: `adjusted_acquisition_value` (money), `deferred_negative_income` (money), `movable_capital_income_gross` (money)

### `Navarre_movable_capital_net` — `src/ccaa/2026/navarra/navarre_movable_capital_net.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreMovableCapitalIncome`**

- entradas: `acquired_mortis_causa` (boolean), `administration_and_deposit_expenses` (money), `annuitant_age` (integer), `annuity_amount` (money), `annuity_duration_years` (decimal), `business_deferred_payment_interest` (money), `capital_received` (money), `exempt_gross_income_from_securities` (money), `gross_income_from_securities` (money), `irregular_mobiliary_income` (money), `movable_capital_income_gross` (money), `other_mobiliary_income` (money), `premiums_paid` (money), `temporary_annuity` (boolean)
- internos: `annuity_and_other_income` (decimal), `annuity_rate` (decimal), `expense_cap` (decimal), `irregular_reduction` (decimal)
- sub-scopes: —
- salidas: `deductible_expenses` (money), `net_movable_capital_income` (money)

### `Navarre_pension_deductions` — `src/ccaa/2026/navarra/navarre_pension_deductions.catala_en.md`

Dependencias: —

#### Scopes

**`NavarrePensionDeductions`**

- entradas: `advance_payment_received` (boolean), `concurrent_pensions_amount` (money), `days_entitled_to_pension` (integer), `days_in_tax_period` (integer), `family_unit_limit_applies` (boolean), `gender_gap_and_maternity_complements` (money), `has_right_to_minimum_complements` (boolean), `is_sovi_pension` (boolean), `minimum_annual_pension_amount` (money), `obliged_to_file_wealth_tax` (boolean), `other_income_excluding_pensions` (money), `retirement_pension_annual_amount` (money), `social_guaranteed_income_days` (integer), `widowhood_pension_annual_amount` (money)
- internos: `annual_pension_amount` (decimal), `deduction_amount` (decimal), `income_limit_amount` (decimal)
- sub-scopes: —
- salidas: `income_limit` (money), `pension_deduction` (money)

### `Navarre_personal_and_family_minimum_deduction` — `src/ccaa/2026/navarra/navarre_personal_and_family_minimum_deduction.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NavarreFamilyMinimumDeduction`**

- entradas: `ascendant_completed_age` (integer), `ascendant_gives_right_to_disability_deduction` (boolean), `ascendant_income` (money), `closest_degree_holder_income` (money), `descendant_completed_age` (integer), `descendant_income` (money), `descendant_ordinal` (integer), `descendant_under_three_or_adopted` (boolean), `international_adoption` (boolean), `iprem` (money), `relative_disability_level` (Fiscal_types.DisabilityLevel), `relative_income` (money), `taxpayer_income_including_exempt` (money), `taxpayer_is_closest_degree_holder` (boolean), `taxpayers_sharing_deduction` (integer)
- internos: `degree_priority_applies` (boolean), `income_increase_rate` (decimal), `sharing_share` (decimal)
- sub-scopes: —
- salidas: `ascendants_deduction` (money), `descendants_deduction` (money), `disabled_relatives_deduction` (money), `family_minimum_deduction` (money)

**`NavarrePersonalMinimumDeduction`**

- entradas: `disability_level` (Fiscal_types.DisabilityLevel), `taxpayer_completed_age` (integer), `taxpayer_income` (money)
- internos: `age_increase` (decimal), `disability_increase` (decimal), `income_increase` (decimal)
- sub-scopes: —
- salidas: `personal_minimum_deduction` (money)

### `Navarre_personal_scope` — `src/ccaa/2026/navarra/navarre_personal_scope.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NavarreIncomeAttribution`**

- entradas: `entity_income` (money), `participation_share` (decimal)
- internos: —
- sub-scopes: —
- salidas: `attributed_income` (money)

**`NavarreResidenceCheck`**

- entradas: `taxpayer_foral_territory` (Fiscal_types.ForalTerritory)
- internos: —
- sub-scopes: —
- salidas: `navarra_regime_applies` (boolean)

**`NavarreTaxpayerStatus`**

- entradas: `new_residence_in_tax_haven` (boolean), `spanish_nationality` (boolean), `years_since_residence_change` (integer)
- internos: —
- sub-scopes: —
- salidas: `is_taxpayer` (boolean)

### `Navarre_primary_residence_investment_deduction` — `src/ccaa/2026/navarra/navarre_primary_residence_investment_deduction.catala_en.md`

Dependencias: —

#### Scopes

**`NavarrePrimaryResidenceInvestmentDeduction`**

- entradas: `acquisition_or_works_before_2013` (boolean), `amounts_paid_in_period` (money), `investment_category` (NavarreResidenceInvestmentCategory), `joint_filing` (boolean), `periods_since_first_payment` (integer), `price_limited_or_protected_housing` (boolean)
- internos: `basis_cap` (decimal), `deduction_rate` (decimal)
- sub-scopes: —
- salidas: `primary_residence_investment_deduction` (money)

#### Enumeraciones

**`NavarreResidenceInvestmentCategory`**

- variantes: `AcquisitionOrConstruction`, `Rehabilitation`, `AccessibilityWorks`

### `Navarre_real_estate_income` — `src/ccaa/2026/navarra/navarre_real_estate_income.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreRealEstateIncome`**

- entradas: `amounts_paid_by_tenant` (money), `depreciation` (money), `excess_expenses_from_prior_years` (money), `housing_intermediated_by_public_company` (boolean), `income_collected_in_installments` (boolean), `irregular_rental_income` (money), `necessary_expenses` (money), `permanent_housing_lease` (boolean), `related_party_degree` (integer), `rent_amount` (money), `tensioned_residential_market_zone` (boolean), `usufruct_value_for_inheritance_tax` (money), `vat_amount` (money)
- internos: `gross_amount` (decimal), `housing_reduction_rate` (decimal), `irregular_reduction` (decimal)
- sub-scopes: —
- salidas: `excess_expenses_to_carry_forward` (money), `gross_rental_income` (money), `net_real_estate_income` (money)

### `Navarre_scale` — `src/ccaa/2026/navarra/navarre_scale.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`NavarreGeneralScale`**

- entradas: `alimentary_annuities_to_children` (money), `annuity_justified_by_bank_document` (boolean), `child_has_disability_at_least_33` (boolean), `general_taxable_base` (money), `shared_custody` (boolean)
- internos: `annuities_limit` (decimal)
- sub-scopes: `annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `general_average_tax_rate` (optional of decimal), `general_gross_tax` (money), `general_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`NavarreGrossTax`**

- entradas: `alimentary_annuities_to_children` (money), `annuity_justified_by_bank_document` (boolean), `child_has_disability_at_least_33` (boolean), `general_taxable_base` (money), `savings_taxable_base` (money), `shared_custody` (boolean)
- internos: —
- sub-scopes: `general_scope` (scope `NavarreGeneralScale`), `savings_scope` (scope `NavarreSavingsScale`)
- salidas: `gross_tax` (money)

**`NavarreSavingsScale`**

- entradas: `savings_taxable_base` (money)
- internos: —
- sub-scopes: `savings_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `savings_gross_tax` (money), `savings_scale_brackets` (list of Fiscal_math.ScaleBracket)

### `Navarre_tax_bases` — `src/ccaa/2026/navarra/navarre_tax_bases.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreGeneralTaxBase`**

- entradas: `attributed_and_imputed_income` (money), `capital_gain_or_loss_balance` (money), `net_business_income` (money), `net_employment_income` (money), `net_movable_capital_income` (money), `net_real_estate_income` (money), `prior_years_negative_capital_balance` (money)
- internos: `compensation_coefficient` (decimal), `income_balance` (decimal)
- sub-scopes: —
- salidas: `general_tax_base` (money), `pending_negative_capital_balance` (money)

**`NavarreSavingsTaxBase`**

- entradas: `prior_years_negative_savings_balance` (money), `savings_capital_variation` (money), `savings_mobiliary_income` (money)
- internos: `savings_balance` (decimal), `savings_compensation_coefficient` (decimal)
- sub-scopes: —
- salidas: `pending_negative_savings_balance` (money), `savings_tax_base` (money)

### `Navarre_tax_liability` — `src/ccaa/2026/navarra/navarre_tax_liability.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreTaxLiability`**

- entradas: `double_taxation_deduction` (money), `gross_tax` (money), `installment_payments` (money), `nonresident_tax_paid_on_residence_change` (money), `total_deductions` (money), `transparency_and_image_rights_deductions` (money), `withholdings_and_payments_on_account` (money)
- internos: `differential_amount` (decimal), `net_amount` (decimal)
- sub-scopes: —
- salidas: `differential_tax_due` (money), `net_tax_liability` (money)

### `Navarre_tax_period_and_imputation` — `src/ccaa/2026/navarra/navarre_tax_period_and_imputation.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NavarreTaxPeriodAndImputation`**

- entradas: `days_in_tax_period` (integer), `days_in_tax_year` (integer), `death_date` (optional of date), `delivery_date` (optional of date), `installments_collected_in_period` (money), `joint_filing` (boolean), `last_installment_due_date` (optional of date), `operation_installment_income` (money), `public_aid_amount` (money), `public_aid_imputed_to_operation_period` (boolean), `tax_year` (integer)
- internos: `prorating_fraction` (decimal)
- sub-scopes: —
- salidas: `income_imputed_to_period` (money), `pending_income_to_next_period` (money), `prorating_share` (decimal)

### `Navarre_taxable_base_reductions` — `src/ccaa/2026/navarra/navarre_taxable_base_reductions.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreTaxBaseReductions`**

- entradas: `alimony_annuities_not_for_children` (money), `company_employment_income` (money), `employer_collective_dependency_premiums` (money), `employer_contributions` (money), `mutualidad_contributions` (money), `net_employment_and_business_income` (money), `participant_completed_age` (integer), `pension_plan_contributions` (money), `sectoral_plan_contributions` (money), `severe_dependency_insurance_premiums` (money), `spousal_compensation_payments` (money), `spouse_contributions` (money), `spouse_net_income` (money)
- internos: `contribution_limit` (decimal), `income_percentage_limit` (decimal)
- sub-scopes: —
- salidas: `alimony_reduction` (money), `reductions_amount` (money), `total_prevision_social_reduction` (money)

**`NavarreTaxableBases`**

- entradas: `alimony_annuities_not_for_children` (money), `company_employment_income` (money), `employer_collective_dependency_premiums` (money), `employer_contributions` (money), `general_tax_base` (money), `mutualidad_contributions` (money), `net_employment_and_business_income` (money), `participant_completed_age` (integer), `pension_plan_contributions` (money), `prior_years_negative_taxable_base` (money), `savings_tax_base` (money), `sectoral_plan_contributions` (money), `severe_dependency_insurance_premiums` (money), `spousal_compensation_payments` (money), `spouse_contributions` (money), `spouse_net_income` (money)
- internos: `positive_general_base` (decimal)
- sub-scopes: `reductions_scope` (scope `NavarreTaxBaseReductions`)
- salidas: `general_taxable_base` (money), `pending_negative_taxable_base` (money), `savings_taxable_base` (money)

### `Navarre_taxable_event` — `src/ccaa/2026/navarra/navarre_taxable_event.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreTaxableEvent`**

- entradas: `income_item_amount` (money), `income_item_class` (NavarreIncomeClass), `income_item_subject_to_inheritance_tax` (boolean)
- internos: —
- sub-scopes: —
- salidas: `income_item_is_taxable` (boolean), `non_subject_income_amount` (money), `taxable_income_amount` (money)

#### Enumeraciones

**`NavarreIncomeClass`**

- variantes: `EmploymentIncome`, `CapitalIncome`, `BusinessIncome`, `CapitalVariation`, `AttributedIncome`

### `Navarre_transparency` — `src/ccaa/2026/navarra/navarre_transparency.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreTransparencyImputation`**

- entradas: `article_51_3_i_income` (money), `article_51_3_income_sum` (money), `foreign_tax_on_distributed_dividends` (money), `foreign_tax_paid` (money), `foreign_tax_under_spanish_rules` (money), `full_income_imputation_under_article_51_2` (boolean), `ownership_percentage_at_closing` (decimal), `spanish_gross_tax_on_previously_imputed_income` (money), `tax_paid_in_non_cooperative_jurisdiction` (boolean), `total_entity_taxable_income` (money)
- internos: —
- sub-scopes: —
- salidas: `foreign_tax_deduction_limit` (money), `imputed_income` (money)

### `Navarre_unions_and_parties_deduction` — `src/ccaa/2026/navarra/navarre_unions_and_parties_deduction.catala_en.md`

Dependencias: —

#### Scopes

**`NavarreUnionAndPartyDeduction`**

- entradas: `contributions_declared_by_the_party` (boolean), `dues_declared_by_the_organization` (boolean), `earns_employment_income` (boolean), `political_party_contributions` (money), `union_dues` (money)
- internos: `party_base` (decimal), `union_base` (decimal)
- sub-scopes: —
- salidas: `political_party_deduction` (money), `union_dues_deduction` (money)

### `Navarre_work_and_activity_deduction` — `src/ccaa/2026/navarra/navarre_work_and_activity_deduction.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`NavarreBusinessActivityDeduction`**

- entradas: `active_worker` (boolean), `deductible_expenses` (money), `disability_level` (Fiscal_types.DisabilityLevel), `general_scale_brackets` (list of Fiscal_math.ScaleBracket), `gross_business_income` (money), `has_employment_income` (boolean), `income_attribution_entities_activity` (boolean), `income_subject_to_withholding_percentage` (decimal), `net_business_income` (money), `net_employment_income` (money), `simplified_modality_eligible_activity` (boolean), `special_modality_eligible_activity` (boolean), `unemployment_benefits_amount` (money)
- internos: `base_deduction` (decimal), `disability_increase` (decimal), `expenses_ratio` (decimal)
- sub-scopes: `cap_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `business_activity_deduction` (money)

**`NavarreWorkDeduction`**

- entradas: `active_worker` (boolean), `disability_level` (Fiscal_types.DisabilityLevel), `general_scale_brackets` (list of Fiscal_math.ScaleBracket), `net_employment_income` (money)
- internos: `base_deduction` (decimal), `disability_increase` (decimal)
- sub-scopes: `cap_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `work_deduction` (money)

### `Fiscal_math` — `src/core/fiscal_math.catala_en.md`

Dependencias: —

#### Scopes

**`ProgressiveScale`**

- entradas: `base_amount` (money), `scale_brackets` (list of ScaleBracket)
- internos: —
- sub-scopes: —
- salidas: `scale_gross_tax` (money)

#### Estructuras

**`ScaleBracket`**

- datos: `applicable_rate` (decimal), `bracket_floor` (money), `bracket_width` (optional of money)

### `Fiscal_types` — `src/core/fiscal_types.catala_en.md`

Dependencias: —

#### Scopes

**`CompletedAge`**

- entradas: `birth_date` (date), `reference_date` (date)
- internos: `anniversary_day` (integer), `birthday_reached` (boolean), `reference_year` (integer)
- sub-scopes: —
- salidas: `completed_age` (integer)

**`TaxPeriod`**

- entradas: `deceased_on` (optional of date), `tax_year` (integer)
- internos: `death_shortens_period` (boolean), `year_end` (date)
- sub-scopes: `precondition` (scope `TaxPeriodPrecondition`)
- salidas: `accrual_date` (date), `period_end` (date), `period_start` (date)

**`TaxPeriodPrecondition`**

- entradas: `deceased_on` (optional of date), `tax_year` (integer)
- internos: —
- sub-scopes: —
- salidas: `deceased_on_within_tax_year` (boolean)

#### Enumeraciones

**`AutonomousCity`**

- variantes: `Ceuta`, `Melilla`

**`BasqueHistoricalTerritory`**

- variantes: `Alava`, `Bizkaia`, `Gipuzkoa`

**`CommonRegimeAutonomousCommunity`**

- variantes: `Andalusia`, `Aragon`, `Asturias`, `BalearicIslands`, `CanaryIslands`, `Cantabria`, `CastileAndLeon`, `CastileLaMancha`, `Catalonia`, `Extremadura`, `Galicia`, `LaRioja`, `Madrid`, `Murcia`, `ValencianCommunity`

**`DisabilityLevel`**

- variantes: `None`, `Between33And65`, `AtLeast65`

**`FilingMode`**

- variantes: `Individual`, `Joint`

**`ForalTerritory`**

- variantes: `Navarre`, `Basque` (BasqueHistoricalTerritory)

**`ResidenceTerritory`**

- variantes: `CommonRegime` (CommonRegimeAutonomousCommunity), `ForalRegime` (ForalTerritory), `CityRegime` (AutonomousCity), `AbroadRegime`

### `Iivtnu_objective_base_and_tax` — `src/iivtnu/2026/iivtnu_objective_base_and_tax.catala_en.md`

Dependencias: —

#### Scopes

**`IivtnuObjectiveBaseAndTax`**

- entradas: `accrual_date` (date), `completed_months` (integer), `evidence_complete` (boolean), `habitual_home` (boolean), `inheritance_rebate_rate` (optional of decimal), `land_cadastral_value` (money), `mortis_causa_transfer` (boolean), `municipal_cadastral_reduction` (decimal), `municipal_coefficient` (decimal), `municipal_rate` (decimal), `ordinance_conditions_met` (boolean), `ordinance_requires_habitual_home` (boolean), `previous_land_value` (optional of money), `qualifying_relative` (boolean), `real_increase_exact` (optional of decimal), `real_method_requested` (boolean), `revaluation_reduction` (decimal), `revaluation_year` (integer), `right_value_share` (decimal), `subject_to_iivtnu` (boolean)
- internos: `adjusted_land_value` (decimal), `gross_tax_exact` (decimal), `objective_base_exact` (decimal), `taxable_base_exact` (decimal)
- sub-scopes: —
- salidas: `applicable_coefficient` (decimal), `generation_years` (integer), `gross_tax` (money), `inheritance_rebate` (money), `maximum_coefficient` (decimal), `minimum_base` (money), `net_tax` (money), `objective_base` (money), `real_method_applies` (boolean), `taxable_base` (money)

### `Iivtnu_real_increase` — `src/iivtnu/2026/iivtnu_real_increase.catala_en.md`

Dependencias: —

#### Scopes

**`IivtnuRealIncrease`**

- entradas: `acquisition_isd_value` (optional of money), `acquisition_title_value` (money), `assessed_acquisition_value` (optional of money), `assessed_transfer_value` (optional of money), `includes_building` (boolean), `land_cadastral_value` (money), `ownership_or_enjoyment_transfer` (boolean), `statutory_exclusion` (boolean), `titles_provided` (boolean), `total_cadastral_value` (money), `transfer_declared` (boolean), `transfer_isd_value` (optional of money), `transfer_title_value` (money), `urban_or_special_land` (boolean)
- internos: `acquisition_value` (money), `transfer_value` (money)
- sub-scopes: —
- salidas: `evidence_complete` (boolean), `land_share` (optional of decimal), `no_increase_established` (boolean), `real_increase` (optional of money), `real_increase_exact` (optional of decimal), `subject_to_iivtnu` (boolean)

### `Ip_andalucia` — `src/ip/2026/ip_andalucia.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpAndaluciaParameters`**

- entradas: `disability_level` (Fiscal_types.DisabilityLevel)
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpAndaluciaRelief`**

- entradas: `ceuta_melilla_bonus` (money), `claims_difference_bonus` (boolean), `foreign_tax_deduction` (money), `itsgf_net_gross_tax` (money), `net_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_bonus_amount` (money)

### `Ip_aragon` — `src/ip/2026/ip_aragon.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpAragonParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpAragonRelief`**

- entradas: `ceuta_melilla_bonus` (money), `foreign_tax_deduction` (money), `net_gross_tax` (money), `net_wealth` (money), `protected_assets_value` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_bonus_amount` (money)

### `Ip_art_and_residual_assets` — `src/ip/2026/ip_art_and_residual_assets.catala_en.md`

Dependencias: —

#### Scopes

**`IpArtAndAntiquesValue`**

- entradas: `age_years` (integer), `is_original_work` (boolean), `market_value` (money), `original_characteristics_unmodified` (boolean)
- internos: —
- sub-scopes: —
- salidas: `art_and_antiques_value` (money), `qualifies_as_art_or_antique` (boolean)

**`IpResidualAssetsValue`**

- entradas: `market_price` (money)
- internos: —
- sub-scopes: —
- salidas: `residual_assets_value` (money)

### `Ip_assessment_regime` — `src/ip/2026/ip_assessment_regime.catala_en.md`

Dependencias: —

#### Scopes

**`IpBaseAssessmentRegime`**

- entradas: `article_50_lgt_circumstances_present` (boolean), `asset_class` (IpAssetClass), `uses_official_tables_article_18` (boolean)
- internos: —
- sub-scopes: —
- salidas: `assessment_regime` (IpAssessmentRegime), `pericial_valuation_available` (boolean)

#### Enumeraciones

**`IpAssessmentRegime`**

- variantes: `Direct`, `Indirect`

**`IpAssetClass`**

- variantes: `MovableMarketValued`, `ArtAntiqueOrResidual`, `OtherAssets`

### `Ip_asset_attribution` — `src/ip/2026/ip_asset_attribution.catala_en.md`

Dependencias: —

#### Scopes

**`IpAssetAttribution`**

- entradas: `asset_is_common_to_spouses` (boolean), `asset_value` (money), `proven_marriage_share` (decimal), `registral_title_holder_is_taxpayer` (boolean)
- internos: —
- sub-scopes: —
- salidas: `attributed_share` (decimal), `attributed_value` (money)

**`IpDeferredPriceAllocation`**

- entradas: `amounts_paid_by_buyer_before_accrual` (money), `asset_value` (money), `deferred_consideration_value` (money), `sale_with_reserved_domain` (boolean)
- internos: —
- sub-scopes: —
- salidas: `buyer_asset_value` (money), `buyer_debt_value` (money), `seller_asset_value` (money), `seller_right_value` (money)

### `Ip_asturias` — `src/ip/2026/ip_asturias.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpAsturiasParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpAsturiasRegionalGrossTax`**

- entradas: `liquidable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_gross_tax` (money)

**`IpAsturiasRelief`**

- entradas: `ceuta_melilla_bonus` (money), `foreign_tax_deduction` (money), `net_gross_tax` (money), `net_wealth` (money), `protected_assets_value` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_bonus_amount` (money)

### `Ip_business_and_shareholding_exemption` — `src/ip/2026/ip_business_and_shareholding_exemption.catala_en.md`

Dependencias: —

#### Scopes

**`IpBusinessAssetsExemption`**

- entradas: `activity_exercised_habitually_personally_and_directly` (boolean), `activity_income` (money), `business_assets_value` (money), `other_income_excluding_participation_remuneration` (money), `spouse_common_assets_used_in_activity` (boolean)
- internos: —
- sub-scopes: —
- salidas: `activity_is_main_income_source` (boolean), `business_assets_exempt_value` (money)

**`IpShareholdingExemption`**

- entradas: `asset_management_days` (integer), `business_and_professional_income` (money), `business_assets_net_of_debts_value` (money), `director_remuneration` (money), `entity_is_asset_management_company` (boolean), `entity_net_equity_value` (money), `family_group_member_directs_and_is_remunerated` (boolean), `family_group_stake` (decimal), `personal_work_income` (money), `shareholding_value` (money), `shares_valued_per_article_16_1` (money), `taxpayer_directs_entity` (boolean), `taxpayer_individual_stake` (decimal)
- internos: `shareholding_conditions_met_by_direction` (boolean), `shareholding_conditions_met_by_entity` (boolean), `shareholding_conditions_met_by_stake` (boolean)
- sub-scopes: —
- salidas: `exempt_proportion` (decimal), `shareholding_conditions_met` (boolean), `shareholding_exempt_value` (money)

### `Ip_canarias` — `src/ip/2026/ip_canarias.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpCanariasParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpCanariasProtectedAssets`**

- entradas: `protected_assets_value` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_exempt_assets_value` (money)

### `Ip_cantabria` — `src/ip/2026/ip_cantabria.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpCantabriaParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpCantabriaRegionalGrossTax`**

- entradas: `liquidable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_gross_tax` (money)

### `Ip_cantabria_bonuses` — `src/ip/2026/ip_cantabria_bonuses.catala_en.md`

Dependencias: —

#### Scopes

**`IpCantabriaRelief`**

- entradas: `ceuta_melilla_bonus` (money), `claims_difference_bonus` (boolean), `foreign_tax_deduction` (money), `itsgf_net_gross_tax` (money), `liquidable_base` (money), `net_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_bonus_amount` (money)

### `Ip_castilla_la_mancha` — `src/ip/2026/ip_castilla_la_mancha.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpCastillaLaManchaParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpCastillaLaManchaStateRelief`**

- entradas: `ceuta_melilla_bonus` (money), `foreign_tax_deduction` (money), `net_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money)

### `Ip_castilla_y_leon` — `src/ip/2026/ip_castilla_y_leon.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpCastillaYLeonParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpCastillaYLeonProtectedAssets`**

- entradas: `protected_assets_value` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_exempt_assets_value` (money)

### `Ip_cataluna` — `src/ip/2026/ip_cataluna.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`IpCatalunaParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpCatalunaRegionalGrossTax`**

- entradas: `liquidable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_gross_tax` (money)

### `Ip_cataluna_bonuses` — `src/ip/2026/ip_cataluna_bonuses.catala_en.md`

Dependencias: —

#### Scopes

**`IpCatalunaRelief`**

- entradas: `ceuta_melilla_bonus` (money), `foreign_tax_deduction` (money), `forest_assets_value` (money), `net_gross_tax` (money), `net_wealth` (money), `protected_assets_value` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_bonus_amount` (money)

### `Ip_comunitat_valenciana` — `src/ip/2026/ip_comunitat_valenciana.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`IpComunitatValencianaParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpComunitatValencianaRegionalGrossTax`**

- entradas: `liquidable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_gross_tax` (money)

**`IpComunitatValencianaRelief`**

- entradas: `ceuta_melilla_bonus` (money), `eligible_startup_loans_value` (money), `eligible_startup_shares_value` (money), `foreign_tax_deduction` (money), `net_gross_tax` (money), `net_wealth` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_deduction_amount` (money)

**`IpComunitatValencianaStartupInvestment`**

- entradas: `investment_value` (money), `is_loan` (boolean), `maximum_annual_principal_repayment_rate` (decimal), `term_in_years` (integer)
- internos: —
- sub-scopes: —
- salidas: `eligible_investment_value` (money)

### `Ip_concessions_and_intangible_rights` — `src/ip/2026/ip_concessions_and_intangible_rights.catala_en.md`

Dependencias: —

#### Scopes

**`IpAcquiredIntangibleRightsValue`**

- entradas: `acquisition_value` (money), `rights_affected_to_business` (boolean)
- internos: —
- sub-scopes: —
- salidas: `acquired_intangible_rights_value` (money)

**`IpConcessionsValue`**

- entradas: `concession_value_per_itp` (money)
- internos: —
- sub-scopes: —
- salidas: `concessions_value` (money)

### `Ip_deposits_and_fixed_income` — `src/ip/2026/ip_deposits_and_fixed_income.catala_en.md`

Dependencias: —

#### Scopes

**`IpDepositsValue`**

- entradas: `accrual_balance` (money), `funds_withdrawn_for_assets_or_debt_repayment` (money), `last_quarter_average_balance` (money), `loan_proceeds_deposited_in_last_quarter` (money)
- internos: —
- sub-scopes: —
- salidas: `average_balance_applied` (boolean), `deposits_value` (money)

**`IpFixedIncomeSecuritiesValue`**

- entradas: `fourth_quarter_average_market_price` (money), `nominal_value` (money), `redemption_premium_value` (money), `traded_in_organised_market` (boolean)
- internos: —
- sub-scopes: —
- salidas: `fixed_income_value` (money)

### `Ip_exempt_assets` — `src/ip/2026/ip_exempt_assets.catala_en.md`

Dependencias: —

#### Scopes

**`IpExemptAssets`**

- entradas: `art_objects_below_ley_16_1985_26_4_threshold` (boolean), `art_objects_deposited_in_museum` (boolean), `art_objects_value` (money), `artwork_owned_by_author` (boolean), `collective_insurance_pension_commitments_value` (money), `company_prevision_plan_rights_value` (money), `dependency_insurance_rights_value` (money), `deposit_years` (integer), `historical_heritage_asset_value` (money), `historical_heritage_registered` (boolean), `household_goods_value` (money), `industrial_property_affected_to_business` (boolean), `industrial_property_rights_value` (money), `insured_prevision_plan_rights_value` (money), `intellectual_property_rights_value` (money), `non_resident_exempt_securities_value` (money), `pan_european_pension_rights_value` (money), `pension_plan_rights_value` (money), `protected_by_urban_planning_or_catalogue` (boolean), `regional_historical_heritage_asset_value` (money), `regional_historical_heritage_registered` (boolean), `site_asset_age_years` (integer), `within_archaeological_zone` (boolean), `within_historic_site_or_ensemble` (boolean)
- internos: `art_objects_exempt_value` (money), `historical_heritage_exempt_value` (money), `social_security_instruments_exempt_value` (money)
- sub-scopes: —
- salidas: `exempt_assets_value` (money)

### `Ip_extremadura` — `src/ip/2026/ip_extremadura.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`IpExtremaduraParameters`**

- entradas: `disability_percentage` (decimal)
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpExtremaduraRegionalGrossTax`**

- entradas: `liquidable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_gross_tax` (money)

**`IpExtremaduraRelief`**

- entradas: `ceuta_melilla_bonus` (money), `foreign_tax_deduction` (money), `net_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_bonus_amount` (money)

### `Ip_filing_obligation` — `src/ip/2026/ip_filing_obligation.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpFilingObligation`**

- entradas: `assets_and_rights_value` (money), `deductions_and_bonuses_amount` (money), `net_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `filing_obligation` (boolean), `tax_due` (money)

### `Ip_foreign_tax_and_ceuta_bonus` — `src/ip/2026/ip_foreign_tax_and_ceuta_bonus.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpCeutaMelillaBonus`**

- entradas: `ceuta_melilla_assets_value` (money), `gross_tax` (money), `shares_or_permanent_establishment_in_city` (boolean), `taxpayer_resides_in_city` (boolean), `total_computable_assets_value` (money)
- internos: —
- sub-scopes: —
- salidas: `asset_share` (decimal), `bonus_amount` (money)

**`IpForeignTaxDeduction`**

- entradas: `foreign_tax_paid` (money), `foreign_taxed_liquidable_base` (money), `gross_tax` (money), `international_treaty_provides_otherwise` (boolean), `liquidable_base` (money), `treaty_deduction_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `deduction_amount` (money), `effective_average_rate` (decimal)

### `Ip_galicia` — `src/ip/2026/ip_galicia.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`IpGaliciaCompanyExclusion`**

- entradas: `asset` (IpGaliciaCompanyOverlap)
- internos: —
- sub-scopes: —
- salidas: `excluded_agricultural` (money), `excluded_company` (money), `excluded_historic` (money)

**`IpGaliciaParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpGaliciaRegionalGrossTax`**

- entradas: `liquidable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_gross_tax` (money)

**`IpGaliciaRelief`**

- entradas: `agricultural_investment_value` (money), `ceuta_melilla_bonus` (money), `company_overlaps` (list of IpGaliciaCompanyOverlap), `foreign_tax_deduction` (money), `historic_building_value` (money), `historic_company_value` (money), `itsgf_quota_after_deductions` (money), `land_recovery_value` (money), `net_gross_tax` (money), `net_wealth` (money), `new_company_value` (money), `rural_land_value` (money)
- internos: `initial_deduction_amount` (money)
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `provisional_ip_tax_due` (money), `provisional_itsgf_tax_due` (money), `regional_bonus_amount` (money), `regional_deduction_amount` (money)

#### Estructuras

**`IpGaliciaCompanyOverlap`**

- datos: `agricultural_investment_value` (money), `claims_new_company_deduction` (boolean), `historic_company_value` (money), `new_company_value` (money)

### `Ip_gross_tax` — `src/ip/2026/ip_gross_tax.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpAccrual`**

- entradas: `tax_year` (integer)
- internos: —
- sub-scopes: —
- salidas: `accrual_date` (date)

**`IpGrossTax`**

- entradas: `liquidable_base` (money), `scale_brackets` (list of Fiscal_math.ScaleBracket)
- internos: —
- sub-scopes: `state_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `gross_tax` (money)

**`IpStateScale`**

- entradas: `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket), `taxes_under_real_obligation` (boolean), `taxpayer_is_non_resident_under_personal_obligation` (boolean)
- internos: —
- sub-scopes: —
- salidas: `regional_scale_applied` (boolean), `scale_brackets` (list of Fiscal_math.ScaleBracket)

### `Ip_illes_balears` — `src/ip/2026/ip_illes_balears.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`IpIllesBalearsParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpIllesBalearsRegionalGrossTax`**

- entradas: `liquidable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_gross_tax` (money)

**`IpIllesBalearsRelief`**

- entradas: `ceuta_melilla_bonus` (money), `cultural_assets_value` (money), `foreign_tax_deduction` (money), `net_gross_tax` (money), `net_wealth` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_bonus_amount` (money)

### `Ip_insurance_and_market_assets` — `src/ip/2026/ip_insurance_and_market_assets.catala_en.md`

Dependencias: —

#### Scopes

**`IpInsuranceAndAnnuitiesValue`**

- entradas: `annuity_capitalization_value` (money), `annuity_comes_from_life_insurance` (boolean), `mathematical_provision_value` (money), `policyholder_can_exercise_full_surrender` (boolean), `surrender_value` (money), `temporary_policy_only_death_or_disability` (boolean)
- internos: —
- sub-scopes: —
- salidas: `annuity_value` (money), `insurance_value` (money)

**`IpMarketValuedMovables`**

- entradas: `market_value` (money), `official_table_value` (money), `uses_official_used_vehicle_tables` (boolean)
- internos: —
- sub-scopes: —
- salidas: `movables_value` (money), `official_tables_applied` (boolean)

### `Ip_irpf_joint_limit` — `src/ip/2026/ip_irpf_joint_limit.catala_en.md`

Dependencias: —

#### Scopes

**`IpIrpfJointLimit`**

- entradas: `assets_not_producing_irpf_income_value` (money), `family_unit_ip_gross_tax` (list of money), `family_unit_ip_gross_tax_on_assets_not_producing_irpf_income` (money), `ip_gross_tax` (money), `ip_gross_tax_on_assets_not_producing_irpf_income` (money), `irpf_general_taxable_base` (money), `irpf_gross_tax` (money), `irpf_gross_tax_on_long_term_gains` (money), `irpf_savings_taxable_base` (money), `joint_filing_in_family_unit` (boolean), `long_term_gains_in_savings_base` (money)
- internos: `adjusted_bases_sum` (money), `adjusted_ip_gross_tax` (money), `adjusted_quotas` (money), `reduction_amount_decimal` (decimal)
- sub-scopes: —
- salidas: `excess_amount` (money), `limit_amount` (money), `net_gross_tax` (money), `quotas_considered` (money), `reduction_amount` (money), `reduction_share` (decimal)

### `Ip_la_rioja` — `src/ip/2026/ip_la_rioja.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`IpLaRiojaParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpLaRiojaRelief`**

- entradas: `ceuta_melilla_bonus` (money), `claims_difference_bonus` (boolean), `foreign_tax_deduction` (money), `itsgf_net_gross_tax` (money), `net_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_bonus_amount` (money)

### `Ip_liquidable_base` — `src/ip/2026/ip_liquidable_base.catala_en.md`

Dependencias: —

#### Scopes

**`IpExemptMinimum`**

- entradas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `taxes_under_real_obligation` (boolean)
- internos: —
- sub-scopes: —
- salidas: `exempt_minimum` (money), `statutory_minimum_applied` (boolean)

**`IpLiquidableBase`**

- entradas: `exempt_minimum` (money), `taxable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `liquidable_base` (money)

### `Ip_madrid` — `src/ip/2026/ip_madrid.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`IpMadridParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpMadridRelief`**

- entradas: `ceuta_melilla_bonus` (money), `claims_difference_bonus` (boolean), `foreign_tax_deduction` (money), `itsgf_net_gross_tax` (money), `net_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_bonus_amount` (money)

### `Ip_murcia` — `src/ip/2026/ip_murcia.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`IpMurciaParameters`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `regional_minimum_amount` (money), `regional_minimum_approved` (boolean), `regional_scale_approved` (boolean), `regional_scale_brackets` (list of Fiscal_math.ScaleBracket)

**`IpMurciaProjectContribution`**

- entradas: `accrual_date` (date), `contribution_date` (date), `project_contribution` (money)
- internos: —
- sub-scopes: —
- salidas: `eligible_project_contribution` (money)

**`IpMurciaRegionalGrossTax`**

- entradas: `liquidable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `regional_gross_tax` (money)

**`IpMurciaRelief`**

- entradas: `ceuta_melilla_bonus` (money), `claims_difference_bonus` (boolean), `foreign_tax_deduction` (money), `itsgf_net_gross_tax` (money), `net_gross_tax` (money), `project_contributions` (money)
- internos: —
- sub-scopes: —
- salidas: `deductions_and_bonuses_amount` (money), `regional_bonus_amount` (money), `regional_deduction_amount` (money)

### `Ip_primary_residence_exemption` — `src/ip/2026/ip_primary_residence_exemption.catala_en.md`

Dependencias: —

#### Scopes

**`IpPrimaryResidenceExemption`**

- entradas: `primary_residence_value` (money), `qualifies_as_primary_residence` (boolean)
- internos: —
- sub-scopes: —
- salidas: `exempt_value` (money), `taxable_value` (money)

### `Ip_real_estate_and_business_valuation` — `src/ip/2026/ip_real_estate_and_business_valuation.catala_en.md`

Dependencias: —

#### Scopes

**`IpBusinessAssetsValue`**

- entradas: `accounting_net_equity_value` (money), `business_real_estate_value` (money), `has_accounting_records` (boolean), `other_rules_value` (money), `real_estate_is_current_assets_of_developer` (boolean)
- internos: —
- sub-scopes: —
- salidas: `business_assets_value` (money)

**`IpRealEstateValue`**

- entradas: `acquisition_price_value` (money), `administrative_checked_value` (money), `cadastral_value` (money), `construction_investment_value` (money), `land_value` (money), `timeshare_acquisition_price` (money), `timeshare_gives_partial_ownership` (boolean), `under_construction` (boolean)
- internos: —
- sub-scopes: —
- salidas: `real_estate_value` (money)

### `Ip_rights_and_options` — `src/ip/2026/ip_rights_and_options.catala_en.md`

Dependencias: —

#### Scopes

**`IpRightsAndOptionsValue`**

- entradas: `nude_property_value_per_itp` (money), `option_value_per_itp` (money), `underlying_asset_value` (money), `usufruct_value_per_itp` (money)
- internos: —
- sub-scopes: —
- salidas: `options_value` (money), `rights_value` (money)

### `Ip_shares_valuation` — `src/ip/2026/ip_shares_valuation.catala_en.md`

Dependencias: —

#### Scopes

**`IpListedSharesValue`**

- entradas: `fourth_quarter_average_market_price` (money), `new_shares_not_yet_listed` (boolean), `old_shares_last_trade_price` (money), `part_pending_payment_value` (money)
- internos: —
- sub-scopes: —
- salidas: `listed_shares_value` (money), `pending_payment_debt_value` (money)

**`IpUnlistedSharesValue`**

- entradas: `balance_audited_with_favourable_report` (boolean), `entity_is_collective_investment_institution` (boolean), `entity_is_cooperative` (boolean), `liquidation_value_at_accrual` (money), `nominal_value` (money), `paid_in_cooperative_contributions_value` (money), `theoretical_value_last_balance` (money), `three_year_average_profit` (money), `unpaid_losses_value` (money)
- internos: —
- sub-scopes: —
- salidas: `capitalized_value` (money), `unlisted_shares_value` (money)

### `Ip_taxable_base` — `src/ip/2026/ip_taxable_base.catala_en.md`

Dependencias: —

#### Scopes

**`IpDeductibleDebts`**

- entradas: `debt_duly_justified` (boolean), `debt_funds_exempt_assets` (boolean), `debt_nominal_value` (money), `exempt_asset_value` (money), `guaranteed_amount_value` (money), `guarantor_obliged_to_pay` (boolean), `mortgage_secures_deferred_price` (boolean), `total_asset_value` (money)
- internos: —
- sub-scopes: —
- salidas: `deductible_debts_value` (money), `deferred_price_or_secured_debt_is_justified` (boolean), `exempt_asset_debt_proportion` (decimal)

**`IpNetTaxableBase`**

- entradas: `assets_and_rights_value` (money), `charges_and_debts_excluded_under_real_obligation_value` (money), `real_charges_value` (money), `taxes_under_real_obligation` (boolean)
- internos: —
- sub-scopes: —
- salidas: `charges_and_debts_value` (money), `net_wealth` (money)

### `Ip_taxable_event` — `src/ip/2026/ip_taxable_event.catala_en.md`

Dependencias: —

#### Scopes

**`IpTaxableEvent`**

- entradas: `net_wealth` (money), `prior_accrual_assets_value` (money), `subject_is_natural_person` (boolean), `transmission_or_loss_proven` (boolean)
- internos: `assets_to_presume` (money), `continuity_presumed` (boolean)
- sub-scopes: —
- salidas: `presumed_assets_value` (money), `presumption_of_continuity` (boolean), `subject_to_ip` (boolean), `taxable_net_wealth` (money)

### `Ip_taxpayer` — `src/ip/2026/ip_taxpayer.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IpTaxpayerObligation`**

- entradas: `holds_assets_situated_in_spain` (boolean), `is_state_representative_abroad` (boolean), `opt_to_keep_personal_obligation` (boolean), `residence_territory` (Fiscal_types.ResidenceTerritory), `shares_spanish_real_estate_ratio` (decimal)
- internos: —
- sub-scopes: —
- salidas: `obligation_type` (IpObligationType), `shares_located_in_spain` (boolean), `taxes_worldwide_wealth` (boolean)

#### Enumeraciones

**`IpObligationType`**

- variantes: `Personal`, `Real`, `NoObligation`

### `Itsgf_gross_tax` — `src/ip/2026/itsgf_gross_tax.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`ItsgfAccrual`**

- entradas: `tax_year` (integer)
- internos: —
- sub-scopes: —
- salidas: `accrual_date` (date)

**`ItsgfGrossTax`**

- entradas: `liquidable_base` (money), `scale_brackets` (list of Fiscal_math.ScaleBracket)
- internos: —
- sub-scopes: —
- salidas: `gross_tax` (money)

**`ItsgfLiquidableBase`**

- entradas: `taxable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `liquidable_base` (money)

**`ItsgfStateScale`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `scale_brackets` (list of Fiscal_math.ScaleBracket)

### `Itsgf_joint_limit` — `src/ip/2026/itsgf_joint_limit.catala_en.md`

Dependencias: —

#### Scopes

**`ItsgfCeutaMelillaBonus`**

- entradas: `ceuta_melilla_assets_value` (money), `gross_tax` (money), `total_computable_assets_value` (money)
- internos: —
- sub-scopes: —
- salidas: `asset_share` (decimal), `bonus_amount` (money)

**`ItsgfForeignTaxDeduction`**

- entradas: `foreign_tax_paid` (money), `foreign_taxed_liquidable_base` (money), `gross_tax` (money), `liquidable_base` (money)
- internos: —
- sub-scopes: —
- salidas: `deduction_amount` (money), `effective_average_rate` (decimal)

**`ItsgfJointLimit`**

- entradas: `family_unit_ip_gross_tax` (list of money), `family_unit_ip_gross_tax_on_assets_not_producing_irpf_income` (money), `family_unit_itsgf_gross_tax` (list of money), `family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income` (money), `ip_gross_tax` (money), `ip_gross_tax_on_assets_not_producing_irpf_income` (money), `irpf_general_taxable_base` (money), `irpf_gross_tax` (money), `irpf_gross_tax_on_long_term_gains` (money), `irpf_savings_taxable_base` (money), `itsgf_gross_tax` (money), `itsgf_gross_tax_on_assets_not_producing_irpf_income` (money), `joint_filing_in_family_unit` (boolean), `long_term_gains_in_savings_base` (money)
- internos: `adjusted_bases_sum` (money), `adjusted_itsgf_gross_tax` (money), `family_reduction_amount_decimal` (decimal), `reduction_amount_decimal` (decimal)
- sub-scopes: —
- salidas: `excess_amount` (money), `limit_amount` (money), `net_gross_tax` (money), `reduction_amount` (money)

### `Itsgf_tax_due` — `src/ip/2026/itsgf_tax_due.catala_en.md`

Dependencias: —

#### Scopes

**`ItsgfFilingObligation`**

- entradas: `ip_revenue_ceded_to_community` (boolean), `tax_due` (money)
- internos: —
- sub-scopes: —
- salidas: `exempt_from_filing` (boolean), `filing_obligation` (boolean)

**`ItsgfTaxDue`**

- entradas: `ceuta_melilla_bonus` (money), `foreign_tax_deduction` (money), `ip_tax_actually_paid` (money), `net_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `ip_quota_deductible` (money), `quota_after_deductions` (money), `tax_due` (money)

### `Itsgf_taxable_base` — `src/ip/2026/itsgf_taxable_base.catala_en.md`

Dependencias: —

#### Scopes

**`ItsgfNetTaxableBase`**

- entradas: `assets_and_rights_value` (money), `attributed_share` (decimal), `deductible_debts_value` (money), `real_charges_value` (money)
- internos: —
- sub-scopes: —
- salidas: `net_wealth` (money), `taxable_base` (money)

### `Itsgf_taxable_event` — `src/ip/2026/itsgf_taxable_event.catala_en.md`

Dependencias: `Ip_taxpayer`

#### Scopes

**`ItsgfExemptAssets`**

- entradas: `ip_exempt_assets_value` (money)
- internos: —
- sub-scopes: —
- salidas: `exempt_assets_value` (money)

**`ItsgfTaxableEvent`**

- entradas: `ip_obligation_type` (Ip_taxpayer.IpObligationType), `net_wealth` (money), `prior_accrual_assets_value` (money), `subject_is_natural_person` (boolean), `transmission_or_loss_proven` (boolean)
- internos: `assets_to_presume` (money), `continuity_presumed` (boolean)
- sub-scopes: —
- salidas: `meets_wealth_threshold` (boolean), `presumed_assets_value` (money), `subject_to_itsgf` (boolean), `taxable_net_wealth` (money)

### `Isd_donation_reductions` — `src/isd/2026/isd_donation_reductions.catala_en.md`

Dependencias: —

#### Scopes

**`IsdDonationTaxableBaseReductions`**

- entradas: `regional_reductions` (list of IsdDonationReduction), `regional_reductions_regulated` (boolean), `regional_regulation_applicable` (boolean), `state_reductions` (list of IsdDonationReduction), `taxable_base_before_reductions` (money)
- internos: `regional_reductions_applied` (money), `replaced_state_reductions_total` (money), `state_reductions_applied` (money), `state_reductions_total` (money)
- sub-scopes: —
- salidas: `regional_reductions_apply` (boolean), `taxable_base` (money), `taxable_base_after_state_reductions` (money)

**`IsdFamilyBusinessDonationReduction`**

- entradas: `assets_covered_by_wealth_tax_business_exemption` (boolean), `donated_business_acquisition_value` (money), `donee_keeps_assets_and_wealth_tax_exemption` (boolean), `donee_relationship_within_allowed_degrees` (boolean), `donor_ceased_director_functions_and_remuneration` (boolean), `donor_completed_age` (integer), `donor_permanent_absolute_or_greater_disability` (boolean)
- internos: `conditions_met` (boolean)
- sub-scopes: —
- salidas: `family_business_reduction` (money), `family_business_reduction_applies` (boolean)

**`IsdHistoricalHeritageDonationReduction`**

- entradas: `assets_covered_by_historical_heritage_protection` (boolean), `donated_cultural_assets_value` (money), `donee_keeps_assets_and_wealth_tax_exemption` (boolean), `donee_relationship_within_allowed_degrees` (boolean), `donor_completed_age` (integer), `donor_permanent_absolute_or_greater_disability` (boolean)
- internos: —
- sub-scopes: —
- salidas: `historical_heritage_reduction` (money), `historical_heritage_reduction_applies` (boolean)

#### Estructuras

**`IsdDonationReduction`**

- datos: `reduction_amount` (money), `reduction_origin` (IsdReductionOrigin), `replaced_state_reduction_amount` (optional of money)

#### Enumeraciones

**`IsdReductionOrigin`**

- variantes: `State`, `RegionalOwn`, `RegionalImprovementOfStateReduction`

### `Isd_donation_taxable_base` — `src/isd/2026/isd_donation_taxable_base.catala_en.md`

Dependencias: —

#### Scopes

**`IsdDonationAssetValue`**

- entradas: `assets_are_real_estate` (boolean), `cadastral_reference_value` (optional of money), `declared_value` (optional of money), `market_value` (money)
- internos: `reference_value_certifiable` (boolean)
- sub-scopes: —
- salidas: `asset_value` (money)

**`IsdDonationDeductibleAmounts`**

- entradas: `charges_amount` (money), `charges_meet_article_12_requirements` (boolean), `debts_amount` (money), `debts_secured_by_real_rights_on_donated_assets` (boolean), `donee_feasibly_assumed_debt_payment` (boolean)
- internos: —
- sub-scopes: —
- salidas: `deductible_charges` (money), `deductible_debts` (money), `non_deductible_debt_amount` (money)

**`IsdDonationTaxableBase`**

- entradas: `asset_value` (money), `deductible_charges` (money), `deductible_debts` (money)
- internos: `net_value` (money)
- sub-scopes: —
- salidas: `taxable_base` (money)

### `Isd_donation_taxpayer` — `src/isd/2026/isd_donation_taxpayer.catala_en.md`

Dependencias: —

#### Scopes

**`IsdDonationTaxpayer`**

- entradas: `minor_had_sufficient_prior_means_and_applied_them` (boolean), `onerous_acquisition_by_ascendant_as_minor_representative` (boolean), `presumption_communicated_before_liquidation` (boolean), `recipient_is_physical_person` (boolean), `related_party_wealth_increase_within_prescription` (boolean), `transferred_assets_and_rights_value` (money), `wealth_decrease_recorded_by_administration` (boolean)
- internos: `article_4_1_presumption_applies` (boolean), `article_4_2_presumption_applies` (boolean)
- sub-scopes: —
- salidas: `obligation_to_pay_tax` (boolean), `presumed_taxable_base` (optional of money), `presumption_duly_communicated` (boolean), `presumption_of_lucrative_transmission` (boolean), `taxpayer_kind` (IsdDonationTaxpayerKind)

#### Enumeraciones

**`IsdDonationTaxpayerKind`**

- variantes: `DoneeOrFavouredParty`, `MinorDescendantUnderArticle4Two`, `LegalEntityNotSubjectArticle3Two`

### `Isd_inheritance_reductions` — `src/isd/2026/isd_inheritance_reductions.catala_en.md`

Dependencias: `Fiscal_types`, `Isd_state_tariff_and_tax`

#### Scopes

**`IsdInheritanceReductions`**

- entradas: `business_relative_eligible` (boolean), `business_retention_met` (boolean), `cohabitation_years` (integer), `collateral_relative` (boolean), `completed_age` (integer), `eligible_life_insurance` (money), `exceptional_life_insurance` (money), `exempt_business_value` (money), `habitual_home_value` (money), `home_direct_relative_or_spouse` (boolean), `home_retention_met` (boolean), `relationship_group` (Isd_state_tariff_and_tax.IsdRelationshipGroup), `taxable_base` (money), `taxpayer_disability_level` (Fiscal_types.DisabilityLevel), `transitional_insurance_relief_applies` (boolean)
- internos: `business_reduction_exact` (decimal), `home_reduction_exact` (decimal)
- sub-scopes: —
- salidas: `disability_reduction` (money), `family_business_reduction` (money), `habitual_home_reduction` (money), `life_insurance_reduction` (money), `relationship_reduction` (money), `taxable_base_after_state_reductions` (money)

### `Isd_inheritance_taxable_base` — `src/isd/2026/isd_inheritance_taxable_base.catala_en.md`

Dependencias: —

#### Scopes

**`IsdInheritanceTaxableBase`**

- entradas: `accumulated_life_insurance` (money), `common_additions` (money), `declared_household_effects` (optional of money), `deductible_charges` (money), `deductible_debts` (money), `deductible_expenses` (money), `gross_estate` (money), `household_effects_basis` (money), `individual_additions` (money), `inheritance_share` (decimal), `proven_household_effects` (optional of money), `proven_spouse_allocation` (optional of money), `surviving_spouse_home_cadastral_value` (optional of money)
- internos: `net_effects` (decimal), `net_estate_exact` (decimal), `presumed_effects` (decimal)
- sub-scopes: —
- salidas: `household_effects` (money), `net_estate` (money), `taxable_base` (money)

### `Isd_state_tariff_and_tax` — `src/isd/2026/isd_state_tariff_and_tax.catala_en.md`

Dependencias: `Fiscal_math`

#### Scopes

**`IsdMultiplierCoefficient`**

- entradas: `gross_tax` (money), `preexisting_wealth` (money), `regional_coefficients_approved` (boolean), `regional_regulation_applicable` (boolean), `relationship_group` (IsdRelationshipGroup)
- internos: `applicable_coefficient` (decimal), `coefficient_scale_applies` (boolean), `excess_amount` (money), `multiplier_difference` (money), `preexisting_wealth_difference` (money), `preexisting_wealth_tier_ceiling` (money), `previous_coefficient` (decimal)
- sub-scopes: —
- salidas: `excess_reduction` (money), `multiplier_coefficient` (decimal), `tax_liability` (money), `tax_with_multiplier` (money)

**`IsdStateTariff`**

- entradas: `real_estate_located_abroad` (boolean), `real_obligation_to_contribute` (boolean), `regional_regulation_applicable` (boolean), `regional_scale_approved` (boolean), `taxable_base` (money), `taxpayer_or_donor_not_resident` (boolean)
- internos: `state_tariff_applies` (boolean)
- sub-scopes: `scale_scope` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `gross_tax` (money), `state_scale` (list of Fiscal_math.ScaleBracket)

#### Enumeraciones

**`IsdRelationshipGroup`**

- variantes: `GroupI`, `GroupII`, `GroupIII`, `GroupIV`

### `Isd_transfer_and_taxable_event` — `src/isd/2026/isd_transfer_and_taxable_event.catala_en.md`

Dependencias: —

#### Scopes

**`IsdDonationTaxableEvent`**

- entradas: `recipient_is_legal_person` (boolean), `transfer_nature` (IsdTransferNature)
- internos: —
- sub-scopes: —
- salidas: `subject_to_corporate_income_tax` (boolean), `subject_to_inheritance_and_gift_tax` (boolean)

**`IsdTransferClassification`**

- entradas: `assets_covered_by_article_20_6` (boolean), `donee_acceptance_proven` (boolean), `donee_bears_charge_below_value` (boolean), `liberality_proven` (boolean), `merit_or_service_rendered_to_donor` (boolean), `onerous_consideration_paid` (boolean), `service_constitutes_payable_debt` (boolean), `title_is_succession_or_life_insurance` (boolean)
- internos: `article_618_donation` (boolean), `article_619_donation` (boolean)
- sub-scopes: —
- salidas: `donee_income_subject_to_personal_income_tax` (boolean), `donor_capital_gain_subject_to_personal_income_tax` (boolean), `subject_to_inheritance_and_gift_tax` (boolean), `transfer_nature` (IsdTransferNature)

#### Enumeraciones

**`IsdTransferNature`**

- variantes: `LucrativeInterVivos`, `RemuneratoryInterVivos`, `OtherGratuitousInterVivos`, `PayableServicePayment`, `OnerousTransmission`, `SuccessionOrLifeInsurance`

### `Itpajd_notarial_and_corporate_duties` — `src/itpajd/2026/itpajd_notarial_and_corporate_duties.catala_en.md`

Dependencias: —

#### Scopes

**`ItpajdCorporateDuty`**

- entradas: `contribution_base` (money), `corporate_transaction` (ItpajdCorporateTransaction), `delivered_assets_value` (money)
- internos: —
- sub-scopes: —
- salidas: `corporate_duty` (money), `corporate_exemption_applies` (boolean), `corporate_taxable_base` (money), `subject_to_corporate_duty` (boolean)

**`ItpajdNotarialDuty`**

- entradas: `agreed_novation_with_eligible_lender` (boolean), `annual_interest_amount` (money), `certified_exempt_secured_amount` (optional of money), `declared_value` (money), `first_housing_transfer` (boolean), `housing_price` (money), `interest_or_term_only` (boolean), `loan_exclusively_for_protected_home` (boolean), `loan_principal` (money), `maximum_housing_price` (money), `mortgage_cancellation` (boolean), `mortgage_loan` (boolean), `mortgage_loan_creation` (boolean), `notarial_document` (ItpajdNotarialDocument), `protected_housing_qualified` (boolean), `real_estate_value_floor` (optional of money), `regional_rate` (optional of decimal), `registrable_act` (boolean), `secured_amount` (optional of money), `stamped_units` (integer), `subject_to_corporate_duty` (boolean), `subject_to_inheritance_and_gift_tax` (boolean), `subject_to_tpo` (boolean), `uses_double_sheets` (boolean), `valuable_object` (boolean)
- internos: —
- sub-scopes: —
- salidas: `applicable_rate` (decimal), `exempt_variable_base` (money), `fixed_duty` (money), `lender_is_taxpayer` (boolean), `notarial_duty` (money), `subject_to_variable_duty` (boolean), `variable_duty` (money), `variable_duty_exempt` (boolean), `variable_taxable_base` (money)

#### Enumeraciones

**`ItpajdCorporateTransaction`**

- variantes: `OutsideCorporateDuty`, `Incorporation`, `CapitalIncrease`, `CapitalReduction`, `Dissolution`

**`ItpajdNotarialDocument`**

- variantes: `NoNotarialDocument`, `OriginalInstrument`, `FirstCertifiedCopy`, `LaterCertifiedCopy`, `SimpleCopy`, `NotarialTestimony`

### `Itpajd_onerous_transfer` — `src/itpajd/2026/itpajd_onerous_transfer.catala_en.md`

Dependencias: —

#### Scopes

**`ItpajdOnerousTransfer`**

- entradas: `agreed_price` (money), `assets_are_real_estate` (boolean), `cadastral_reference_value` (optional of money), `declared_value` (optional of money), `deductible_charges` (money), `effective_vat_exemption` (boolean), `market_value` (money), `non_taxable_business_transfer` (boolean), `onerous_inter_vivos_transfer` (boolean), `regional_rate` (optional of decimal), `subject_to_vat` (boolean), `tpo_exemption_applies` (boolean), `transfer_in_business_activity` (boolean)
- internos: —
- sub-scopes: —
- salidas: `applicable_rate` (decimal), `asset_value` (money), `subject_to_tpo` (boolean), `tax_liability` (money), `taxable_base` (money)

### `Iva_agriculture_compensation` — `src/iva/2026/iva_agriculture_compensation.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaAgricultureCompensation`**

- entradas: `compensation_right_has_arisen` (boolean), `indirect_taxes_included_in_the_price` (money), `market_value_of_the_products_or_services` (money), `operation_class` (IvaAgricultureCompensationClass), `operation_without_monetary_consideration` (boolean), `sale_price_of_the_products_or_services` (money), `separately_charged_accessory_expenses` (money)
- internos: `compensation_percentage` (decimal)
- sub-scopes: —
- salidas: `compensation_amount` (money)

**`IvaAgricultureCompensationRefund`**

- entradas: `acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime` (boolean), `compensation_paid` (money), `operation_is_an_export_or_a_dispatch_to_another_member_state` (boolean), `payer_is_under_the_retail_surcharge_regime` (boolean), `services_rendered_to_recipients_established_outside_the_application_territory` (boolean)
- internos: —
- sub-scopes: —
- salidas: `deductible_compensation` (money), `deduction_excluded` (boolean), `refund_obligor` (IvaAgricultureCompensationRefundObligor)

#### Enumeraciones

**`IvaAgricultureCompensationClass`**

- variantes: `AgriculturalOrForestryProductsAndAccessoryServices`, `LivestockOrFishingProductsAndAccessoryServices`

**`IvaAgricultureCompensationRefundObligor`**

- variantes: `PublicTreasury`, `AcquirerOrRecipient`

### `Iva_agriculture_scope` — `src/iva/2026/iva_agriculture_scope.catala_en.md`

Dependencias: —

#### Scopes

**`IvaAgricultureApplicability`**

- entradas: `activity_started_in_the_prior_year` (boolean), `holds_an_agricultural_forestry_livestock_or_fishing_exploitation` (boolean), `integrated_livestock_farming` (boolean), `is_cooperative_or_agrarian_transformation_company` (boolean), `is_merchant_company` (boolean), `leases_out_or_assigns_the_exploitation` (boolean), `previously_excluded_for_exceeding_volume_limits` (boolean), `prior_year_acquisitions_and_imports` (money), `prior_year_operations_volume` (money), `prior_year_other_operations_volume` (money), `regulation_operations_volume_limit` (money), `renounced_the_agriculture_regime` (boolean), `renounced_the_objective_estimate_regime` (boolean), `renounced_the_simplified_regime` (boolean), `volume_limits_exceeded_in_successive_years` (boolean)
- internos: `acquisitions_and_imports_limit` (money)
- sub-scopes: —
- salidas: `applicable` (boolean), `excluded` (boolean), `exclusion_causes` (list of IvaAgricultureExclusionCause), `reentry_after_limits_not_exceeded` (boolean)

**`IvaAgricultureObjectiveScope`**

- entradas: `activity_class` (optional of IvaAgricultureNonEligibleActivity), `obtains_natural_products_directly_from_crops_exploitations_or_catches` (boolean), `prior_year_accessory_services_amount` (money), `prior_year_main_operations_volume` (money), `products_marketed_continuously_in_fixed_establishments_outside_the_exploitation` (boolean), `products_marketed_in_establishments_where_other_activities_are_performed` (boolean), `products_marketed_mixed_with_goods_acquired_from_third_parties` (boolean), `products_used_for_transformation_elaboration_or_manufacture` (boolean), `services_are_accessory_to_the_exploitation` (boolean), `services_contribute_to_the_recipient_production` (boolean), `services_rendered_with_the_ordinary_means_of_the_exploitation` (boolean)
- internos: —
- sub-scopes: —
- salidas: `accessory_services_included` (boolean), `activity_included_in_the_regime` (boolean), `products_excluded_from_the_regime` (boolean)

#### Enumeraciones

**`IvaAgricultureExclusionCause`**

- variantes: `HoldingLeasedOutOrAssigned`, `IntegratedLivestockFarming`, `MerchantCompany`, `CooperativeOrAgrarianTransformationCompany`, `OperationsVolumeExceeded`, `OtherOperationsVolumeExceeded`, `AcquisitionsAndImportsVolumeExceeded`, `ObjectiveEstimateRegimeRenounced`, `SimplifiedRegimeRenounced`

**`IvaAgricultureNonEligibleActivity`**

- variantes: `RecreationalHuntingExploitation`, `MaritimeFishing`, `IndependentLivestockFarming`, `ServicesOtherThanAccessoryServices`

### `Iva_base_modification` — `src/iva/2026/iva_base_modification.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaBaseModificationExclusion`**

- entradas: `accrual_date` (date), `credit_between_linked_parties` (boolean), `credit_guaranteed_or_insured_by_entity` (boolean), `credit_has_real_guarantee` (boolean), `credit_owed_or_guaranteed_by_public_entity` (boolean), `guaranteed_or_insured_amount` (money), `insolvency_order_date` (date), `modification_under_article_80_four` (boolean), `real_guaranteed_amount` (money), `recipient_established_in_application_territory_or_canaries_ceuta_melilla` (boolean), `taxable_base_before_modification` (money)
- internos: `prohibition_applies` (boolean)
- sub-scopes: —
- salidas: `base_modification_is_prohibited` (boolean), `modifiable_amount` (money)

**`IvaBaseReduction`**

- entradas: `operation_void_amount` (money), `post_operation_discounts_amount` (money), `price_altered_amount` (money), `returned_reusable_packaging_amount` (money), `taxable_base_before_reduction` (money)
- internos: `total_reduction` (money)
- sub-scopes: —
- salidas: `modified_taxable_base` (money)

**`IvaInsolvencyBaseReduction`**

- entradas: `accrual_date` (date), `insolvency_conclusion_ground` (IvaInsolvencyConclusionGround), `insolvency_debtor_report_deadline_end_date` (date), `insolvency_order_date` (date), `reduction_request_date` (date), `taxable_base_before_reduction` (money), `taxpayer_elects_reduction` (boolean), `unpaid_repercutied_vat_amount` (money), `unpaid_taxable_base_amount` (money)
- internos: `reduction_deadline` (date), `two_month_period_end` (date)
- sub-scopes: —
- salidas: `modified_taxable_base` (money), `reduction_applies` (boolean), `reinstatement_required` (boolean)

**`IvaProvisionalTaxableBase`**

- entradas: `final_amount` (optional of money), `provisional_amount_determined_on_founded_criteria` (money)
- internos: —
- sub-scopes: —
- salidas: `taxable_base` (money), `taxable_base_is_provisional` (boolean)

**`IvaTreasuryCreditOnModification`**

- entradas: `recipient_applied_deduction_amount` (money), `repercutied_vat_amount` (money)
- internos: `non_deductible_quota_amount` (money)
- sub-scopes: —
- salidas: `recipient_is_also_debtor` (boolean), `treasury_credit_amount` (money)

**`IvaUncollectibleCreditReduction`**

- entradas: `accrual_date` (date), `annual_volume_of_operations_previous_year` (money), `cash_basis_accrual_date` (date), `cash_basis_regime_applies` (boolean), `collection_claimed_judicially_notarially_or_by_other_means` (boolean), `credit_owed_by_public_entity` (boolean), `credit_recorded_in_required_ledgers` (boolean), `last_or_only_instalment_due_date` (date), `operation_is_deferred_price_with_period_over_one_year` (boolean), `public_entity_certificate_provided` (boolean), `recipient_is_business_or_professional` (boolean), `reduction_request_date` (date), `repercutied_vat_amount` (money), `taxable_base_before_reduction` (money), `taxable_base_of_operation_without_vat` (money), `total_credit_amount` (money), `uncollectible_term` (IvaUncollectibleCreditTerm), `unpaid_credit_amount` (money)
- internos: `modification_deadline` (date), `six_month_term_available` (boolean), `term_end_date` (date), `term_start_date` (date), `uncollectibility_conditions_met` (boolean), `uncollectible_share` (decimal)
- sub-scopes: —
- salidas: `modified_taxable_base` (money), `reduction_applies` (boolean), `reduction_deadline` (date), `uncollectible_credit_amount` (money)

#### Enumeraciones

**`IvaInsolvencyConclusionGround`**

- variantes: `Article176OneFirst`, `Article176OneFourth`, `Article176OneFifth`, `OtherGround`

**`IvaUncollectibleCreditTerm`**

- variantes: `SixMonths`, `OneYear`

### `Iva_base_special_rules` — `src/iva/2026/iva_base_special_rules.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaCommissionBase`**

- entradas: `commission_amount` (money), `commission_operation_class` (IvaCommissionOperationClass), `consideration_agreed_by_commission_agent` (money)
- internos: —
- sub-scopes: —
- salidas: `taxable_base` (money)

**`IvaForeignCurrencyBase`**

- entradas: `bank_of_spain_selling_rate_at_accrual` (decimal), `consideration_in_foreign_currency` (money)
- internos: —
- sub-scopes: —
- salidas: `taxable_base` (money)

**`IvaInvestmentGoldSuppliedBase`**

- entradas: `consideration_amount` (money), `investment_gold_market_value_at_accrual` (money), `operation_uses_investment_gold_supplied_by_recipient` (boolean), `recipient_gold_acquisition_was_exempt` (boolean)
- internos: —
- sub-scopes: —
- salidas: `taxable_base` (money)

**`IvaLinkedPartyBase`**

- entradas: `normal_market_value` (money), `operation_generates_right_to_deduction` (boolean), `parties_are_linked` (boolean), `recipient_has_total_deduction_right` (boolean), `stipulated_consideration` (money), `taxpayer_applies_prorrata` (boolean)
- internos: `stipulated_above_market_value` (boolean), `stipulated_below_market_value` (boolean), `valuation_rule_condition_met` (boolean)
- sub-scopes: —
- salidas: `market_value_rule_applies` (boolean), `taxable_base` (money)

**`IvaMixedOperationSplit`**

- entradas: `goods_market_value` (money), `is_accessory_prestation_of_a_principal_operation` (boolean), `services_market_value` (money), `single_price_amount` (money)
- internos: `goods_share` (decimal), `market_value_total` (money), `services_share` (decimal)
- sub-scopes: —
- salidas: `goods_taxable_base` (money), `services_taxable_base` (money), `split_applies` (boolean)

**`IvaNonMonetaryConsideration`**

- entradas: `agreed_amount_in_money` (money), `agreed_amount_is_accredited` (boolean), `monetary_part_amount` (money), `value_by_self_consumption_rules` (money)
- internos: `partial_monetary_total` (money)
- sub-scopes: —
- salidas: `taxable_base` (money)

**`IvaSelfConsumptionBase`**

- entradas: `acquisition_base_amount` (money), `assigned_assets_depreciation_amount` (money), `cost_of_goods_and_services_used` (money), `personnel_expenses_amount` (money), `self_consumption_class` (IvaSelfConsumptionClass), `service_provision_cost` (money), `value_at_delivery` (money)
- internos: `transformation_cost` (money)
- sub-scopes: —
- salidas: `taxable_base` (money)

#### Enumeraciones

**`IvaCommissionOperationClass`**

- variantes: `GoodsFromPrincipalToCommissionAgent`, `GoodsFromCommissionAgentToPrincipal`, `ServiceRenderedForThirdParty`, `ServiceAcquiredForThirdParty`

**`IvaSelfConsumptionClass`**

- variantes: `GoodsDeliveredInTheSameStateAsAcquired`, `GoodsTransformedByTheTaxpayer`, `GoodsWhoseValueHasAltered`, `Services`

### `Iva_cash_basis_accrual` — `src/iva/2026/iva_cash_basis_accrual.catala_en.md`

Dependencias: —

#### Scopes

**`IvaCashBasisAccrual`**

- entradas: `collected_amount` (money), `collection_date` (optional of date), `operation_date` (date), `total_operation_amount` (money), `vat_rate_of_the_operation` (decimal)
- internos: `deferred_accrual_deadline` (date)
- sub-scopes: —
- salidas: `vat_accrual_date` (date), `vat_accrued_in_the_period` (money)

**`IvaCashBasisDeduction`**

- entradas: `deduction_exercised_on` (date), `deduction_right_arose_on` (date), `input_vat_amount` (money), `operation_date` (date), `paid_amount` (money), `payment_date` (optional of date)
- internos: `deferred_deduction_deadline` (date)
- sub-scopes: —
- salidas: `deductible_vat_in_the_period` (money), `deduction_right_date` (date), `deduction_right_lapsed` (boolean)

**`IvaCashBasisInsolvency`**

- entradas: `deduction_right_arose_on` (date), `insolvency_order_date` (date), `pending_accrued_vat_amount` (money), `pending_input_vat_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `deductible_vat_on_the_insolvency_order_date` (money), `deduction_right_lapsed_before_the_insolvency` (boolean), `vat_accrued_on_the_insolvency_order_date` (money)

**`IvaCashBasisRecipientDeduction`**

- entradas: `input_vat_amount` (money), `operation_date` (date), `paid_amount` (money), `payment_date` (optional of date), `recipient_is_under_the_cash_basis_regime` (boolean)
- internos: `deferred_deduction_deadline` (date)
- sub-scopes: —
- salidas: `deductible_vat_in_the_period` (money), `deduction_right_date` (date)

### `Iva_cash_basis_scope` — `src/iva/2026/iva_cash_basis_scope.catala_en.md`

Dependencias: —

#### Scopes

**`IvaCashBasisApplicability`**

- entradas: `activity_not_started_before_the_current_year` (boolean), `activity_started_in_the_prior_year` (boolean), `cash_collections_from_the_same_recipient` (money), `opted_for_the_regime` (boolean), `prior_year_operations_volume` (money), `renounced_the_regime` (boolean)
- internos: `cash_collections_limit` (money), `operations_volume_limit` (money), `renunciation_minimum_years` (integer)
- sub-scopes: —
- salidas: `applicable` (boolean), `exclusion_causes` (list of IvaCashBasisExclusionCause)

**`IvaCashBasisObjectiveScope`**

- entradas: `operation_exclusion` (optional of IvaCashBasisOperationExclusion), `operation_performed_in_the_application_territory` (boolean)
- internos: —
- sub-scopes: —
- salidas: `operation_covered_by_the_regime` (boolean)

#### Enumeraciones

**`IvaCashBasisExclusionCause`**

- variantes: `PriorYearOperationsVolumeExceeded`, `CashCollectionsFromTheSameRecipientExceeded`, `NoOptionForTheRegime`

**`IvaCashBasisOperationExclusion`**

- variantes: `OperationUnderAnotherSpecialRegime`, `ExemptDeliveryOfGoodsUnderArticles21To25`, `IntraCommunityAcquisition`, `OperationWhereTheRecipientIsTheTaxablePerson`, `ImportationOrOperationAssimilatedToAnImportation`, `OperationUnderArticle9OneOrArticle12`

### `Iva_deduction_exercise` — `src/iva/2026/iva_deduction_exercise.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaDeductionExerciseDeadline`**

- entradas: `deduction_exercise_date` (date), `deduction_right_accrual_date` (date), `dispute_final_resolution_date` (optional of date), `insolvency_declared` (boolean), `insolvency_period_end_date` (date)
- internos: `four_year_period_end` (date), `insolvency_four_year_period_end` (date)
- sub-scopes: —
- salidas: `deduction_exercise_deadline` (date), `deduction_period_rectification_available` (boolean), `deduction_right_has_lapsed` (boolean)

**`IvaDestinationRectification`**

- entradas: `destruction_or_loss_not_attributable_to_taxpayer` (boolean), `intended_destination_changed` (boolean)
- internos: —
- sub-scopes: —
- salidas: `rectification_required` (boolean)

**`IvaExcessCompensation`**

- entradas: `compensated_amount` (money), `compensation_claim_date` (date), `excess_amount` (money), `origin_period_filing_date` (date), `taxpayer_opts_for_refund` (boolean)
- internos: `four_year_period_end` (date)
- sub-scopes: —
- salidas: `compensation_applies` (boolean), `compensation_available` (boolean), `compensation_deadline` (date), `pending_excess_after_compensation` (money)

**`IvaSupportedQuotaTiming`**

- entradas: `accrual_rule_under_article_98_four` (boolean), `deduction_right_accrual_date` (date), `invoice_receipt_date` (date), `operation_accrual_date` (date)
- internos: —
- sub-scopes: —
- salidas: `quota_supported_date` (date)

### `Iva_deduction_limits` — `src/iva/2026/iva_deduction_limits.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaAffectationDeduction`**

- entradas: `economic_and_socio_cultural_services_for_staff` (boolean), `free_lodging_for_surveillance_and_security_staff` (boolean), `goods_affected_directly_and_exclusively` (boolean), `non_affectation_class` (optional of IvaNonAffectationClass)
- internos: —
- sub-scopes: —
- salidas: `deductible_share` (decimal)

**`IvaInvestmentGoodsAffectationDeduction`**

- entradas: `expected_business_use_share` (decimal), `proven_effective_business_use_share` (optional of decimal), `vehicle_class` (IvaVehicleClass), `vehicle_in_full_attribution_list` (boolean)
- internos: `presumed_share` (decimal)
- sub-scopes: —
- salidas: `applied_business_use_share` (decimal), `regularisation_required` (boolean)

**`IvaNonDeductibleExpenses`**

- entradas: `destined_to_be_delivered_for_consideration` (boolean), `exclusively_industrial_commercial_agrarian_clinical_or_scientific` (boolean), `expense_class` (IvaNonDeductibleExpenseClass), `fiscally_deductible_for_irpf_or_corporate_income_tax` (boolean), `free_samples_or_low_value_advertising` (boolean), `quota_amount` (money)
- internos: `deduction_allowed` (boolean)
- sub-scopes: —
- salidas: `deductible_amount` (money), `prorrata_rule_applies` (boolean)

#### Enumeraciones

**`IvaNonAffectationClass`**

- variantes: `UsedAlternatelyInNonBusinessActivities`, `UsedSimultaneouslyInBusinessAndPrivateNeeds`, `NotRecordedInOfficialBooksOrRegisters`, `NotIntegratedInBusinessAssets`, `UsedForPersonalNeedsOfTheTaxpayerOrStaff`

**`IvaNonDeductibleExpenseClass`**

- variantes: `JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects`, `FoodBeveragesAndTobacco`, `ShowsAndRecreationalServices`, `AttentionToClientsEmployeesOrThirdParties`, `TravelAccommodationAndRestorationServices`

**`IvaVehicleClass`**

- variantes: `PassengerCarTrailerMotorcycleOrMoped`, `OtherInvestmentGood`

### `Iva_deduction_requirements` — `src/iva/2026/iva_deduction_requirements.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaDeductionAccrual`**

- entradas: `accrual_rule` (IvaDeductionAccrualRule), `art_objects_delivery_accrual_date` (date), `delivery_date` (date), `operation_accrual_date` (date), `travel_agency_operation_accrual_date` (date)
- internos: —
- sub-scopes: —
- salidas: `deduction_right_accrual_date` (date)

**`IvaDeductionFormalRequirements`**

- entradas: `deduction_period_is_open` (boolean), `document_is_rectified` (boolean), `document_meets_legal_and_regulatory_requirements` (boolean), `goods_acquired_in_common_by_several_persons` (boolean), `quota_expressly_and_separately_stated` (money), `requested_deduction_amount` (money), `share_of_base_and_quota_stated_in_invoice` (decimal), `supporting_document_class` (IvaDeductionSupportingDocumentClass)
- internos: `limit_of_the_deductible_quota` (money)
- sub-scopes: —
- salidas: `deductible_amount` (money), `deduction_exercisable` (boolean)

#### Enumeraciones

**`IvaDeductionAccrualRule`**

- variantes: `GeneralRule`, `OccasionalDeliveryOfNewTransportMeans`, `ArtObjectsAntiquesAndCollectibles`, `TravelAgencyServicesNotUnderTheSpecialRegime`

**`IvaDeductionSupportingDocumentClass`**

- variantes: `OriginalInvoice`, `InvoiceOfIntraCommunityAcquisitionRecordedInTheReturn`, `ImportationSettlementOrSelfAssessmentDocument`, `OriginalInvoiceOrAccountingReceiptUnderArticle84`, `OriginalReceiptOfAgriculturalForestryLivestockOrFishingExploitation`

### `Iva_deduction_right` — `src/iva/2026/iva_deduction_right.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaActivityAllocationDeduction`**

- entradas: `goods_destined_exclusively_to_non_subject_operations` (boolean), `quotas_without_intention_of_business_use` (money), `subject_operations_amount` (money), `total_income_amount` (money)
- internos: `subject_operations_share` (decimal)
- sub-scopes: —
- salidas: `deductible_amount` (money), `deductible_percentage` (decimal)

**`IvaDeductionCap`**

- entradas: `legally_applicable_amount` (money), `quota_has_accrued` (boolean), `requested_deduction_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `admissible_amount` (money), `deduction_is_admitted` (boolean)

**`IvaDeductionRight`**

- entradas: `goods_used_in_operations_under_article_94_one` (boolean), `quota_amount` (money), `quota_origin` (IvaDeductibleQuotaOrigin), `quota_repercutied_directly` (boolean)
- internos: —
- sub-scopes: —
- salidas: `deductible_quota_amount` (money), `deduction_right_arises` (boolean)

**`IvaDeductionTaxpayerRequirement`**

- entradas: `delivers_new_transport_means_occasionally` (boolean), `has_started_habitual_activity` (boolean), `is_business_or_professional` (boolean), `quotas_supported_before_start_of_activity` (boolean)
- internos: —
- sub-scopes: —
- salidas: `deduction_under_articles_111_to_113_applies` (boolean), `may_exercise_deduction_right` (boolean)

**`IvaDestinationOperationDeduction`**

- entradas: `destination_operation_class` (IvaDestinationOperationClass), `operation_directly_related_to_exports` (boolean), `recipient_established_outside_the_community` (boolean)
- internos: —
- sub-scopes: —
- salidas: `operation_originates_deduction_right` (boolean)

**`IvaOccasionalTransportDeduction`**

- entradas: `quota_that_would_be_charged_if_not_exempt` (money), `supported_quota_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `deductible_amount` (money)

#### Enumeraciones

**`IvaDeductibleQuotaOrigin`**

- variantes: `DomesticOperationByAnotherTaxpayer`, `ImportationOfGoods`, `OperationUnderArticle9OneCOrD84One2And4Or140Quinquies`, `IntraCommunityAcquisition`

**`IvaDestinationOperationClass`**

- variantes: `TaxableAndNotExemptOperationInTheTerritory`, `OperationOutsideTheTerritoryThatWouldGrantTheRight`, `ExemptInsuranceOrFinancialOperationRelatedToExports`

### `Iva_investment_goods_delivery` — `src/iva/2026/iva_investment_goods_delivery.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaInvestmentGoodsDeliveryExclusion`**

- entradas: `operation_under_article_7_one` (boolean)
- internos: —
- sub-scopes: —
- salidas: `article_110_applies` (boolean)

**`IvaInvestmentGoodsDeliveryRegularisation`**

- entradas: `deduction_for_the_remaining_years_amount` (money), `delivery_is_exempt_or_not_subject` (boolean), `delivery_is_taxable_and_not_exempt` (boolean), `delivery_originates_right_to_deduction` (boolean), `regularisation_last_year` (integer), `vat_charged_on_the_delivery_amount` (money), `year_of_delivery` (integer)
- internos: `limited_deduction_amount` (money)
- sub-scopes: —
- salidas: `complementary_deduction_amount` (money), `complementary_income_amount` (money), `remaining_regularisation_years` (integer), `single_regularisation_applies` (boolean)

### `Iva_investment_goods_regularisation` — `src/iva/2026/iva_investment_goods_regularisation.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaInvestmentGoodConcept`**

- entradas: `asset_is_corporeal_movable_semoviente_or_immovable` (boolean), `non_investment_good_class` (optional of IvaNonInvestmentGoodClass), `normally_used_more_than_one_year_as_working_means` (boolean), `other_good_value_below_the_applicable_threshold` (boolean)
- internos: —
- sub-scopes: —
- salidas: `is_investment_good` (boolean)

**`IvaInvestmentGoodsRegularisationAmount`**

- entradas: `definitive_deduction_percentage` (integer), `investment_goods_quotas_amount` (money), `is_land_or_building` (boolean), `percentage_applied_in_repurcusion_year` (integer), `quotas_supported_after_acquisition_or_entry_into_service` (boolean)
- internos: `deduction_actually_practised_amount` (decimal), `deduction_that_would_proceed_amount` (decimal), `difference_amount` (decimal), `divisor` (integer)
- sub-scopes: —
- salidas: `regularisation_amount` (money), `regularisation_amount_is_complementary_income` (boolean), `regularisation_period_of_liquidation` (IvaRegularisationLiquidationPeriod)

**`IvaInvestmentGoodsRegularisationExclusion`**

- entradas: `definitive_loss_or_unusability_duly_justified` (boolean), `operation_under_article_7_one` (boolean)
- internos: —
- sub-scopes: —
- salidas: `regularisation_required` (boolean)

**`IvaInvestmentGoodsRegularisationTrigger`**

- entradas: `definitive_deduction_percentage` (integer), `exclusively_granting_operations_in_acquisition_year` (boolean), `exclusively_non_granting_operations_in_acquisition_year` (boolean), `percentage_applied_in_repurcusion_year` (integer), `situation_modified_in_a_later_year` (boolean)
- internos: `percentage_difference` (integer)
- sub-scopes: —
- salidas: `difference_exceeds_ten_points` (boolean), `regularisation_applies` (boolean)

**`IvaInvestmentGoodsRegularisationYears`**

- entradas: `acquisition_year` (integer), `effective_use_or_entry_into_service_year` (optional of integer), `is_land_or_building` (boolean)
- internos: `first_regularisation_year` (integer), `regularisation_year_count` (integer)
- sub-scopes: —
- salidas: `regularisation_first_year` (integer), `regularisation_last_year` (integer), `regularisation_years` (integer)

#### Enumeraciones

**`IvaNonInvestmentGoodClass`**

- variantes: `AccessoryOrSparePartForRepair`, `RepairWorkOnOtherInvestmentGoods`, `PackagingEvenIfReusable`, `WorkClothing`, `OtherGoodUnderTheLegacyThreshold`

**`IvaRegularisationLiquidationPeriod`**

- variantes: `LastPeriodOfTheNaturalYear`, `SameYearAsQuotasSupported`

### `Iva_period_settlement` — `src/iva/2026/iva_period_settlement.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaInsolvencyPeriodSettlement`**

- entradas: `balance_in_favour_before_the_insolvency` (money), `insolvency_declared_in_the_period` (boolean)
- internos: —
- sub-scopes: —
- salidas: `compensation_between_both_declarations_available` (boolean), `two_declarations_required` (boolean)

**`IvaPeriodSettlement`**

- entradas: `accrued_vat_amount` (money), `deductible_vat_amount` (money), `pending_compensation_from_previous_periods` (money), `refund_option_available` (boolean), `taxpayer_opts_for_refund` (boolean)
- internos: `applied_deduction_amount` (money)
- sub-scopes: —
- salidas: `amount_to_compensate` (money), `amount_to_pay` (money), `amount_to_refund` (money), `final_balance_after_compensation` (money), `settlement_result` (money)

**`IvaSettlementFilingDeadline`**

- entradas: `is_last_or_only_period_of_the_year` (boolean), `period_end_date` (date), `settlement_period_class` (IvaSettlementPeriodClass)
- internos: `filing_day` (integer), `filing_month` (integer), `filing_year` (integer)
- sub-scopes: —
- salidas: `filing_deadline` (date), `filing_deadline_day` (integer)

**`IvaSettlementObligations`**

- entradas: `administration_has_sufficient_information` (boolean), `carries_out_only_exempt_operations_under_articles_20_and_26` (boolean)
- internos: —
- sub-scopes: —
- salidas: `annual_summary_return_required` (boolean), `electronic_filing_required` (boolean), `periodic_self_assessment_required` (boolean)

**`IvaSettlementPeriod`**

- entradas: `annual_volume_of_operations_previous_year` (money), `applies_special_group_of_entities_regime` (boolean), `authorised_for_monthly_refund` (boolean), `business_patrimony_monthly_period_effective` (boolean), `holder_of_tax_warehouse_of_hydrocarbons_or_extractor` (boolean), `qualifying_business_patrimony_acquired` (boolean), `transmitted_patrimony_operations_volume_previous_year` (money)
- internos: `volume_of_operations_exceeds_the_limit` (boolean)
- sub-scopes: —
- salidas: `monthly_settlement_required` (boolean), `settlement_period_class` (IvaSettlementPeriodClass)

#### Enumeraciones

**`IvaSettlementPeriodClass`**

- variantes: `QuarterlyNatural`, `MonthlyNatural`

### `Iva_prorrata_general` — `src/iva/2026/iva_prorrata_general.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaGeneralProrrataPercentage`**

- entradas: `consideration_to_taxable_base_adjustment_granting` (money), `consideration_to_taxable_base_adjustment_not_granting` (money), `operations_granting_deduction_amount` (money), `operations_not_computable_amount` (money), `operations_not_computable_granting_amount` (money), `operations_not_granting_deduction_amount` (money)
- internos: `denominator_amount` (money), `numerator_amount` (money), `prorrata_fraction` (decimal)
- sub-scopes: —
- salidas: `deduction_percentage` (optional of integer), `deduction_percentage_defined` (boolean)

**`IvaProrrataApplicability`**

- entradas: `carries_out_operations_granting_deduction` (boolean), `carries_out_operations_not_granting_deduction` (boolean), `operation_is_self_consumption_of_stocks_or_under_article_9_one_d` (boolean)
- internos: —
- sub-scopes: —
- salidas: `full_deduction_applies` (boolean), `prorrata_rule_applies` (boolean)

**`IvaProrrataClass`**

- entradas: `general_prorrata_deduction_total` (money), `special_prorrata_deduction_total` (money), `taxpayer_opts_for_special_prorrata` (boolean)
- internos: —
- sub-scopes: —
- salidas: `general_exceeds_special_by_ten_percent_or_more` (boolean), `special_prorrata_applies` (boolean)

**`IvaProrrataDeductionAmount`**

- entradas: `deduction_percentage` (integer), `non_deductible_quotas_under_articles_95_and_96` (money), `supported_quotas_amount` (money)
- internos: `deducible_quotas_amount` (money), `deduction_share` (decimal)
- sub-scopes: —
- salidas: `deductible_amount` (money)

### `Iva_prorrata_special` — `src/iva/2026/iva_prorrata_special.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaDefinitiveProrrataAndRegularisation`**

- entradas: `definitive_deduction_percentage` (integer), `non_deductible_quotas_under_articles_95_and_96` (money), `provisional_percentage_applied` (optional of integer), `supported_quotas_amount` (money)
- internos: `deductible_quotas_amount` (money), `definitive_share` (decimal), `provisional_share` (decimal)
- sub-scopes: —
- salidas: `definitive_deduction_amount` (money), `provisional_regularisation_amount` (money)

**`IvaInterruptedActivityProrrata`**

- entradas: `last_three_years_granting_amount` (money), `last_three_years_total_amount` (money)
- internos: `fraction` (decimal)
- sub-scopes: —
- salidas: `definitive_deduction_percentage` (optional of integer)

**`IvaProvisionalProrrataPercentage`**

- entradas: `activity_start_provisional_percentage` (optional of integer), `previous_year_definitive_percentage` (optional of integer), `requested_provisional_percentage` (optional of integer), `significant_circumstances_altering_the_percentage` (boolean)
- internos: —
- sub-scopes: —
- salidas: `provisional_deduction_percentage` (optional of integer), `provisional_percentage_is_the_previous_definitive` (boolean)

**`IvaSpecialProrrataDeduction`**

- entradas: `deduction_percentage` (integer), `non_deductible_quotas_under_articles_95_and_96` (money), `quotas_used_exclusively_in_operations_granting_deduction` (money), `quotas_used_exclusively_in_operations_not_granting_deduction` (money), `quotas_used_only_in_part_in_operations_granting_deduction` (money)
- internos: `partial_share` (decimal), `partially_deductible_amount` (money)
- sub-scopes: —
- salidas: `deductible_amount` (money)

### `Iva_refund` — `src/iva/2026/iva_refund.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaRefundAdministrationDeadline`**

- entradas: `filing_presented_within_the_deadline` (boolean), `payment_order_date` (optional of date), `self_assessment_filing_date` (date), `self_assessment_filing_deadline_end_date` (date)
- internos: `six_month_period_end` (date), `six_month_period_start` (date)
- sub-scopes: —
- salidas: `automatic_refund_applies` (boolean), `late_payment_interest_accrual_start_date` (date), `provisional_assessment_deadline` (date)

**`IvaRefundOfCreditBalance`**

- entradas: `credit_balance_at_period_end` (money), `credit_balance_at_year_end` (money), `taxpayer_opts_for_monthly_refund` (boolean)
- internos: —
- sub-scopes: —
- salidas: `period_of_liquidation_is_monthly` (boolean), `refund_request_available` (boolean), `refundable_amount` (money)

### `Iva_retail_surcharge_rate` — `src/iva/2026/iva_retail_surcharge_rate.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaRetailSurchargeAmount`**

- entradas: `rate_class` (IvaRetailSurchargeRateClass), `vat_taxable_base_of_the_operation` (money)
- internos: `applicable_surcharge_rate` (decimal)
- sub-scopes: —
- salidas: `surcharge_amount` (money)

**`IvaRetailSurchargeRate`**

- entradas: `rate_class` (IvaRetailSurchargeRateClass)
- internos: —
- sub-scopes: —
- salidas: `surcharge_rate` (decimal)

#### Enumeraciones

**`IvaRetailSurchargeRateClass`**

- variantes: `General`, `GoodsUnderTheArticle91OneRate`, `GoodsUnderTheArticle91TwoRate`, `ManufacturedTobacco`

### `Iva_retail_surcharge_subjection` — `src/iva/2026/iva_retail_surcharge_subjection.catala_en.md`

Dependencias: —

#### Scopes

**`IvaRetailSurchargeSubjection`**

- entradas: `buyer_accredits_not_being_under_the_retail_surcharge_regime` (boolean), `buyer_is_a_retail_trader_that_is_not_a_merchant_company` (boolean), `excluded_product_class` (optional of IvaRetailSurchargeExcludedProductClass), `goods_are_not_the_object_of_the_buyer_trade` (boolean), `operation_class` (IvaRetailSurchargeOperationClass), `operation_is_subject_and_not_exempt_from_vat` (boolean), `seller_is_under_the_agriculture_regime` (boolean), `vat_taxable_base_of_the_operation` (money)
- internos: —
- sub-scopes: —
- salidas: `surcharge_applies` (boolean), `surcharge_taxable_base` (money)

#### Enumeraciones

**`IvaRetailSurchargeExcludedProductClass`**

- variantes: `MotorVehiclesAndTrailers`, `VesselsAndShips`, `Aircraft`, `VehicleAccessoriesAndSpareParts`, `JewelleryPreciousStonesAndPreciousMetals`, `LuxuryFurGarments`, `OriginalArtworksAntiquesAndCollectables`, `PreviouslyUsedGoods`, `PoultryAndBeekeepingEquipment`, `HydrocarbonProductsSubjectToExciseDuties`, `IndustrialMachinery`, `ConstructionMaterials`, `MineralsExceptCoal`, `UnmanufacturedIronSteelAndOtherMetals`, `InvestmentGold`

**`IvaRetailSurchargeOperationClass`**

- variantes: `DeliveryToRetailTraderThatIsNotAMerchantCompany`, `IntraCommunityAcquisitionByRetailTrader`, `ImportationByRetailTrader`, `AcquisitionUnderReverseChargeByRetailTrader`

### `Iva_retail_trader` — `src/iva/2026/iva_retail_trader.catala_en.md`

Dependencias: —

#### Scopes

**`IvaRetailTraderCondition`**

- entradas: `activity_is_in_a_sector_determined_by_regulation` (boolean), `all_members_are_individuals` (boolean), `applies_objective_estimate_with_signs_indices_and_modules` (boolean), `goods_have_been_manufactured_elaborated_or_transformed` (boolean), `habitually_delivers_movable_or_livestock_goods` (boolean), `is_individual_or_income_attribution_entity` (boolean), `no_commercial_activity_in_the_prior_year` (boolean), `retail_trader_under_iae_rules` (boolean), `sales_to_public_entities_or_final_consumers` (money), `total_sales_of_those_goods` (money)
- internos: —
- sub-scopes: —
- salidas: `eighty_percent_requirement_met` (boolean), `exclusion_causes` (list of IvaRetailTraderExclusionCause), `retail_trader` (boolean)

#### Enumeraciones

**`IvaRetailTraderExclusionCause`**

- variantes: `MerchantCompany`, `NotAllMembersAreIndividuals`, `ProductsTransformedByTheTaxpayer`, `SalesToFinalConsumersBelowEightyPercent`, `ActivityNotListedByTheMinisterialOrder`, `GoodsNotDeliveredHabitually`

### `Iva_simplified_scope` — `src/iva/2026/iva_simplified_scope.catala_en.md`

Dependencias: —

#### Scopes

**`IvaSimplifiedApplicability`**

- entradas: `activity_limits_fixed_by_the_minister_exceeded` (boolean), `all_members_are_individuals` (boolean), `carries_out_activities_listed_by_the_ministerial_order` (boolean), `is_individual_or_income_attribution_entity` (boolean), `objective_scope_amended_by_regulation` (boolean), `other_activities_outside_the_simplified_regime` (boolean), `other_activities_under_agriculture_or_retail_surcharge` (boolean), `prior_year_acquisitions_and_imports_excluding_fixed_assets` (money), `prior_year_income_from_agricultural_activities` (money), `prior_year_income_from_general_activities` (money), `renounced_or_excluded_from_the_objective_estimate_regime` (boolean), `renounced_the_simplified_regime` (boolean)
- internos: `acquisitions_and_imports_limit` (money), `agricultural_activities_income_limit` (money), `general_activities_income_limit` (money), `renunciation_minimum_years` (integer)
- sub-scopes: —
- salidas: `applicable` (boolean), `exclusion_causes` (list of IvaSimplifiedExclusionCause)

#### Enumeraciones

**`IvaSimplifiedExclusionCause`**

- variantes: `OtherActivitiesOutsideTheSimplifiedRegime`, `GeneralActivitiesIncomeVolumeExceeded`, `AgriculturalActivitiesIncomeVolumeExceeded`, `AcquisitionsAndImportsVolumeExceeded`, `ObjectiveEstimateRegimeRenouncedOrExcluded`, `ActivityLimitsFixedByTheMinisterExceeded`, `SimplifiedRegimeObjectiveScopeAmended`

### `Iva_simplified_settlement` — `src/iva/2026/iva_simplified_settlement.catala_en.md`

Dependencias: —

#### Scopes

**`IvaSimplifiedAnnualSettlement`**

- entradas: `accrued_vat_and_retail_surcharge_from_modules` (money), `activity_is_carried_out_in_determined_premises` (boolean), `effective_use_share_of_common_acquisitions` (decimal), `input_vat_on_agricultural_compensations_paid` (money), `input_vat_on_common_acquisitions` (money), `input_vat_on_current_operations` (money), `input_vat_on_fixed_assets` (money), `input_vat_on_travel_hospitality_and_restaurants` (money), `minimum_amount_fixed_by_the_minister` (money), `vat_on_fixed_asset_disposals` (money), `vat_on_intra_community_acquisitions` (money), `vat_on_reverse_charge_operations` (money)
- internos: `accrued_vat_from_article_123_operations` (money), `deductible_input_vat_on_current_operations` (money), `hard_to_justify_input_vat` (money), `settlement_result_before_the_minimum` (money)
- sub-scopes: —
- salidas: `amount_to_be_paid` (money), `deductible_input_vat` (money), `settlement_result` (money)

**`IvaSimplifiedInstalmentPayments`**

- entradas: `annual_settlement_result` (money), `instalments_already_made` (integer), `ministerial_instalment_share` (decimal)
- internos: —
- sub-scopes: —
- salidas: `final_declaration_amount` (money), `instalment_amount` (money)

### `Iva_tax_rate` — `src/iva/2026/iva_tax_rate.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaTaxAmount`**

- entradas: `accrual_date` (date), `operation_qualification` (IvaOperationQualification), `operation_rate_class` (IvaTaxRateClass), `taxable_base` (money)
- internos: `vat_rate` (decimal)
- sub-scopes: —
- salidas: `accrued_vat_amount` (money)

**`IvaTaxRate`**

- entradas: `accrual_date` (date), `operation_qualification` (IvaOperationQualification), `operation_rate_class` (IvaTaxRateClass)
- internos: —
- sub-scopes: —
- salidas: `applicable_rate_class` (IvaTaxRateClass), `applicable_tax_rate` (decimal), `tax_rate_applies` (boolean)

**`IvaTaxableEvent`**

- entradas: `operation_qualification` (IvaOperationQualification)
- internos: —
- sub-scopes: —
- salidas: `is_exempt_from_tax` (boolean), `is_subject_to_tax` (boolean), `is_taxable_operation` (boolean)

#### Enumeraciones

**`IvaOperationQualification`**

- variantes: `SubjectAndNotExempt`, `Exempt`, `NotSubject`

**`IvaTaxRateClass`**

- variantes: `GeneralRate`, `ReducedRate`, `SuperReducedRate`, `ZeroRate`

### `Iva_taxable_base` — `src/iva/2026/iva_taxable_base.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`IvaTaxableBase`**

- entradas: `commissions_freight_transport_and_insurance_amount` (money), `consideration_amount` (money), `debts_assumed_by_recipient_amount` (money), `express_vat_repercussion_is_mandatory` (boolean), `indemnities_amount` (money), `interest_excess_over_usual_market_amount` (money), `packaging_and_containers_amount` (money), `price_deferral_interest_amount` (money), `prior_or_simultaneous_discounts_amount` (money), `retained_perceptions_amount` (money), `subsidies_linked_to_price_amount` (money), `sums_paid_in_name_and_on_behalf_of_client_amount` (money), `taxes_and_levies_amount` (money), `transaction_is_resolved_with_retained_perceptions` (boolean), `vat_quota_not_expressly_charged_amount` (money)
- internos: `excluded_amounts_total` (money), `included_amounts_total` (money), `vat_quota_included_in_consideration` (money)
- sub-scopes: —
- salidas: `taxable_base` (money)

### `Ss_autonomo_societario` — `src/lgss/2026/ss_autonomo_societario.catala_en.md`

Dependencias: —

#### Scopes

**`SsCorporateAutonomoComputableIncome`**

- entradas: `capital_share` (decimal), `equity_profit_distributions` (money), `is_director` (boolean), `work_income_from_the_entity` (money)
- internos: `participation_threshold_met` (boolean)
- sub-scopes: —
- salidas: `computable_income` (money)

**`SsCorporateAutonomoContributionFloor`**

- entradas: `chosen_contribution_base` (money), `days_registered_in_special_regime` (integer), `general_regime_group_7_minimum_base` (money)
- internos: `days_out_of_domain` (boolean), `group_7_minimum_applicable` (boolean), `group_7_minimum_out_of_domain` (boolean)
- sub-scopes: —
- salidas: `definitive_base` (optional of money), `definitive_base_status` (SsDefinitiveBaseStatus), `minimum_contribution_base` (optional of money)

**`SsCorporateAutonomoControlTest`**

- entradas: `administration_proves_effective_control` (boolean), `capital_share` (decimal), `family_holds_at_least_half_of_the_capital` (boolean), `performs_direction_and_management_functions` (boolean), `presumptions_rebutted` (boolean)
- internos: —
- sub-scopes: —
- salidas: `compulsorily_included_in_reta` (boolean)

#### Enumeraciones

**`SsDefinitiveBaseStatus`**

- variantes: `BaseDeterminedWithGroup7Minimum`, `Group7MinimumNotApplicableInsufficientDays`, `ChosenBaseOutOfDomain`, `DaysOutOfDomain`, `Group7MinimumOutOfDomain`

### `Ss_contribution_quota` — `src/lgss/2026/ss_contribution_quota.catala_en.md`

Dependencias: —

#### Scopes

**`SsGeneralRegimeContributionQuota`**

- entradas: `contingency_rates` (list of SsContingencyRate), `contribution_base` (money), `overtime_remuneration` (money)
- internos: `rate_base` (money)
- sub-scopes: —
- salidas: `employee_contribution` (money), `employer_contribution` (money), `total_contribution` (money)

**`SsProfessionalContingenciesRateAdjustment`**

- entradas: `breaches_occupational_safety_obligations` (boolean), `repeated_breach` (boolean), `tariff_rate` (decimal), `uses_effective_prevention_means` (boolean)
- internos: `adjustment_rate` (decimal)
- sub-scopes: —
- salidas: `adjusted_rate` (decimal)

#### Estructuras

**`SsContingencyRate`**

- datos: `applies_to_overtime_remuneration` (boolean), `contingency` (SsSocialSecurityContingency), `employee_rate` (decimal), `employer_rate` (decimal)

#### Enumeraciones

**`SsSocialSecurityContingency`**

- variantes: `CommonContingencies`, `ProfessionalContingencies`, `Unemployment`, `WageGuaranteeFund`, `VocationalTraining`, `CessationOfActivity`

### `Ss_general_regime_contribution_base` — `src/lgss/2026/ss_general_regime_contribution_base.catala_en.md`

Dependencias: —

#### Scopes

**`SsGeneralRegimeComputableRemuneration`**

- entradas: `actually_received_monthly_remuneration` (money), `entitled_monthly_remuneration` (money), `excluded_remunerations` (list of SsExcludedRemuneration), `non_monthly_remunerations` (list of money)
- internos: `exclusions_applied` (money), `monthly_remuneration` (money), `prorated_non_monthly_remunerations` (money)
- sub-scopes: —
- salidas: `monthly_computable_remuneration` (money), `overtime_remuneration` (money)

**`SsGeneralRegimeContributionBase`**

- entradas: `maximum_contribution_base` (money), `minimum_contribution_base` (money), `monthly_computable_remuneration` (money)
- internos: `base_after_minimum_cap` (money)
- sub-scopes: —
- salidas: `contribution_base` (money), `maximum_cap_applied` (boolean), `minimum_cap_applied` (boolean)

**`SsGeneralRegimeMinimumContributionBase`**

- entradas: `minimum_base_fixed_by_the_budget_law` (optional of money), `minimum_interprofessional_wage` (money)
- internos: `one_sixth_increase_factor` (decimal), `wage_increased_by_one_sixth` (money)
- sub-scopes: —
- salidas: `budget_law_minimum_base_applies` (boolean), `minimum_contribution_base` (money)

**`SsGeneralRegimeVacationSettlement`**

- entradas: `affected_months` (integer), `daily_vacation_remuneration` (money), `maximum_contribution_base` (money), `vacation_days` (integer)
- internos: `maximum_base_for_affected_months` (money), `settlement_remuneration` (money)
- sub-scopes: —
- salidas: `complementary_settlement_base` (money)

#### Estructuras

**`SsExcludedRemuneration`**

- datos: `amount` (money), `exclusion_reason` (SsContributionBaseExclusion)

#### Enumeraciones

**`SsContributionBaseExclusion`**

- variantes: `TravelExpensesWithPublicTransport`, `TravelAndSubsistenceAllowances`, `DeathTransferSuspensionAndDismissalCompensations`, `SocialSecurityBenefitsAndTrainingAllowances`, `Overtime`

### `Ss_reta_annual_regularisation` — `src/lgss/2026/ss_reta_annual_regularisation.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`, `Ss_contribution_quota`, `Ss_reta_contribution`

#### Scopes

**`SsRetaAnnualRegularisation`**

- entradas: `contingency_rates` (list of Ss_contribution_quota.SsContingencyRate), `definitive_contribution_base` (money), `months_of_the_regularised_period` (integer), `provisional_contribution_base` (money), `provisional_quota` (money), `provisional_quota_paid_in_the_voluntary_period` (boolean)
- internos: `definitive_monthly_quota` (money), `definitive_total_quota` (money)
- sub-scopes: —
- salidas: `amount_due` (money), `refund_due` (money), `regularisation_difference` (money)

**`SsRetaDefinitiveContributionBase`**

- entradas: `annual_net_computable_income` (money), `applicable_bracket` (Ss_reta_contribution.SsRetaBracket), `general_regime_group_7_minimum_base` (money), `income_tax_return_filed_with_declared_income` (boolean), `months_of_the_regularised_period` (integer)
- internos: `proportional_definitive_base` (money)
- sub-scopes: —
- salidas: `definitive_contribution_base` (money), `minimum_base_of_group_7_applied` (boolean)

### `Ss_reta_computable_income` — `src/lgss/2026/ss_reta_computable_income.catala_en.md`

Dependencias: —

#### Scopes

**`SsRetaComputableIncome`**

- entradas: `agricultural_forestry_or_livestock_activity` (boolean), `agricultural_forestry_or_livestock_minimisation` (money), `estimation_method` (SsIncomeEstimationMethod), `income_imputed_by_entity_in_income_attribution` (boolean), `net_income` (money), `objective_estimation_prior_net_income` (money), `social_security_and_mutual_fund_contributions` (money)
- internos: `objective_estimation_computable_income` (money)
- sub-scopes: —
- salidas: `computable_income` (money)

**`SsRetaGenericExpenseDeduction`**

- entradas: `autonomous_worker_under_article_305_2_b_or_e` (boolean), `computable_income` (money), `days_registered_in_special_regime` (integer)
- internos: `generic_expense_deduction_rate` (decimal)
- sub-scopes: —
- salidas: `deductible_generic_expenses` (money), `net_computable_income` (money)

**`SsRetaMonthlyAverageIncome`**

- entradas: `annual_net_computable_income` (money), `months_of_the_regularised_period` (integer)
- internos: —
- sub-scopes: —
- salidas: `monthly_average_net_income` (money)

#### Enumeraciones

**`SsIncomeEstimationMethod`**

- variantes: `DirectEstimation`, `ObjectiveEstimation`

### `Ss_reta_contribution` — `src/lgss/2026/ss_reta_contribution.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`, `Ss_contribution_quota`

#### Scopes

**`SsRetaContributionBase`**

- entradas: `applicable_bracket` (SsRetaBracket), `autonomous_worker_under_article_305_2_b_e_or_k` (boolean), `chosen_contribution_base` (money), `days_registered_in_special_regime` (integer), `ex_officio_registration` (boolean), `first_general_table_bracket_minimum_base` (money), `general_regime_group_7_minimum_base` (money)
- internos: `maximum_contribution_base` (money), `minimum_contribution_base` (money)
- sub-scopes: —
- salidas: `contribution_base` (money), `minimum_base_raised_to_group_7` (boolean)

**`SsRetaContributionBracket`**

- entradas: `general_regime_minimum_contribution_base` (money), `general_table_brackets` (list of SsRetaBracket), `monthly_average_net_income` (money), `reduced_table_brackets` (list of SsRetaBracket)
- internos: —
- sub-scopes: —
- salidas: `applicable_bracket` (SsRetaBracket), `reduced_table_applies` (boolean)

**`SsRetaMonthlyQuota`**

- entradas: `contingency_rates` (list of Ss_contribution_quota.SsContingencyRate), `contribution_base` (money)
- internos: —
- sub-scopes: —
- salidas: `monthly_quota` (money), `monthly_quota_by_contingency` (list of money)

#### Estructuras

**`SsRetaBracket`**

- datos: `bracket_ceiling` (optional of money), `bracket_floor` (money), `maximum_contribution_base` (money), `minimum_contribution_base` (money)

### `Ss_reta_reduced_quota` — `src/lgss/2026/ss_reta_reduced_quota.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`SsRetaReducedQuota`**

- entradas: `annual_minimum_interprofessional_wage` (money), `annual_net_computable_income` (money), `first_general_table_bracket_minimum_base` (money), `monthly_reduced_quota` (money), `monthly_reduced_quota_from_twenty_fifth_month` (money), `months_of_the_second_period_affected_by_reduction` (integer), `prior_natural_year_income_below_interprofessional_wage` (boolean), `reduced_quota_applies` (boolean), `reference_date` (date), `registration_effective_date` (date), `second_period_spans_two_natural_years` (boolean), `severe_disability_gender_violence_or_terrorism_victim` (boolean)
- internos: `applicable_period` (SsReducedQuotaPeriod), `income_below_interprofessional_wage` (boolean), `months_since_registration` (integer)
- sub-scopes: —
- salidas: `cessation_of_activity_and_training_contribution_due` (boolean), `contribution_base_for_benefits` (money), `monthly_quota` (money), `regularisation_applies` (boolean)

**`SsRetaReducedQuotaEligibility`**

- entradas: `family_member_up_to_second_degree` (boolean), `initial_registration` (boolean), `member_of_consecrated_life_institute` (boolean), `previously_enjoyed_reductions` (boolean), `requested_at_registration` (boolean), `years_since_previous_registration` (integer)
- internos: `required_absence_years` (integer)
- sub-scopes: —
- salidas: `reduced_quota_applies` (boolean)

#### Enumeraciones

**`SsReducedQuotaPeriod`**

- variantes: `FirstPeriod`, `SecondPeriod`, `OutsideReducedQuotaPeriod`

### `Lgt_enforcement_surcharges` — `src/lgt/2026/lgt_enforcement_surcharges.catala_en.md`

Dependencias: —

#### Scopes

**`LgtEnforcementInterestCompatibility`**

- entradas: `enforcement_period_start_date` (date), `enforcement_surcharge_type` (LgtEnforcementSurchargeType), `payment_date` (date), `unpaid_in_voluntary_period_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `enforcement_interest_base` (money), `enforcement_interest_end_date` (date), `enforcement_interest_start_date` (date), `interest_chargeable_from_enforcement_start` (boolean)

**`LgtEnforcementSurcharge`**

- entradas: `mutual_assistance_debt` (boolean), `paid_before_enforcement_notice` (boolean), `paid_before_reduced_enforcement_deadline` (boolean), `unpaid_in_voluntary_period_amount` (money)
- internos: `surcharge_type` (LgtEnforcementSurchargeType)
- sub-scopes: —
- salidas: `applicable_surcharge_percentage` (decimal), `enforcement_surcharge_amount` (money), `enforcement_surcharge_type` (LgtEnforcementSurchargeType)

#### Enumeraciones

**`LgtEnforcementSurchargeType`**

- variantes: `Executive`, `ReducedEnforcement`, `OrdinaryEnforcement`, `NoEnforcementSurcharge`

### `Lgt_late_filing_surcharge` — `src/lgt/2026/lgt_late_filing_surcharge.catala_en.md`

Dependencias: —

#### Scopes

**`LgtLateFilingSurcharge`**

- entradas: `amount_to_be_paid` (money), `complete_months_of_delay` (integer), `filing_deadline_date` (date), `presentation_date` (date)
- internos: `monthly_surcharge_percentage` (decimal), `twelve_months_elapsed` (boolean)
- sub-scopes: —
- salidas: `interest_excluded_by_surcharge` (boolean), `late_filing_surcharge` (money), `surcharge_percentage` (decimal)

**`LgtLateFilingSurchargeApplicability`**

- entradas: `paid_or_requested_deferral_at_presentation` (boolean), `presented_after_statutory_deadline` (boolean), `prior_administrative_requirement` (boolean)
- internos: —
- sub-scopes: —
- salidas: `enforcement_period_surcharges_also_chargeable` (boolean), `late_filing_surcharge_applies` (boolean)

**`LgtLateFilingSurchargeInterest`**

- entradas: `filing_deadline_date` (date), `liquidation_derived_from_late_declaration` (boolean)
- internos: —
- sub-scopes: —
- salidas: `interest_waived_from_presentation_to_voluntary_period_end` (boolean), `late_filing_interest_start_date` (date)

**`LgtLateFilingSurchargeReduction`**

- entradas: `instalment_granted_with_guarantee` (boolean), `surcharge_amount` (money), `surcharge_paid_within_voluntary_period` (boolean), `tax_debt_paid_within_voluntary_period` (boolean)
- internos: `reduction_applicable` (boolean)
- sub-scopes: —
- salidas: `reduced_surcharge_amount` (money), `reduction_requirements_met` (boolean), `surcharge_reduction_amount` (money)

**`LgtLateFilingSurchargeWaiver`**

- entradas: `administration_notice_date` (date), `full_acknowledgement_and_payment` (boolean), `presentation_date` (date), `rectification_or_appeal_filed` (boolean), `sanction_derived_from_administration_regularisation` (boolean)
- internos: `six_month_period_elapsed` (boolean)
- sub-scopes: —
- salidas: `surcharge_waiver_applies` (boolean)

### `Lgt_late_payment_interest` — `src/lgt/2026/lgt_late_payment_interest.catala_en.md`

Dependencias: —

#### Scopes

**`LgtDefaultInterestAccrual`**

- entradas: `executive_or_reduced_enforcement_surcharge_chargeable` (boolean), `improperly_refunded_amount` (money), `interest_trigger` (LgtDefaultInterestTrigger), `late_filing_surcharge_regime_applies` (boolean), `sanction_suspension_before_voluntary_period_end` (boolean), `unpaid_in_time_amount` (money)
- internos: `trigger_excludes_interest` (boolean)
- sub-scopes: —
- salidas: `default_interest_base` (money), `default_interest_due` (boolean)

**`LgtDefaultInterestAmount`**

- entradas: `default_interest_base` (money), `interest_rate_segments` (list of LgtInterestRateSegment)
- internos: `accrual_days` (integer), `weighted_rate_days` (decimal)
- sub-scopes: —
- salidas: `default_interest_amount` (money), `weighted_average_interest_rate` (optional of decimal)

**`LgtDefaultInterestNewLiquidation`**

- entradas: `annulled_liquidation_interest_start_date` (date), `new_liquidation_date` (date), `resolution_execution_deadline` (date)
- internos: `interest_end_date` (date)
- sub-scopes: —
- salidas: `new_liquidation_interest_end_date` (date), `new_liquidation_interest_start_date` (date)

**`LgtDefaultInterestPeriod`**

- entradas: `administration_delays` (list of LgtAdministrationDelay), `delay_days` (integer), `delay_end_date` (date), `delay_start_date` (date)
- internos: —
- sub-scopes: —
- salidas: `interest_accrual_days` (integer), `interest_excluded_days` (integer)

**`LgtDefaultInterestRate`**

- entradas: `budget_act_default_interest_rate` (decimal), `budget_act_sets_default_interest_rate` (boolean), `debt_secured_by_guarantee_or_insurance_certificate` (boolean), `legal_interest_rate` (decimal)
- internos: `increased_legal_interest_rate` (decimal), `statutory_increase` (decimal)
- sub-scopes: —
- salidas: `applicable_default_interest_rate` (decimal)

#### Estructuras

**`LgtAdministrationDelay`**

- datos: `delay_days` (integer), `delay_end_date` (date), `delay_kind` (LgtAdministrationDelayKind), `delay_start_date` (date)

**`LgtInterestRateSegment`**

- datos: `applicable_interest_rate` (decimal), `segment_days` (integer), `segment_end_date` (date), `segment_start_date` (date)

#### Enumeraciones

**`LgtAdministrationDelayKind`**

- variantes: `GeneralResolutionDeadline`, `CompensationResolutionDeadline`, `AssessmentDeadline`, `AdministrativeAppealResolutionDeadline`, `DeferralOrInstalmentResolutionDeadline`

**`LgtDefaultInterestTrigger`**

- variantes: `VoluntaryPeriodExpiredWithoutPayment`, `SelfAssessmentLateOrIncorrect`, `ActExecutionSuspended`, `EnforcementPeriodStarted`, `MutualAssistanceCollectionRequest`, `ImproperRefundObtained`, `NoStatutoryTrigger`

### `Lgt_penalty_assessment_and_refunds` — `src/lgt/2026/lgt_penalty_assessment_and_refunds.catala_en.md`

Dependencias: `Fiscal_types`, `Lgt_penalty_common_rules`

#### Scopes

**`LgtPenaltyImproperRefunds`**

- entradas: `false_or_falsified_documents_used` (boolean), `fraudulent_means_used` (boolean), `incorrect_bookkeeping_incidence_share` (decimal), `ocultation_exists` (boolean), `refund_obtained_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `infringement_class` (Lgt_penalty_common_rules.LgtInfringementClass), `maximum_penalty_percentage` (decimal), `minimum_penalty_percentage` (decimal), `sanction_base` (money)

**`LgtPenaltyIncompleteDeclaration`**

- entradas: `amount_resulting_from_declared_data` (money), `assessment_amount` (money), `declaration_filed` (boolean), `false_or_falsified_documents_used` (boolean), `fraudulent_means_used` (boolean), `incorrect_bookkeeping_incidence_share` (decimal), `ocultation_exists` (boolean), `regularisation_under_article_27` (boolean)
- internos: `sanction_base_amount` (money)
- sub-scopes: —
- salidas: `infringement_class` (Lgt_penalty_common_rules.LgtInfringementClass), `infringement_exists` (boolean), `maximum_penalty_percentage` (decimal), `minimum_penalty_percentage` (decimal), `sanction_base` (money)

### `Lgt_penalty_common_rules` — `src/lgt/2026/lgt_penalty_common_rules.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LgtFraudulentMeans`**

- entradas: `absolute_failure_to_keep_accounting_or_books` (boolean), `false_documents_affected_amount` (money), `false_or_falsified_documents_used` (boolean), `incorrect_bookkeeping_affected_amount` (money), `incorrect_keeping_of_books` (boolean), `interposed_persons_used_to_conceal_identity` (boolean), `sanction_base` (money), `separate_accountings_not_disclosing_true_position` (boolean)
- internos: `false_documents_share` (optional of decimal), `incorrect_bookkeeping_share` (optional of decimal)
- sub-scopes: —
- salidas: `fraudulent_means_used` (boolean), `substantial_accounting_anomaly` (boolean)

**`LgtOcultation`**

- entradas: `debt_derived_from_ocultation` (money), `declaration_not_filed_or_with_inexistent_or_false_data` (boolean), `operations_income_or_other_data_partially_omitted` (boolean), `sanction_base` (money)
- internos: `hidden_debt_share` (optional of decimal)
- sub-scopes: —
- salidas: `ocultation_exists` (boolean)

**`LgtPenaltyBaseApplication`**

- entradas: `falls_under_article_191_six` (boolean), `sanction_base_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `penalty_applies_over_whole_sanction_base` (boolean), `sanction_base` (money), `unitary_classification` (boolean)

#### Enumeraciones

**`LgtInfringementClass`**

- variantes: `Minor`, `Serious`, `VerySerious`

### `Lgt_penalty_failure_to_pay` — `src/lgt/2026/lgt_penalty_failure_to_pay.catala_en.md`

Dependencias: `Fiscal_types`, `Lgt_penalty_common_rules`

#### Scopes

**`LgtPenaltyFailureToPay`**

- entradas: `false_or_falsified_documents_used` (boolean), `fraudulent_means_used` (boolean), `incorrect_bookkeeping_incidence_share` (decimal), `ocultation_exists` (boolean), `prior_requirement_for_same_concepts_and_periods` (boolean), `refund_improperly_obtained` (money), `self_regularisation_without_article_27_four_requirements` (boolean), `total_amount_that_should_have_been_paid` (money), `unpaid_amount` (money), `withholdings_and_payments_on_account_not_paid` (money)
- internos: `improper_refund_case` (boolean), `sanction_base_amount` (money), `withholdings_share` (optional of decimal)
- sub-scopes: —
- salidas: `article_193_penalty_excluded` (boolean), `economic_damage_is_one_hundred_percent` (boolean), `infringement_class` (Lgt_penalty_common_rules.LgtInfringementClass), `maximum_penalty_percentage` (decimal), `minimum_penalty_percentage` (decimal), `sanction_base` (money)

### `Lgt_penalty_gradation_and_reductions` — `src/lgt/2026/lgt_penalty_gradation_and_reductions.catala_en.md`

Dependencias: `Fiscal_types`, `Lgt_penalty_common_rules`

#### Scopes

**`LgtPenaltyGradation`**

- entradas: `administration_cannot_know_invoicing_amount` (boolean), `agreement_with_tax_administration` (boolean), `conformity_of_the_interested_party` (boolean), `invoicing_breach_affected_amount` (money), `minimum_penalty_percentage` (decimal), `operations_subject_to_invoicing_duty_amount` (money), `prior_infringement_same_nature` (boolean), `prior_sanction_class` (Lgt_penalty_common_rules.LgtInfringementClass), `prior_sanction_within_four_years` (boolean), `sanction_base` (money), `total_amount_that_should_have_been_paid` (money)
- internos: `economic_damage_increase` (decimal), `economic_damage_share` (optional of decimal), `invoicing_breach_share` (optional of decimal), `invoicing_increase` (decimal), `repetition_increase` (decimal)
- sub-scopes: —
- salidas: `economic_damage_percentage` (optional of decimal), `graded_minimum_penalty_percentage` (decimal), `invoicing_breach_is_substantial` (boolean), `reduction_criterion_applies` (boolean), `repetition_criterion_applies` (boolean)

**`LgtPenaltyReduction`**

- entradas: `agreement_with_tax_administration` (boolean), `conformity_of_the_interested_party` (boolean), `prompt_payment_without_appeal` (boolean), `sanction_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `amount_after_first_reduction` (money), `first_reduction_percentage` (decimal), `prompt_payment_reduction_percentage` (decimal), `reduced_sanction_amount` (money)

### `Lgt_penalty_improper_requests_and_offsets` — `src/lgt/2026/lgt_penalty_improper_requests_and_offsets.catala_en.md`

Dependencias: `Fiscal_types`, `Lgt_penalty_common_rules`

#### Scopes

**`LgtPenaltyImproperBenefitRequest`**

- entradas: `other_penalty_under_articles_191_192_195_or_194_one` (boolean), `relevant_data_omitted_or_false_data_included` (boolean)
- internos: —
- sub-scopes: —
- salidas: `fixed_penalty_amount` (money), `infringement_class` (Lgt_penalty_common_rules.LgtInfringementClass), `infringement_exists` (boolean)

**`LgtPenaltyImproperItems`**

- entradas: `improper_item_kind` (LgtImproperItemKind), `improperly_determined_or_credited_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `infringement_class` (Lgt_penalty_common_rules.LgtInfringementClass), `later_penalties_deduction_applies` (boolean), `penalty_percentage` (decimal), `sanction_base` (money)

**`LgtPenaltyImproperRefundRequest`**

- entradas: `improperly_requested_refund_amount` (money), `refund_actually_obtained` (boolean), `relevant_data_omitted_or_false_data_included` (boolean)
- internos: —
- sub-scopes: —
- salidas: `infringement_class` (Lgt_penalty_common_rules.LgtInfringementClass), `infringement_exists` (boolean), `penalty_percentage` (decimal), `sanction_base` (money)

#### Enumeraciones

**`LgtImproperItemKind`**

- variantes: `TaxableBaseOffsetOrDeductionItem`, `TaxDueDeductionItem`, `ApparentTaxCredit`

### `Lgt_penalty_norm_conflict` — `src/lgt/2026/lgt_penalty_norm_conflict.catala_en.md`

Dependencias: `Fiscal_types`, `Lgt_penalty_common_rules`

#### Scopes

**`LgtPenaltyNormConflict`**

- entradas: `administrative_criterion_published_before_filing_deadline` (boolean), `amount` (money), `improper_items_relate_to_taxable_base` (boolean), `regularisation_under_article_15` (boolean), `situation` (LgtConflictPenaltySituation), `substantially_identical_case_to_administrative_criterion` (boolean)
- internos: `regularisation_requirements_met` (boolean)
- sub-scopes: —
- salidas: `article_188_reductions_apply` (boolean), `incompatible_with_articles_191_193_194_195_penalties` (boolean), `infringement_class` (Lgt_penalty_common_rules.LgtInfringementClass), `penalty_percentage` (decimal), `sanction_base` (money)

#### Enumeraciones

**`LgtConflictPenaltySituation`**

- variantes: `FailureToPay`, `ImproperRefundObtained`, `ImproperRefundRequested`, `ImproperItemsDetermined`

### `Lgt_prescription_computation` — `src/lgt/2026/lgt_prescription_computation.catala_en.md`

Dependencias: —

#### Scopes

**`LgtPrescriptionStartDate`**

- entradas: `accrual_date` (optional of date), `filing_deadline_date` (date), `latest_collection_action_notice_date` (optional of date), `refund_deadline_date` (optional of date), `responsibility_facts_date` (optional of date), `start_rule` (LgtPrescriptionStartRule), `voluntary_period_end_date` (date)
- internos: —
- sub-scopes: —
- salidas: `prescription_start_date` (optional of date)

#### Enumeraciones

**`LgtPrescriptionStartRule`**

- variantes: `AssessmentFromFilingDeadline`, `AssessmentFromAccrualForPeriodicReceiptTaxes`, `EnforcementFromVoluntaryPeriodEnd`, `RequestRefundFromRefundDeadline`, `ObtainRefundFromRefundDeadline`, `SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd`, `SecondaryLiabilityFromResponsibilityFacts`, `SecondaryLiabilityFromLatestCollectionAction`

### `Lgt_prescription_interruption` — `src/lgt/2026/lgt_prescription_interruption.catala_en.md`

Dependencias: `Lgt_prescription_periods`

#### Scopes

**`LgtPrescriptionInterruption`**

- entradas: `administrative_court_suspension_agreed` (boolean), `claim_limited_to_one_obligor` (boolean), `connected_obligations_with_different_taxation` (boolean), `convenio_approval_date` (optional of date), `convenio_debt_exigible_date` (optional of date), `debt_subject_to_convenio` (boolean), `firm_resolution_notice_date` (optional of date), `insolvency_conclusion_firm_date` (optional of date), `interruptive_acts` (list of LgtInterruptiveAct), `obligation_is_joint_shared` (boolean), `prescribed_right` (Lgt_prescription_periods.LgtPrescribedRight), `prescription_expiry_date` (optional of date), `prosecutor_file_return_notice_date` (optional of date)
- internos: `applicable_acts` (list of LgtInterruptiveAct), `awaiting_state` (LgtPrescriptionRestartState), `interruption_accredited` (boolean), `interruption_effect_indeterminate` (boolean), `latest_milestone_date` (optional of date), `milestone_before_accredited_act` (boolean), `prescription_expired_before_last_act` (boolean), `prescription_expiry_accredited` (boolean)
- sub-scopes: —
- salidas: `acts_chronologically_ordered` (boolean), `interruption_extends_to_connected_obligations` (LgtInterruptionExtension), `interruption_extends_to_other_obligors` (LgtInterruptionExtension), `interruption_occurred` (boolean), `interruptive_acts_count` (integer), `prescription_restart_date` (optional of date), `restart_state` (LgtPrescriptionRestartState), `restart_waits_for_firm_resolution` (boolean)

#### Estructuras

**`LgtInterruptiveAct`**

- datos: `act_date` (date), `act_kind` (LgtInterruptiveActKind)

#### Enumeraciones

**`LgtInterruptionExtension`**

- variantes: `Extends`, `DoesNotExtend`, `IndeterminateNotAccredited`

**`LgtInterruptiveActKind`**

- variantes: `AdministrationAssessmentAction`, `ClaimOrAppealFiled`, `ActDuringClaimOrAppeal`, `ContentiousAdministrativeAppealFiled`, `CriminalReferralToCriminalJurisdiction`, `ProsecutorComplaintFiled`, `JudicialStayOrder`, `TaxpayerAssessmentAction`, `AdministrationCollectionAction`, `TaxpayerPaymentAction`, `InsolvencyDeclaration`, `CivilOrCriminalCollectionAction`, `TaxpayerRefundRequest`, `AdministrationRefundAction`, `TaxpayerRectificationAction`, `MutualAssistanceAct`

**`LgtPrescriptionRestartState`**

- variantes: `Restarted`, `AwaitingFirmResolutionNotice`, `AwaitingProsecutorFileReturn`, `AwaitingInsolvencyConclusion`, `AwaitingConvenioDebtExigibility`, `AwaitingExpiryAccreditation`, `MilestoneBeforeAccreditedAct`, `NoInterruption`, `NoChronologicalOrder`, `PrescriptionAlreadyExpired`

### `Lgt_prescription_periods` — `src/lgt/2026/lgt_prescription_periods.catala_en.md`

Dependencias: —

#### Scopes

**`LgtCompensationCheckPeriod`**

- entradas: `compensated_bases_or_applied_deductions_to_check` (boolean), `filing_deadline_date` (date)
- internos: —
- sub-scopes: —
- salidas: `check_right_prescription_start_date` (date), `check_right_prescription_years` (integer)

**`LgtPrescriptionPeriod`**

- entradas: `prescribed_right` (LgtPrescribedRight)
- internos: —
- sub-scopes: —
- salidas: `prescription_years` (integer)

#### Enumeraciones

**`LgtPrescribedRight`**

- variantes: `DetermineTaxDebtByAssessment`, `EnforcePaymentOfLiquidatedDebt`, `RequestRefunds`, `ObtainRefunds`

### `Lgt_qualification_abuse_and_simulation` — `src/lgt/2026/lgt_qualification_abuse_and_simulation.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LgtNormConflictApplication`**

- entradas: `acts_notoriously_artificial_or_improper` (boolean), `advisory_committee_favourable_report` (boolean), `no_relevant_effects_distinct_from_tax_saving` (boolean), `tax_base_or_tax_debt_reduced` (boolean), `taxable_event_avoided_totally_or_partially` (boolean)
- internos: `conflict_requirements_met` (boolean)
- sub-scopes: —
- salidas: `applicable_taxation_regime` (LgtTaxationRegime), `conflict_in_norm_application_declared` (boolean), `late_payment_interest_liquidated` (boolean), `penalty_requires_article_206_bis` (boolean), `tax_charged_under_usual_or_proper_acts` (boolean)

**`LgtQualification`**

- entradas: `declared_form_differs_from_legal_nature` (boolean), `validity_defects_affecting_the_act` (boolean)
- internos: —
- sub-scopes: —
- salidas: `applicable_taxation_regime` (LgtTaxationRegime), `declared_denomination_is_binding` (boolean), `taxation_follows_legal_nature` (boolean), `validity_defects_are_disregarded` (boolean)

**`LgtSimulation`**

- entradas: `actually_performed_act_covered_by_taxable_event` (boolean), `simulation_exists` (boolean)
- internos: —
- sub-scopes: —
- salidas: `applicable_taxation_regime` (LgtTaxationRegime), `late_payment_interest_liquidated` (boolean), `penalty_proceeds` (boolean), `taxable_event_is_actually_performed_act` (boolean)

#### Enumeraciones

**`LgtTaxationRegime`**

- variantes: `DeclaredForm`, `LegalNatureRequalification`, `UsualOrProperActs`, `ActuallyPerformedAct`

### `Lgt_voluntary_period_deadlines` — `src/lgt/2026/lgt_voluntary_period_deadlines.catala_en.md`

Dependencias: —

#### Scopes

**`LgtAssessmentLiquidationDeadline`**

- entradas: `deadline_is_statutory_holiday` (boolean), `next_business_day_date` (date), `notification_received_date` (date)
- internos: `calendar_deadline_date` (date), `deadline_falls_on_weekend` (boolean), `notification_day` (integer)
- sub-scopes: —
- salidas: `first_half_of_month_notification` (boolean), `voluntary_period_end_date` (date)

**`LgtSelfAssessmentDeadline`**

- entradas: `deadline_is_statutory_holiday` (boolean), `next_business_day_date` (date), `tax_deadline_date` (date)
- internos: `deadline_falls_on_weekend` (boolean)
- sub-scopes: —
- salidas: `voluntary_period_end_date` (date)

### `Employment_net_2022` — `src/lirpf/2022/employment_net_2022.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`DeductibleEmploymentExpenses2022`**

- entradas: `active_worker` (boolean), `disability_level` (Fiscal_types.DisabilityLevel), `gross_employment_income` (money), `irregular_work_reduction` (money), `legal_defence_expenses` (money), `orphan_school_contributions` (money), `passive_rights_deductions` (money), `professional_college_fees` (money), `relocation_period_offset` (optional of integer), `relocation_requires_change_of_residence` (boolean), `requires_assistance_or_reduced_mobility` (boolean), `social_security_contributions` (money), `unemployed_registered_at_employment_office` (boolean), `union_fees` (money)
- internos: `disability_at_least_65` (boolean), `disability_increment` (money), `income_computed_after_art_18_2` (money), `is_disabled` (boolean), `legal_defence_expenses_deductible` (money), `other_expenses_before_limit` (money), `other_expenses_limit` (money), `professional_college_fees_deductible` (money), `relocation_increment` (money), `relocation_period_eligible` (boolean)
- sub-scopes: —
- salidas: `deductible_employment_expenses` (money), `expenses_excluding_other_expenses` (money), `other_deductible_expenses` (money)

**`EmploymentIncomeReduction2022`**

- entradas: `expenses_excluding_other_expenses` (money), `gross_employment_income` (money), `irregular_work_reduction` (money), `non_employment_income_excluding_exempt` (money)
- internos: `bracket_reduction` (money), `income_computed_after_art_18_2` (money), `income_limits_met` (boolean), `net_employment_income_for_reduction` (money)
- sub-scopes: —
- salidas: `employment_income_reduction` (money)

**`NetEmploymentIncome2022`**

- entradas: `deductible_employment_expenses` (money), `employment_income_reduction` (money), `gross_employment_income` (money), `irregular_work_reduction` (money)
- internos: `income_computed_after_art_18_2` (money), `net_employment_income_before_reduction` (money), `reduction_applied` (boolean)
- sub-scopes: —
- salidas: `net_employment_income` (money)

### `Minimo_personal_2022` — `src/lirpf/2022/minimo_personal_2022.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AllowanceGeneratingAscendants2022`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2022), `period_start` (date)
- internos: `ascendants_meeting_art_59_1` (list of Ascendant2022), `ascendants_with_declaration_over_threshold` (list of Ascendant2022), `has_declaration_over_threshold` (boolean)
- sub-scopes: —
- salidas: `allowance_generating_ascendants` (list of Ascendant2022)

**`AllowanceGeneratingDescendants2022`**

- entradas: `accrual_date` (date), `descendants` (list of Descendant2022)
- internos: `descendants_meeting_art_58_1` (list of Descendant2022), `descendants_with_declaration_over_threshold` (list of Descendant2022), `has_declaration_over_threshold` (boolean)
- sub-scopes: —
- salidas: `allowance_generating_descendants` (list of Descendant2022)

**`AscendantsAllowance2022`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2022), `period_start` (date)
- internos: `allowance_generating_ascendants` (list of Ascendant2022), `ascendants_prorated_allowances` (list of decimal)
- sub-scopes: —
- salidas: `ascendants_allowance` (money)

**`DescendantsAllowance2022`**

- entradas: `accrual_date` (date), `descendants` (list of Descendant2022)
- internos: `allowance_generating_descendants` (list of Descendant2022), `first_descendant` (optional of Descendant2022), `first_descendant_allowance` (money), `first_descendant_died` (boolean), `first_descendant_prorated` (decimal), `first_descendant_share` (integer), `following_descendants` (list of Descendant2022), `following_descendants_prorated` (list of decimal), `second_descendant` (optional of Descendant2022), `second_descendant_allowance` (money), `second_descendant_died` (boolean), `second_descendant_prorated` (decimal), `second_descendant_share` (integer), `third_descendant` (optional of Descendant2022), `third_descendant_allowance` (money), `third_descendant_died` (boolean), `third_descendant_prorated` (decimal), `third_descendant_share` (integer), `under_three_increases` (list of money)
- sub-scopes: —
- salidas: `descendants_allowance` (money)

**`DisabilityAllowance2022`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2022), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean), `descendants` (list of Descendant2022), `period_start` (date)
- internos: `allowance_generating_ascendants` (list of Ascendant2022), `allowance_generating_descendants` (list of Descendant2022), `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Ascendant2022), `disability_descendants` (list of Descendant2022)
- sub-scopes: —
- salidas: `ascendants_disability_allowance` (money), `contributor_disability_allowance` (money), `descendants_disability_allowance` (money), `disability_allowance` (money)

**`TaxpayerPersonalAllowance2022`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `taxpayer_personal_allowance` (money)

**`TotalPersonalAndFamilyAllowance2022`**

- entradas: `ascendants_allowance` (money), `descendants_allowance` (money), `disability_allowance` (money), `regional_allowance_adjustment` (money), `taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `state_personal_and_family_allowance` (money), `total_personal_and_family_allowance` (money)

#### Estructuras

**`Ascendant2022`**

- datos: `ascendant_birth_date` (date), `cohabitation_period` (Period), `death_date` (optional of date), `declaration_income` (money), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `non_exempt_annual_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `taxpayers_sharing_minimum` (integer)

**`Descendant2022`**

- datos: `adoption_or_foster_care_increase_period` (boolean), `death_date` (optional of date), `declaration_income` (money), `descendant_birth_date` (date), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `lives_with_taxpayer` (boolean), `non_exempt_annual_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `taxpayers_sharing_minimum` (integer)

### `State_gross_tax_2022` — `src/lirpf/2022/state_gross_tax_2022.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`AbroadTaxScales2022`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `abroad_general_scale` (list of Fiscal_math.ScaleBracket), `abroad_savings_scale` (list of Fiscal_math.ScaleBracket)

**`StateGeneralScale2022`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `minimum_in_general_base` (money), `state_personal_and_family_allowance` (money)
- internos: `art_64_applies` (boolean), `art_64_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_64_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `general_average_tax_rate` (optional of decimal), `general_base_gross_tax` (money), `state_general_scale` (list of Fiscal_math.ScaleBracket)

**`StateGrossTax2022`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: `general_base_scale` (scope `StateGeneralScale2022`), `savings_base_scale` (scope `StateSavingsScale2022`)
- salidas: `general_base_gross_tax` (money), `minimum_in_general_base` (money), `minimum_in_savings_base` (money), `savings_base_gross_tax` (money), `state_gross_tax` (money)

**`StateSavingsScale2022`**

- entradas: `minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: —
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `savings_base_gross_tax` (money), `state_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Employment_net_2023` — `src/lirpf/2023/employment_net_2023.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`DeductibleEmploymentExpenses2023`**

- entradas: `active_worker` (boolean), `disability_level` (Fiscal_types.DisabilityLevel), `gross_employment_income` (money), `irregular_work_reduction` (money), `legal_defence_expenses` (money), `orphan_school_contributions` (money), `passive_rights_deductions` (money), `professional_college_fees` (money), `relocation_period_offset` (optional of integer), `relocation_requires_change_of_residence` (boolean), `requires_assistance_or_reduced_mobility` (boolean), `social_security_contributions` (money), `unemployed_registered_at_employment_office` (boolean), `union_fees` (money)
- internos: `disability_at_least_65` (boolean), `disability_increment` (money), `income_computed_after_art_18_2` (money), `is_disabled` (boolean), `legal_defence_expenses_deductible` (money), `other_expenses_before_limit` (money), `other_expenses_limit` (money), `professional_college_fees_deductible` (money), `relocation_increment` (money), `relocation_period_eligible` (boolean)
- sub-scopes: —
- salidas: `deductible_employment_expenses` (money), `expenses_excluding_other_expenses` (money), `other_deductible_expenses` (money)

**`EmploymentIncomeReduction2023`**

- entradas: `expenses_excluding_other_expenses` (money), `gross_employment_income` (money), `irregular_work_reduction` (money), `non_employment_income_excluding_exempt` (money)
- internos: `bracket_reduction` (money), `income_computed_after_art_18_2` (money), `income_limits_met` (boolean), `net_employment_income_for_reduction` (money)
- sub-scopes: —
- salidas: `employment_income_reduction` (money)

**`NetEmploymentIncome2023`**

- entradas: `deductible_employment_expenses` (money), `employment_income_reduction` (money), `gross_employment_income` (money), `irregular_work_reduction` (money)
- internos: `income_computed_after_art_18_2` (money), `net_employment_income_before_reduction` (money), `reduction_applied` (boolean)
- sub-scopes: —
- salidas: `net_employment_income` (money)

### `Minimo_personal_2023` — `src/lirpf/2023/minimo_personal_2023.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AllowanceGeneratingAscendants2023`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2023), `period_start` (date)
- internos: `ascendants_meeting_art_59_1` (list of Ascendant2023), `ascendants_with_declaration_over_threshold` (list of Ascendant2023), `has_declaration_over_threshold` (boolean)
- sub-scopes: —
- salidas: `allowance_generating_ascendants` (list of Ascendant2023)

**`AllowanceGeneratingDescendants2023`**

- entradas: `accrual_date` (date), `descendants` (list of Descendant2023)
- internos: `descendants_meeting_art_58_1` (list of Descendant2023), `descendants_with_declaration_over_threshold` (list of Descendant2023), `has_declaration_over_threshold` (boolean)
- sub-scopes: —
- salidas: `allowance_generating_descendants` (list of Descendant2023)

**`AscendantsAllowance2023`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2023), `period_start` (date)
- internos: `allowance_generating_ascendants` (list of Ascendant2023), `ascendants_prorated_allowances` (list of decimal)
- sub-scopes: —
- salidas: `ascendants_allowance` (money)

**`DescendantsAllowance2023`**

- entradas: `accrual_date` (date), `descendants` (list of Descendant2023)
- internos: `allowance_generating_descendants` (list of Descendant2023), `first_descendant` (optional of Descendant2023), `first_descendant_allowance` (money), `first_descendant_died` (boolean), `first_descendant_prorated` (decimal), `first_descendant_share` (integer), `following_descendants` (list of Descendant2023), `following_descendants_prorated` (list of decimal), `second_descendant` (optional of Descendant2023), `second_descendant_allowance` (money), `second_descendant_died` (boolean), `second_descendant_prorated` (decimal), `second_descendant_share` (integer), `third_descendant` (optional of Descendant2023), `third_descendant_allowance` (money), `third_descendant_died` (boolean), `third_descendant_prorated` (decimal), `third_descendant_share` (integer), `under_three_increases` (list of money)
- sub-scopes: —
- salidas: `descendants_allowance` (money)

**`DisabilityAllowance2023`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2023), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean), `descendants` (list of Descendant2023), `period_start` (date)
- internos: `allowance_generating_ascendants` (list of Ascendant2023), `allowance_generating_descendants` (list of Descendant2023), `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Ascendant2023), `disability_descendants` (list of Descendant2023)
- sub-scopes: —
- salidas: `ascendants_disability_allowance` (money), `contributor_disability_allowance` (money), `descendants_disability_allowance` (money), `disability_allowance` (money)

**`TaxpayerPersonalAllowance2023`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `taxpayer_personal_allowance` (money)

**`TotalPersonalAndFamilyAllowance2023`**

- entradas: `ascendants_allowance` (money), `descendants_allowance` (money), `disability_allowance` (money), `regional_allowance_adjustment` (money), `taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `state_personal_and_family_allowance` (money), `total_personal_and_family_allowance` (money)

#### Estructuras

**`Ascendant2023`**

- datos: `ascendant_birth_date` (date), `cohabitation_period` (Period), `death_date` (optional of date), `declaration_income` (money), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `non_exempt_annual_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `taxpayers_sharing_minimum` (integer)

**`Descendant2023`**

- datos: `adoption_or_foster_care_increase_period` (boolean), `death_date` (optional of date), `declaration_income` (money), `descendant_birth_date` (date), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `lives_with_taxpayer` (boolean), `non_exempt_annual_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `taxpayers_sharing_minimum` (integer)

### `State_gross_tax_2023` — `src/lirpf/2023/state_gross_tax_2023.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`AbroadTaxScales2023`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `abroad_general_scale` (list of Fiscal_math.ScaleBracket), `abroad_savings_scale` (list of Fiscal_math.ScaleBracket)

**`StateGeneralScale2023`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `minimum_in_general_base` (money), `state_personal_and_family_allowance` (money)
- internos: `art_64_applies` (boolean), `art_64_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_64_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `general_average_tax_rate` (optional of decimal), `general_base_gross_tax` (money), `state_general_scale` (list of Fiscal_math.ScaleBracket)

**`StateGrossTax2023`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: `general_base_scale` (scope `StateGeneralScale2023`), `savings_base_scale` (scope `StateSavingsScale2023`)
- salidas: `general_base_gross_tax` (money), `minimum_in_general_base` (money), `minimum_in_savings_base` (money), `savings_base_gross_tax` (money), `state_gross_tax` (money)

**`StateSavingsScale2023`**

- entradas: `minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: —
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `savings_base_gross_tax` (money), `state_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Employment_net_2024` — `src/lirpf/2024/employment_net_2024.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`DeductibleEmploymentExpenses2024`**

- entradas: `active_worker` (boolean), `disability_level` (Fiscal_types.DisabilityLevel), `gross_employment_income` (money), `irregular_work_reduction` (money), `legal_defence_expenses` (money), `orphan_school_contributions` (money), `passive_rights_deductions` (money), `professional_college_fees` (money), `relocation_period_offset` (optional of integer), `relocation_requires_change_of_residence` (boolean), `requires_assistance_or_reduced_mobility` (boolean), `social_security_contributions` (money), `unemployed_registered_at_employment_office` (boolean), `union_fees` (money)
- internos: `disability_at_least_65` (boolean), `disability_increment` (money), `income_computed_after_art_18_2` (money), `is_disabled` (boolean), `legal_defence_expenses_deductible` (money), `other_expenses_before_limit` (money), `other_expenses_limit` (money), `professional_college_fees_deductible` (money), `relocation_increment` (money), `relocation_period_eligible` (boolean)
- sub-scopes: —
- salidas: `deductible_employment_expenses` (money), `expenses_excluding_other_expenses` (money), `other_deductible_expenses` (money)

**`EmploymentIncomeReduction2024`**

- entradas: `expenses_excluding_other_expenses` (money), `gross_employment_income` (money), `irregular_work_reduction` (money), `non_employment_income_excluding_exempt` (money)
- internos: `bracket_reduction` (money), `income_computed_after_art_18_2` (money), `income_limits_met` (boolean), `net_employment_income_for_reduction` (money)
- sub-scopes: —
- salidas: `employment_income_reduction` (money)

**`NetEmploymentIncome2024`**

- entradas: `deductible_employment_expenses` (money), `employment_income_reduction` (money), `gross_employment_income` (money), `irregular_work_reduction` (money)
- internos: `income_computed_after_art_18_2` (money), `net_employment_income_before_reduction` (money), `reduction_applied` (boolean)
- sub-scopes: —
- salidas: `net_employment_income` (money)

### `Minimo_personal_2024` — `src/lirpf/2024/minimo_personal_2024.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AllowanceGeneratingAscendants2024`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2024), `period_start` (date)
- internos: `ascendants_meeting_art_59_1` (list of Ascendant2024), `ascendants_with_declaration_over_threshold` (list of Ascendant2024), `has_declaration_over_threshold` (boolean)
- sub-scopes: —
- salidas: `allowance_generating_ascendants` (list of Ascendant2024)

**`AllowanceGeneratingDescendants2024`**

- entradas: `accrual_date` (date), `descendants` (list of Descendant2024)
- internos: `descendants_meeting_art_58_1` (list of Descendant2024), `descendants_with_declaration_over_threshold` (list of Descendant2024), `has_declaration_over_threshold` (boolean)
- sub-scopes: —
- salidas: `allowance_generating_descendants` (list of Descendant2024)

**`AscendantsAllowance2024`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2024), `period_start` (date)
- internos: `allowance_generating_ascendants` (list of Ascendant2024), `ascendants_prorated_allowances` (list of decimal)
- sub-scopes: —
- salidas: `ascendants_allowance` (money)

**`DescendantsAllowance2024`**

- entradas: `accrual_date` (date), `descendants` (list of Descendant2024)
- internos: `allowance_generating_descendants` (list of Descendant2024), `first_descendant` (optional of Descendant2024), `first_descendant_allowance` (money), `first_descendant_died` (boolean), `first_descendant_prorated` (decimal), `first_descendant_share` (integer), `following_descendants` (list of Descendant2024), `following_descendants_prorated` (list of decimal), `second_descendant` (optional of Descendant2024), `second_descendant_allowance` (money), `second_descendant_died` (boolean), `second_descendant_prorated` (decimal), `second_descendant_share` (integer), `third_descendant` (optional of Descendant2024), `third_descendant_allowance` (money), `third_descendant_died` (boolean), `third_descendant_prorated` (decimal), `third_descendant_share` (integer), `under_three_increases` (list of money)
- sub-scopes: —
- salidas: `descendants_allowance` (money)

**`DisabilityAllowance2024`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2024), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean), `descendants` (list of Descendant2024), `period_start` (date)
- internos: `allowance_generating_ascendants` (list of Ascendant2024), `allowance_generating_descendants` (list of Descendant2024), `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Ascendant2024), `disability_descendants` (list of Descendant2024)
- sub-scopes: —
- salidas: `ascendants_disability_allowance` (money), `contributor_disability_allowance` (money), `descendants_disability_allowance` (money), `disability_allowance` (money)

**`TaxpayerPersonalAllowance2024`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `taxpayer_personal_allowance` (money)

**`TotalPersonalAndFamilyAllowance2024`**

- entradas: `ascendants_allowance` (money), `descendants_allowance` (money), `disability_allowance` (money), `regional_allowance_adjustment` (money), `taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `state_personal_and_family_allowance` (money), `total_personal_and_family_allowance` (money)

#### Estructuras

**`Ascendant2024`**

- datos: `ascendant_birth_date` (date), `cohabitation_period` (Period), `death_date` (optional of date), `declaration_income` (money), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `non_exempt_annual_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `taxpayers_sharing_minimum` (integer)

**`Descendant2024`**

- datos: `adoption_or_foster_care_increase_period` (boolean), `death_date` (optional of date), `declaration_income` (money), `descendant_birth_date` (date), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `lives_with_taxpayer` (boolean), `non_exempt_annual_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `taxpayers_sharing_minimum` (integer)

### `State_gross_tax_2024` — `src/lirpf/2024/state_gross_tax_2024.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`AbroadTaxScales2024`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `abroad_general_scale` (list of Fiscal_math.ScaleBracket), `abroad_savings_scale` (list of Fiscal_math.ScaleBracket)

**`StateGeneralScale2024`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `minimum_in_general_base` (money), `state_personal_and_family_allowance` (money)
- internos: `art_64_applies` (boolean), `art_64_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_64_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `general_average_tax_rate` (optional of decimal), `general_base_gross_tax` (money), `state_general_scale` (list of Fiscal_math.ScaleBracket)

**`StateGrossTax2024`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: `general_base_scale` (scope `StateGeneralScale2024`), `savings_base_scale` (scope `StateSavingsScale2024`)
- salidas: `general_base_gross_tax` (money), `minimum_in_general_base` (money), `minimum_in_savings_base` (money), `savings_base_gross_tax` (money), `state_gross_tax` (money)

**`StateSavingsScale2024`**

- entradas: `minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: —
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `savings_base_gross_tax` (money), `state_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Capital_gains_exemptions_2025` — `src/lirpf/2025/capital_gains_exemptions_2025.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`AbatementCoefficientsDT92025`**

- entradas: `asset_type` (DT9AssetType2025), `pre_2006_gain` (money), `previous_transmissions_value_from_2015` (money), `transmission_value` (money), `years_of_prior_holding` (integer)
- internos: `abatement_percentage` (decimal), `accumulated_transmission_value` (money), `annual_abatement_percentage` (decimal), `full_abatement_holding_years` (integer), `protected_pre_2006_gain` (money)
- sub-scopes: —
- salidas: `abatement_amount` (money), `applied_abatement_percentage` (decimal), `protected_transmission_value` (money), `taxable_pre_2006_gain` (money)

**`NetCapitalGainsAndLosses2025`**

- entradas: `abatement_amount` (money), `computed_capital_gain_or_loss` (money), `over65_annuity_reinvestment_exemption` (money), `primary_residence_exemption` (money), `primary_residence_reinvestment_exemption` (money), `startup_reinvestment_exemption` (money), `unjustified_capital_gain` (money)
- internos: `total_savings_exemptions` (money)
- sub-scopes: —
- salidas: `general_capital_gain_or_loss` (money), `savings_capital_gain_or_loss` (money)

**`Over65AnnuityReinvestment2025`**

- entradas: `annuity_conditions_met` (boolean), `annuity_rights_advanced` (boolean), `capital_gain` (money), `previous_reinvested_amount` (money), `reinvested_amount` (money), `taxpayer_age` (integer), `total_amount_obtained` (money)
- internos: `annuity_conditions_failed` (boolean), `maximum_reinvestment_amount` (money)
- sub-scopes: —
- salidas: `available_reinvestment_amount` (money), `eligible_reinvested_amount` (money), `exempt_capital_gain` (money)

**`PrimaryResidenceReinvestment2025`**

- entradas: `capital_gain` (money), `new_home_is_primary_residence` (boolean), `outstanding_loan_principal` (money), `reinvested_amount` (money), `reinvestment_within_two_years` (boolean), `third_party_financing_used` (boolean), `transmission_value` (money)
- internos: `legal_conditions_failed` (boolean), `legal_conditions_met` (boolean)
- sub-scopes: —
- salidas: `exempt_capital_gain` (money), `total_amount_obtained` (money)

**`StartupReinvestmentExemption2025`**

- entradas: `capital_gain` (money), `homogeneous_securities_acquired` (boolean), `reinvested_amount` (money), `reinvestment_within_one_year` (boolean), `retained_homogeneous_securities_capital_gain` (money), `total_amount_obtained` (money), `transmitted_to_related_party` (boolean)
- internos: `reinvestment_period_expired` (boolean)
- sub-scopes: —
- salidas: `eligible_capital_gain` (money), `exempt_capital_gain` (money)

**`UnjustifiedCapitalGain2025`**

- entradas: `assets_or_rights_value` (money), `nonexistent_liabilities_amount` (money), `title_proven_before_prescription_period` (boolean)
- internos: —
- sub-scopes: —
- salidas: `unjustified_capital_gain` (money)

#### Enumeraciones

**`DT9AssetType2025`**

- variantes: `RealEstate`, `ListedShares`, `OtherAssets`

### `Capital_gains_rules_2025` — `src/lirpf/2025/capital_gains_rules_2025.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`CapitalGainOrLoss2025`**

- entradas: `acquisition_amount` (money), `acquisition_expenses_and_taxes` (money), `acquisition_market_value` (money), `acquisition_title` (TransferTitle2025), `amortizations` (money), `asset_kind` (CapitalAssetKind2025), `independent_parties_price_evidence` (boolean), `investment_and_improvement_costs` (money), `is_transmission` (boolean), `isd_acquisition_value` (money), `isd_transmission_value` (money), `net_equity_value` (money), `normal_market_value` (money), `quotation_value` (money), `three_year_average_results` (money), `transmission_amount` (money), `transmission_expenses_and_taxes` (money), `transmission_title` (TransferTitle2025)
- internos: `acquisition_value` (money), `capitalized_three_year_average` (money), `gross_transmission_value` (money), `real_acquisition_amount` (money), `real_transmission_amount` (money), `transmission_value` (money), `transmission_value_floor` (money)
- sub-scopes: —
- salidas: `acquirer_acquisition_amount` (optional of money), `capital_gain_or_loss` (money)

**`Over65PrimaryResidenceExemption2025`**

- entradas: `capital_gain_or_loss` (money), `dependency_situation` (DependencySituation2025), `is_primary_residence` (boolean), `taxpayer_age` (integer)
- internos: `age_requirement_met` (boolean), `dependency_requirement_met` (boolean)
- sub-scopes: —
- salidas: `exempt_capital_gain` (money)

**`WashSaleLossBlock2025`**

- entradas: `asset_kind` (CapitalAssetKind2025), `capital_gain_or_loss` (money), `homogeneous_acquisition_date` (optional of date), `reacquisition_date` (optional of date), `transfer_date` (date)
- internos: `is_loss` (boolean), `listed_homogeneous_values_within_two_months` (boolean), `reacquired_within_following_year` (boolean), `unlisted_homogeneous_values_within_one_year` (boolean)
- sub-scopes: —
- salidas: `computed_capital_gain_or_loss` (money), `deferred_capital_loss` (money)

#### Enumeraciones

**`CapitalAssetKind2025`**

- variantes: `ListedSecurity`, `UnlistedSecurity`, `OtherAsset`

**`DependencySituation2025`**

- variantes: `NotDependent`, `ModerateDependency`, `SevereDependency`, `MajorDependency`

**`TransferTitle2025`**

- variantes: `Onerous`, `Lucrative`

### `Differential_deductions_2025` — `src/lirpf/2025/differential_deductions_2025.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`DisabledRelativeDeduction2025`**

- entradas: `contributions_limit_applies` (boolean), `relative` (DisabledRelative2025)
- internos: `computed_deduction` (money), `limit_shortens_deduction` (boolean), `requirements_met` (boolean), `requirements_not_met` (boolean)
- sub-scopes: —
- salidas: `deduction` (money)

**`DisabledSpouseDeduction2025`**

- entradas: `contributions_limit_applies` (boolean), `spouse` (DisabledSpouse2025)
- internos: `computed_deduction` (money), `income_within_limit` (boolean), `limit_shortens_deduction` (boolean), `requirements_met` (boolean), `requirements_not_met` (boolean)
- sub-scopes: —
- salidas: `deduction` (money)

**`InternationalDoubleTaxation2025`**

- entradas: `foreign_income` (money), `foreign_tax_paid` (money), `income_type_gross_tax` (money), `net_tax_liability` (money), `positive_income_components` (money), `taxable_base` (money), `total_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `effective_average_tax_rate` (optional of decimal), `effective_rate_limit` (money), `foreign_taxed_taxable_base` (money), `international_double_taxation_deduction` (money)

**`LargeFamilyAndDisabilityDeduction2025`**

- entradas: `advance_payment_received` (money), `advance_payment_requested` (boolean), `disabled_relatives` (list of DisabledRelative2025), `disabled_spouse` (optional of DisabledSpouse2025), `large_family_situations` (list of LargeFamilySituation2025), `performs_registered_activity` (boolean), `receives_seventh_paragraph_benefits` (boolean)
- internos: `activity_or_benefit_requirement_met` (boolean), `activity_or_benefit_requirement_not_met` (boolean), `contributions_limit_applies` (boolean)
- sub-scopes: —
- salidas: `disabled_ascendants_deduction` (money), `disabled_descendants_deduction` (money), `disabled_spouse_deduction` (money), `large_family_and_disability_deduction` (money), `large_family_and_disability_deduction_against_final_tax_due` (money), `large_family_deduction` (money)

**`LargeFamilyDeduction2025`**

- entradas: `contributions_limit_applies` (boolean), `situation` (LargeFamilySituation2025)
- internos: `children_exceeding_minimum_increment` (money), `limit_shortens_base_amount` (boolean), `limited_base_amount` (money), `proportional_base_amount` (money), `requirements_met` (boolean), `requirements_not_met` (boolean), `special_category_increment` (money)
- sub-scopes: —
- salidas: `deduction` (money)

**`MaternityDeduction2025`**

- entradas: `accrual_date` (date), `advance_payment_received` (money), `advance_payment_requested` (boolean), `children` (list of MaternityChild2025)
- internos: `children_generating_maternity_deduction` (list of MaternityChild2025), `children_meeting_requirements_except_age` (list of MaternityChild2025)
- sub-scopes: —
- salidas: `maternity_custody_increment` (money), `maternity_deduction` (money), `maternity_deduction_against_final_tax_due` (money), `total_maternity_deduction` (money)

#### Estructuras

**`DisabledRelative2025`**

- datos: `disability_level` (Fiscal_types.DisabilityLevel), `entitled_to_family_minimum` (boolean), `months_meeting_requirements` (integer), `relative_kind` (DisabledRelativeKind2025), `social_security_contributions` (money), `taxpayers_sharing_deduction` (integer)

**`DisabledSpouse2025`**

- datos: `months_meeting_requirements` (integer), `social_security_contributions` (money), `spouse_disability_level` (Fiscal_types.DisabilityLevel), `spouse_generates_disability_relative_deduction` (boolean), `spouse_legally_separated` (boolean), `spouse_non_exempt_annual_income` (money), `taxpayers_sharing_deduction` (integer)

**`LargeFamilySituation2025`**

- datos: `children_exceeding_minimum_number` (integer), `large_family_member` (boolean), `months_meeting_requirements` (integer), `separated_or_unmarried_ascendant_with_two_children` (boolean), `social_security_contributions` (money), `special_category` (boolean), `taxpayers_sharing_deduction` (integer)

**`MaternityChild2025`**

- datos: `custody_expense_months` (integer), `custody_expenses` (money), `entitled_to_descendants_minimum` (boolean), `entitlement_start_date` (date), `months_with_entitlement` (integer), `social_security_registered_at_birth` (boolean), `social_security_registered_later_with_30_days` (boolean), `taxpayers_sharing_deduction` (integer), `unemployment_benefit_at_birth` (boolean)

#### Enumeraciones

**`DisabledRelativeKind2025`**

- variantes: `Descendant`, `Ascendant`

### `Employment_gross_2025` — `src/lirpf/2025/employment_gross_2025.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`GrossEmploymentIncome2025`**

- entradas: `in_kind_income` (money), `monetary_compensations` (money), `reclassified_as_business_income` (boolean), `taxable_travel_and_subsistence_allowances` (money)
- internos: `total_compensations` (money)
- sub-scopes: —
- salidas: `gross_employment_income` (money)

**`InKindValuation2025`**

- entradas: `acquisition_value` (money), `administration_checked_value` (money), `amount_satisfied_by_payer` (money), `catastral_value` (money), `catastral_value_available` (boolean), `catastral_value_revised_last_ten_years` (boolean), `company_is_emerging_startup` (boolean), `income_class` (InKindEmploymentIncomeClass2025), `insured_disabled_persons` (integer), `insured_persons` (integer), `interest_paid` (money), `legal_interest_amount` (money), `meal_allowance_days` (integer), `offer_extended_to_all_employees` (boolean), `owns_over_five_percent_of_company` (boolean), `payer_delivers_cash_to_acquire_the_goods` (boolean), `payer_is_usual_provider` (boolean), `public_offer_price` (money), `remaining_employment_compensations` (money), `vehicle_acquisition_cost` (money), `vehicle_market_value_as_new` (money), `vehicle_owned_by_payer` (boolean), `vehicle_valuation_reduction_rate` (decimal), `withholding_on_account` (money), `withholding_repercutido_to_recipient` (boolean)
- internos: `catastral_base_amount` (decimal), `catastral_value_percentage` (decimal), `company_shares_exempt_limit` (money), `health_insurance_exempt_limit` (money), `housing_valuation` (money), `statutory_exempt_amount` (money), `vehicle_use_base` (money), `vehicle_valuation` (money)
- sub-scopes: —
- salidas: `exempt_amount` (money), `gross_value` (money), `taxable_in_kind_income` (money), `valuation_amount` (money)

**`IrregularWorkReduction2025`**

- entradas: `article_17_2_a_benefit` (boolean), `derives_from_termination_of_employment_or_mercantile_relationship` (boolean), `employer_contributions_imputed_reducing_tax_base` (boolean), `generation_period_over_two_years` (boolean), `gross_amount` (money), `imputed_in_single_tax_period` (boolean), `invalidity_benefit` (boolean), `is_article_17_2_a_1_or_2_benefit` (boolean), `more_than_two_years_since_first_contribution` (boolean), `notoriously_irregular_in_time` (boolean), `paid_as_income_stream` (boolean), `received_in_capital_form` (boolean), `reduction_applied_in_previous_five_tax_periods` (boolean)
- internos: `eligible_capital_benefit_art_18_3` (boolean), `eligible_irregular_income_art_18_2` (boolean), `generation_period_allows_reduction` (boolean), `qualifies_as_irregular_income` (boolean), `reduction_base_cap` (money)
- sub-scopes: —
- salidas: `irregular_work_reduction` (money)

#### Enumeraciones

**`InKindEmploymentIncomeClass2025`**

- variantes: `PayerOwnedHousing`, `RentedHousing`, `VehicleDelivery`, `VehicleUse`, `SubsidisedLoan`, `PayerCost`, `CompanyCanteen`, `HealthInsurance`, `PublicTransportCard`, `CompanyShares`, `TrainingNotInKind`, `AccidentInsuranceNotInKind`

### `Employment_net_2025` — `src/lirpf/2025/employment_net_2025.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`DeductibleEmploymentExpenses2025`**

- entradas: `active_worker` (boolean), `disability_level` (Fiscal_types.DisabilityLevel), `gross_employment_income` (money), `irregular_work_reduction` (money), `legal_defence_expenses` (money), `orphan_school_contributions` (money), `passive_rights_deductions` (money), `professional_college_fees` (money), `relocation_period_offset` (optional of integer), `relocation_requires_change_of_residence` (boolean), `requires_assistance_or_reduced_mobility` (boolean), `social_security_contributions` (money), `unemployed_registered_at_employment_office` (boolean), `union_fees` (money)
- internos: `disability_at_least_65` (boolean), `disability_increment` (money), `income_computed_after_art_18_2` (money), `is_disabled` (boolean), `legal_defence_expenses_deductible` (money), `other_expenses_before_limit` (money), `other_expenses_limit` (money), `professional_college_fees_deductible` (money), `relocation_increment` (money), `relocation_period_eligible` (boolean)
- sub-scopes: —
- salidas: `deductible_employment_expenses` (money), `expenses_excluding_other_expenses` (money), `other_deductible_expenses` (money)

**`EmploymentIncomeReduction2025`**

- entradas: `expenses_excluding_other_expenses` (money), `gross_employment_income` (money), `irregular_work_reduction` (money), `non_employment_income_excluding_exempt` (money)
- internos: `bracket_reduction` (money), `income_computed_after_art_18_2` (money), `income_limits_met` (boolean), `net_employment_income_for_reduction` (money)
- sub-scopes: —
- salidas: `employment_income_reduction` (money)

**`NetEmploymentIncome2025`**

- entradas: `deductible_employment_expenses` (money), `employment_income_reduction` (money), `gross_employment_income` (money), `irregular_work_reduction` (money)
- internos: `income_computed_after_art_18_2` (money), `net_employment_income_before_reduction` (money), `reduction_applied` (boolean)
- sub-scopes: —
- salidas: `net_employment_income` (money)

### `Exemptions_and_accrual_2025` — `src/lirpf/2025/exemptions_and_accrual_2025.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ForeignWorkExemption2025`**

- entradas: `annual_fixed_employment_income` (money), `days_abroad` (integer), `days_in_year` (integer), `excess_regime_applies` (boolean), `specific_foreign_services_income` (money), `taxed_abroad_on_identical_or_analogous_tax` (boolean), `works_for_non_resident_entity` (boolean)
- internos: `requirements_met` (boolean), `requirements_not_met` (boolean)
- sub-scopes: —
- salidas: `foreign_work_exempt_income` (money), `foreign_work_income` (money), `foreign_work_taxable_income` (money), `prorated_foreign_income` (money)

**`GeneralExemptions2025`**

- entradas: `accident_insurance_damages_income` (money), `accident_insurance_premiums_deductible` (boolean), `burial_expenses_incurred` (money), `burial_income` (money), `damages_recognised_amount` (money), `damages_recognised_income` (money), `damages_valuation_system_amount` (money), `income_subject_to_inheritance_and_gift_tax` (boolean), `mediated_damages_income` (money), `mediation_requirements_met` (boolean), `minimum_income_support_income` (money), `other_article_7_exempt_income` (money), `protected_assets_income` (money), `public_income_indicator` (money)
- internos: `exempt_accident_insurance_damages` (money), `exempt_legally_recognised_damages` (money), `exempt_mediated_damages` (money), `mediation_requirements_not_met` (boolean)
- sub-scopes: —
- salidas: `exempt_burial_income` (money), `exempt_damages_income` (money), `exempt_minimum_income_support_income` (money), `exempt_protected_assets_income` (money), `general_exempt_income` (money), `income_subject_to_irpf` (boolean)

**`LibertyAndDependencyExemptions2025`**

- entradas: `dependency_care_public_benefits_income` (money), `liberty_deprivation_compensation_income` (money)
- internos: —
- sub-scopes: —
- salidas: `exempt_dependency_care_public_benefits_income` (money), `exempt_liberty_deprivation_compensation_income` (money), `liberty_and_dependency_exempt_income` (money)

**`SeveranceExemption2025`**

- entradas: `improper_dismissal_mandatory_amount` (money), `is_collective_or_objective_dismissal` (boolean), `mandatory_severance_amount` (money), `resumed_service_with_same_or_linked_employer` (boolean), `severance_paid` (money)
- internos: `statutory_exempt_limit` (money)
- sub-scopes: —
- salidas: `exempt_severance_income` (money), `severance_exemption_limit` (money), `taxable_severance_income` (money)

**`TemporalImputation2025`**

- entradas: `capital_gain_alteration_date` (date), `deceased_on` (optional of date), `delivery_date` (date), `employment_or_capital_income_due_date` (date), `is_capital_gain_or_loss` (boolean), `judicial_resolution_final_date` (date), `judicial_resolution_pending` (boolean), `last_installment_due_date` (date), `loses_contributor_status` (boolean), `public_aid_capital_gain` (boolean), `public_aid_collection_date` (date), `received_in_later_tax_period` (boolean), `tax_year` (integer)
- internos: `has_deceased` (boolean)
- sub-scopes: `period` (scope `Fiscal_types.TaxPeriod`)
- salidas: `complementary_self_assessment_required` (boolean), `imputation_date` (date), `imputation_within_tax_period` (boolean), `imputed_tax_year` (integer), `installment_price_deferral_exceeds_one_year` (boolean), `pending_income_imputed_to_final_period` (boolean)

### `Filing_obligation_and_modelo100_2025` — `src/lirpf/2025/filing_obligation_and_modelo100_2025.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`FilingObligation2025`**

- entradas: `base_reducing_contributions_made` (boolean), `compensatory_pension_or_food_annuities_received` (boolean), `employment_from_more_than_one_payer` (boolean), `employment_income_subject_to_fixed_withholding_rate` (boolean), `employment_payer_not_obliged_to_withhold` (boolean), `entitled_to_international_double_taxation_deduction` (boolean), `gross_employment_income` (money), `imputed_real_estate_and_non_withheld_income_amount` (money), `movable_capital_and_withheld_gains_amount` (money), `net_capital_loss_amount` (money), `obtains_imputed_income` (boolean), `obtains_income_outside_art_96_2_letters` (boolean), `only_passive_benefits_with_special_withholding_procedure` (boolean), `registered_in_reta_or_rem` (boolean), `requests_refund_of_payments_on_account` (boolean), `second_and_rest_payers_amount` (money), `total_gross_income` (money)
- internos: `always_obliged_case_met` (boolean), `income_and_losses_within_joint_limits` (boolean), `income_within_art_96_2_letter_limits` (boolean), `reduced_employment_income_limit_applies` (boolean)
- sub-scopes: —
- salidas: `applicable_employment_income_limit` (money), `filing_obligation` (boolean), `filing_required_to_request_refund` (boolean), `must_file` (boolean)

**`Modelo100StateReturn2025`**

- entradas: `international_double_taxation_deduction` (money), `other_differential_deductions` (money), `payments_on_account` (money), `regional_net_tax_liability` (money), `state_net_tax_liability` (money), `withholdings` (money)
- internos: `total_differential_deductions` (money), `total_net_tax_liability` (money), `total_payments_on_account` (money)
- sub-scopes: —
- salidas: `amount_due` (money), `differential_tax` (money), `refund_amount` (money), `total_liquid_tax` (money)

### `Imputed_income_2025` — `src/lirpf/2025/imputed_income_2025.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`ImageRightsAndCFC2025`**

- entradas: `accredited_group_means_or_valid_economic_motives` (boolean), `employment_income_from_paying_entity` (money), `employment_relationship_with_paying_entity` (boolean), `entity_has_material_and_personal_means` (boolean), `entity_participation` (decimal), `eu_or_eea_entity_with_accredited_activity_or_iic` (boolean), `image_rights_ceded_or_authorised` (boolean), `image_rights_consideration_obtained_by_taxpayer` (money), `image_rights_consideration_obtained_while_taxpayer` (boolean), `image_rights_consideration_paid_by_entity` (money), `image_rights_obtained_by_employer_or_related_entity` (boolean), `image_rights_payment_on_account` (money), `non_resident_entity_total_income` (money), `participation_in_results` (decimal), `positive_income_from_source_art_91_3_i` (money), `positive_income_from_sources_art_91_3` (money), `taxes_due_under_corporate_tax_rules` (money), `taxes_paid_by_non_resident_entity` (money)
- internos: `cfc_de_minimis_not_exceeded` (boolean), `cfc_imputable_base` (money), `cfc_imputation_applies` (boolean), `cfc_imputation_not_applicable` (boolean), `cfc_shareholding_condition_met` (boolean), `cfc_taxation_condition_met` (boolean), `cfc_total_income_imputation` (boolean), `deductible_image_rights_consideration` (money), `image_rights_conditions_met` (boolean), `image_rights_conditions_not_met` (boolean), `image_rights_employment_income_threshold_met` (boolean)
- sub-scopes: —
- salidas: `cfc_imputed_income` (money), `image_rights_imputed_income` (money)

**`ImputedRealEstateIncome2025`**

- entradas: `acquisition_or_consideration_value` (money), `affected_to_economic_activity` (boolean), `cadastral_value` (optional of money), `cadastral_value_notified` (boolean), `generates_capital_income` (boolean), `imputed_days` (integer), `is_habitual_dwelling` (boolean), `is_non_built_land` (boolean), `is_rustic_estate_with_non_essential_constructions` (boolean), `is_shared_use_right` (boolean), `is_urban_estate` (boolean), `periods_since_collective_valuation_in_force` (optional of integer), `shared_use_right_acquisition_price` (money), `shared_use_right_annual_days` (integer), `tax_period_days` (integer), `under_construction_or_not_susceptible_of_use` (boolean), `value_verified_by_administration` (money)
- internos: `cadastral_value_missing` (boolean), `collective_valuation_in_force` (boolean), `day_share` (decimal), `imputable_estate` (boolean), `imputation_base` (money), `imputation_days` (integer), `imputation_rate` (decimal), `imputed_income_coefficient` (decimal), `non_imputable_estate` (boolean), `reference_cadastral_value` (money), `shared_use_right_within_two_weeks` (boolean)
- sub-scopes: —
- salidas: `imputed_real_estate_income` (money)

**`IncomeAttributionRegime2025`**

- entradas: `attribution_pacts_recorded` (boolean), `country_has_convention_with_information_exchange_clause` (boolean), `entity_total_income` (money), `exercises_economic_activity` (boolean), `foreign_negative_income` (money), `foreign_positive_income` (money), `is_agrarian_transformation_company` (boolean), `is_income_attribution_entity` (boolean), `members_count` (integer), `pact_attribution_share` (decimal), `withholding_on_entity_income` (money)
- internos: `equal_attribution_required` (boolean), `equal_attribution_share` (decimal), `foreign_negative_income_limit_applies` (boolean), `information_return_exempted` (boolean), `regime_not_applicable` (boolean)
- sub-scopes: —
- salidas: `attributed_income` (money), `attribution_share` (decimal), `computable_foreign_income` (money), `income_attribution_applies` (boolean), `information_return_required` (boolean), `member_withholding_share` (money)

### `Joint_filing_2025` — `src/lirpf/2025/joint_filing_2025.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`FamilyUnitEligibility2025`**

- entradas: `all_members_are_taxpayers` (boolean), `belongs_to_another_family_unit` (boolean), `children` (list of FamilyUnitChild2025), `joint_filing_option_expressed` (boolean), `legally_separated` (boolean), `marital_bond` (boolean), `no_declaration_filed` (boolean), `option_not_manifested_within_10_days_of_requirement` (boolean), `some_member_files_individually` (boolean)
- internos: `children_of_parent_and_children_modality` (list of FamilyUnitChild2025), `parent_and_children_modality_available` (boolean), `single_family_unit_membership` (boolean), `spouses_modality_available` (boolean)
- sub-scopes: —
- salidas: `children_meeting_rule_1_requirements` (list of FamilyUnitChild2025), `family_unit_modality` (FamilyUnitModality2025), `filing_mode` (Fiscal_types.FilingMode), `may_file_jointly` (boolean)

**`JointFilingReduction2025`**

- entradas: `family_unit_modality` (FamilyUnitModality2025), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `lives_with_parent_of_a_member_child` (boolean), `savings_tax_base` (money)
- internos: `reduction_remaining` (money)
- sub-scopes: —
- salidas: `general_tax_base_after_joint_filing_reduction` (money), `joint_filing_reduction` (money), `reduction_applied_to_general_base` (money), `reduction_applied_to_savings_base` (money), `savings_tax_base_after_joint_filing_reduction` (money)

#### Estructuras

**`FamilyUnitChild2025`**

- datos: `cohabits_with_taxpayer` (boolean), `is_minor` (boolean), `judicially_incapacitated` (boolean), `lives_independently_with_parental_consent` (boolean), `subject_to_prorogued_or_rehabilitated_parental_authority` (boolean)

#### Enumeraciones

**`FamilyUnitModality2025`**

- variantes: `SpousesModality`, `ParentAndChildrenModality`, `NotInFamilyUnit`

### `Minimo_personal_2025` — `src/lirpf/2025/minimo_personal_2025.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AllowanceGeneratingAscendants2025`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2025), `period_start` (date)
- internos: `ascendants_meeting_art_59_1` (list of Ascendant2025), `ascendants_with_declaration_over_threshold` (list of Ascendant2025), `has_declaration_over_threshold` (boolean)
- sub-scopes: —
- salidas: `allowance_generating_ascendants` (list of Ascendant2025)

**`AllowanceGeneratingDescendants2025`**

- entradas: `accrual_date` (date), `descendants` (list of Descendant2025)
- internos: `descendants_meeting_art_58_1` (list of Descendant2025), `descendants_with_declaration_over_threshold` (list of Descendant2025), `has_declaration_over_threshold` (boolean)
- sub-scopes: —
- salidas: `allowance_generating_descendants` (list of Descendant2025)

**`AscendantsAllowance2025`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2025), `period_start` (date)
- internos: `allowance_generating_ascendants` (list of Ascendant2025), `ascendants_prorated_allowances` (list of decimal)
- sub-scopes: —
- salidas: `ascendants_allowance` (money)

**`DescendantsAllowance2025`**

- entradas: `accrual_date` (date), `descendants` (list of Descendant2025)
- internos: `allowance_generating_descendants` (list of Descendant2025), `first_descendant` (optional of Descendant2025), `first_descendant_allowance` (money), `first_descendant_died` (boolean), `first_descendant_prorated` (decimal), `first_descendant_share` (integer), `following_descendants` (list of Descendant2025), `following_descendants_prorated` (list of decimal), `second_descendant` (optional of Descendant2025), `second_descendant_allowance` (money), `second_descendant_died` (boolean), `second_descendant_prorated` (decimal), `second_descendant_share` (integer), `third_descendant` (optional of Descendant2025), `third_descendant_allowance` (money), `third_descendant_died` (boolean), `third_descendant_prorated` (decimal), `third_descendant_share` (integer), `under_three_increases` (list of money)
- sub-scopes: —
- salidas: `descendants_allowance` (money)

**`DisabilityAllowance2025`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant2025), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean), `descendants` (list of Descendant2025), `period_start` (date)
- internos: `allowance_generating_ascendants` (list of Ascendant2025), `allowance_generating_descendants` (list of Descendant2025), `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Ascendant2025), `disability_descendants` (list of Descendant2025)
- sub-scopes: —
- salidas: `ascendants_disability_allowance` (money), `contributor_disability_allowance` (money), `descendants_disability_allowance` (money), `disability_allowance` (money)

**`TaxpayerPersonalAllowance2025`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `taxpayer_personal_allowance` (money)

**`TotalPersonalAndFamilyAllowance2025`**

- entradas: `ascendants_allowance` (money), `descendants_allowance` (money), `disability_allowance` (money), `regional_allowance_adjustment` (money), `taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `state_personal_and_family_allowance` (money), `total_personal_and_family_allowance` (money)

#### Estructuras

**`Ascendant2025`**

- datos: `ascendant_birth_date` (date), `cohabitation_period` (Period), `death_date` (optional of date), `declaration_income` (money), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `non_exempt_annual_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `taxpayers_sharing_minimum` (integer)

**`Descendant2025`**

- datos: `adoption_or_foster_care_increase_period` (boolean), `death_date` (optional of date), `declaration_income` (money), `descendant_birth_date` (date), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `lives_with_taxpayer` (boolean), `non_exempt_annual_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `taxpayers_sharing_minimum` (integer)

### `Movable_capital_income_2025` — `src/lirpf/2025/movable_capital_income_2025.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`GeneralMovableCapital2025`**

- entradas: `image_rights_in_economic_activity` (boolean), `image_rights_income` (money), `intellectual_property_affected_to_economic_activity` (boolean), `intellectual_property_author_is_taxpayer` (boolean), `intellectual_property_income` (money), `movable_property_lease_income` (money), `movable_property_lease_is_economic_activity` (boolean), `technical_assistance_in_economic_activity` (boolean), `technical_assistance_income` (money)
- internos: `qualifying_image_rights_income` (money), `qualifying_intellectual_property_income` (money), `qualifying_movable_property_lease_income` (money), `qualifying_technical_assistance_income` (money)
- sub-scopes: —
- salidas: `gross_general_movable_capital_income` (money)

**`NetMovableCapitalIncome2025`**

- entradas: `accrued_in_single_tax_period` (boolean), `administration_and_deposit_expenses` (money), `assistance_technical_and_lease_expenses` (money), `generation_period_exceeds_two_years` (boolean), `gross_general_movable_capital_income` (money), `gross_movable_capital_income` (money), `irregularly_obtained_in_time` (boolean)
- internos: `deductible_expenses` (money), `net_income_before_reduction` (money), `reduction_base` (money), `reduction_qualifies` (boolean)
- sub-scopes: —
- salidas: `movable_capital_income_reduction` (money), `net_general_movable_capital_income` (money), `net_movable_capital_income` (money)

**`SavingsMovableCapital2025`**

- entradas: `benefits_distributed_from_equity_reserves` (money), `capitalization_insurance_and_annuity_income` (money), `debt_securities_accessory_expenses` (money), `debt_securities_acquisition_value` (money), `debt_securities_transfer_value` (money), `deferred_price_in_habitual_economic_activity` (boolean), `equity_value_of_last_closed_year` (money), `gratuitous_inter_vivos_transmission` (boolean), `interest_income` (money), `price_deferral_consideration` (money), `profit_participation_income` (money), `share_acquisition_value` (money), `share_premium_distribution_amount` (money), `share_premium_from_unlisted_securities` (boolean), `transmission_by_reason_of_death` (boolean), `unavailable_reserves_generated_after_acquisition` (money)
- internos: `applicable_equity_value` (money), `debt_securities_difference` (money), `debt_securities_income` (money), `equity_value_difference` (money), `price_deferral_income` (money), `share_premium_income` (money)
- sub-scopes: —
- salidas: `gross_savings_movable_capital_income` (money)

### `Real_estate_income_2025` — `src/lirpf/2025/real_estate_income_2025.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NetRealEstateIncome_2025`**

- entradas: `amount_paid_for_all_concepts` (money), `imputed_income` (money), `residential_lease_reduction` (money), `tenant_is_relative_up_to_third_degree` (boolean), `total_deductible_expenses` (money), `value_added_tax_or_igic` (money)
- internos: `net_income_before_lease_reduction` (money)
- sub-scopes: —
- salidas: `gross_real_estate_income` (money), `net_real_estate_income` (money)

**`RealEstateDeductibleExpenses_2025`**

- entradas: `acquisition_cost_satisfied` (money), `cadastral_value_excluding_land` (money), `claimed_amortization` (money), `doubtful_balances` (money), `doubtful_balances_meet_requirements` (boolean), `financing_and_repair_expenses` (money), `gross_real_estate_income` (money), `non_state_taxes_and_charges` (money), `other_necessary_expenses` (money), `third_party_personal_services` (money)
- internos: —
- sub-scopes: —
- salidas: `deductible_amortization` (money), `deductible_doubtful_balances` (money), `deductible_financing_and_repair_expenses` (money), `financing_and_repair_carryforward` (money), `total_deductible_expenses` (money)

**`ResidentialLeaseReduction_2025`**

- entradas: `contract_signed_before_2023_05_26` (boolean), `dwelling_lease` (boolean), `first_lease_in_tensioned_zone_with_young_tenant` (boolean), `net_income_before_reduction` (money), `net_income_self_assessed_before_verification` (boolean), `new_contract_by_same_lessor` (boolean), `qualifying_social_housing_arrangement` (boolean), `rehabilitated_in_previous_two_years` (boolean), `rent_reduction_percentage` (decimal)
- internos: `reduction_premises_met` (boolean), `reduction_rate` (decimal), `rent_reduced_more_than_five_percent` (boolean)
- sub-scopes: —
- salidas: `net_income_after_reduction` (money), `residential_lease_reduction` (money)

### `State_deductions_2025` — `src/lirpf/2025/state_deductions_2025.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`DonationsDeduction2025`**

- entradas: `donations_to_foundations_and_public_utility_associations` (money), `general_taxable_base` (money), `ley_49_2002_deduction_base` (money), `ley_49_2002_effective_rate` (decimal), `political_party_dues_and_contributions` (money), `savings_taxable_base` (money)
- internos: `base_scale_factor` (decimal), `contributor_taxable_base` (money), `deduction_base_limit` (money), `donations_deduction_base` (money), `foundations_and_associations_deduction` (money), `political_party_contribution_base` (money), `political_party_contribution_deduction` (money)
- sub-scopes: —
- salidas: `applied_deduction_base` (money), `donations_deduction` (money), `ley_49_2002_deduction` (money)

**`ElectricVehicleDeduction2025`**

- entradas: `eligible_charging_point_installation_basis` (money), `eligible_electric_vehicle_acquisition_basis` (money)
- internos: —
- sub-scopes: —
- salidas: `charging_point_installation_deduction` (money), `electric_vehicle_acquisition_deduction` (money), `limited_charging_point_installation_basis` (money), `limited_electric_vehicle_acquisition_basis` (money)

**`EnergyEfficiencyDeduction2025`**

- entradas: `amounts_paid_for_20_percent_improvement` (money), `amounts_paid_for_40_percent_improvement` (money), `amounts_paid_for_60_percent_rehabilitation` (money), `unused_60_percent_basis_from_previous_years` (money)
- internos: `remaining_accumulated_60_percent_basis_limit` (money)
- sub-scopes: —
- salidas: `energy_efficiency_20_percent_deduction` (money), `energy_efficiency_40_percent_deduction` (money), `energy_efficiency_60_percent_deduction` (money), `limited_20_percent_basis` (money), `limited_40_percent_basis` (money), `limited_60_percent_basis` (money)

**`PrimaryResidenceTransitionalDeduction2025`**

- entradas: `amounts_paid_in_the_period` (money), `article_68_1_2_2012_wording_applied` (boolean), `deduction_practiced_before_2013` (boolean), `disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017` (boolean), `housing_acquired_or_construction_amounts_paid_before_2013` (boolean), `maximum_annual_deduction_base` (money), `rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017` (boolean), `transitional_housing_deduction_rate` (decimal)
- internos: `any_transitional_route_available` (boolean), `transitional_regime_requirements_met` (boolean), `transitional_regime_requirements_not_met` (boolean)
- sub-scopes: —
- salidas: `primary_residence_transitional_deduction` (money), `primary_residence_transitional_deduction_base` (money)

**`StartupInvestmentDeduction2025`**

- entradas: `amounts_with_regional_deduction` (money), `entity_and_holding_requirements_failed` (boolean), `patrimony_at_period_end` (money), `patrimony_at_period_start` (money), `subscription_amounts_paid` (money)
- internos: `deduction_base_without_limit` (money), `maximum_deduction_base` (money), `patrimony_increase` (money), `patrimony_increase_insufficient` (boolean)
- sub-scopes: —
- salidas: `startup_investment_deduction` (money), `startup_investment_deduction_base` (money)

**`StartupInvestmentWithReinvestmentDeduction2025`**

- entradas: `amounts_with_regional_deduction` (money), `applies_article_38_2_reinvestment_exemption` (boolean), `entity_and_holding_requirements_failed` (boolean), `exempt_transfer_proceeds` (money), `new_shares_reinvestment` (money), `patrimony_at_period_end` (money), `patrimony_at_period_start` (money), `subscription_amounts_paid` (money)
- internos: —
- sub-scopes: `reinvestment_adjustment` (scope `StartupReinvestmentAdjustment2025`), `startup_investment` (scope `StartupInvestmentDeduction2025`)
- salidas: `eligible_reinvestment_deduction_base` (money), `startup_investment_deduction` (money), `startup_investment_deduction_base` (money)

**`StartupReinvestmentAdjustment2025`**

- entradas: `exempt_transfer_proceeds` (money), `new_shares_reinvestment` (money)
- internos: —
- sub-scopes: —
- salidas: `eligible_reinvestment_deduction_base` (money)

**`StateNetTaxLiability2025`**

- entradas: `article_68_1_deduction` (money), `article_68_2_to_68_5_deductions` (money), `state_gross_tax` (money)
- internos: `article_67_deduction_sum` (money), `half_of_article_68_2_to_68_5_deductions` (money), `state_net_tax_liability_before_floor` (money)
- sub-scopes: —
- salidas: `state_net_tax_liability` (money)

### `State_gross_tax_2025` — `src/lirpf/2025/state_gross_tax_2025.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`AbroadTaxScales2025`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `abroad_general_scale` (list of Fiscal_math.ScaleBracket), `abroad_savings_scale` (list of Fiscal_math.ScaleBracket)

**`StateGeneralScale2025`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `minimum_in_general_base` (money), `state_personal_and_family_allowance` (money)
- internos: `art_64_applies` (boolean), `art_64_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_64_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `general_average_tax_rate` (optional of decimal), `general_base_gross_tax` (money), `state_general_scale` (list of Fiscal_math.ScaleBracket)

**`StateGrossTax2025`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: `general_base_scale` (scope `StateGeneralScale2025`), `savings_base_scale` (scope `StateSavingsScale2025`)
- salidas: `general_base_gross_tax` (money), `minimum_in_general_base` (money), `minimum_in_savings_base` (money), `savings_base_gross_tax` (money), `state_gross_tax` (money)

**`StateSavingsScale2025`**

- entradas: `minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: —
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `savings_base_gross_tax` (money), `state_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Tax_base_reductions_2025` — `src/lirpf/2025/tax_base_reductions_2025.catala_en.md`

Dependencias: `Fiscal_types`, `Joint_filing`

#### Scopes

**`PensionPlanReductionLimit2025`**

- entradas: `business_contributions` (money), `carried_forward_contributions` (money), `company_collective_dependency_premiums` (money), `dependency_insurance_premiums` (money), `disability_plan_contributions_by_related_persons` (money), `disability_plan_contributions_by_taxpayer` (money), `employee_contributions_to_same_instrument` (money), `gross_employment_income_from_contributing_employer` (money), `net_employment_and_business_income` (money), `other_declarants_disability_plan_reductions` (money), `other_declarants_protected_patrimony_reductions` (money), `pension_plan_contributions` (money), `protected_patrimony_contributions` (money), `sectoral_and_own_business_plan_contributions` (money), `spouse_net_employment_and_business_income` (money), `spouse_prevision_social_contributions` (money)
- internos: `business_contribution_increase` (money), `current_year_eligible_contributions` (money), `disability_plan_available_room` (money), `disability_plan_own_reduction` (money), `disability_plan_related_persons_claim` (money), `disability_plan_related_persons_share` (money), `disability_plan_related_persons_total_claims` (money), `limit_after_carried_forward` (money), `protected_patrimony_claim` (money), `protected_patrimony_total_claims` (money), `self_employed_plan_increase` (money), `spouse_meets_income_requirement` (boolean)
- sub-scopes: —
- salidas: `applicable_increases` (money), `company_collective_dependency_premium_reduction` (money), `dependency_insurance_premium_reduction` (money), `disability_plan_reduction` (money), `employee_contribution_cap` (money), `net_income_percentage_limit` (money), `prevision_social_limit` (money), `prevision_social_reduction` (money), `protected_patrimony_reduction` (money), `reduction_applied_to_carried_forward_contributions` (money), `reduction_applied_to_current_year_contributions` (money), `spouse_prevision_social_reduction` (money), `total_prevision_social_reduction` (money)

**`TaxableBases2025`**

- entradas: `compensatory_pension_and_alimony_reduction` (money), `disability_plan_reduction` (money), `family_unit_modality` (Joint_filing.FamilyUnitModality), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `lives_with_parent_of_a_member_child` (boolean), `prevision_social_reduction` (money), `professional_athletes_mutuality_reduction` (money), `protected_patrimony_reduction` (money), `savings_tax_base` (money)
- internos: `compensatory_pension_applied_to_general_base` (money), `compensatory_pension_remaining` (money), `general_base_after_art_51` (money), `general_base_after_art_53` (money), `general_base_after_art_54` (money), `general_base_after_art_55` (money), `general_tax_base_after_joint_filing` (money), `savings_tax_base_after_joint_filing` (money)
- sub-scopes: —
- salidas: `general_reductions_applied` (money), `general_taxable_base` (money), `reduction_applied_to_savings_base` (money), `savings_taxable_base` (money)

### `Tax_bases_integration_2025` — `src/lirpf/2025/tax_bases_integration_2025.catala_en.md`

Dependencias: `Business_objective_and_reductions`, `Capital_gains_exemptions`, `Capital_gains_rules`, `Employment_net`, `Fiscal_types`, `Imputed_income`, `Movable_capital_income`, `Real_estate_income`

#### Scopes

**`GeneralTaxBase2025`**

- entradas: `business_net_income_after_reductions` (money), `cfc_imputed_income` (money), `corporate_transparency_imputed_income` (money), `excess_related_party_income` (money), `general_capital_gain_or_loss` (money), `image_rights_imputed_income` (money), `imputed_real_estate_income` (money), `net_employment_income` (money), `net_general_movable_capital_income` (money), `net_real_estate_income` (money), `pending_capital_losses_from_prior_years` (money), `tax_haven_iic_imputed_income` (money)
- internos: `capital_gain_or_loss_balance` (money), `compensated_capital_loss` (money), `compensation_limit` (money), `income_and_imputation_balance` (money)
- sub-scopes: —
- salidas: `general_tax_base` (money), `pending_capital_loss_carried_forward` (money)

**`RelatedEntityCapitalIncomeSplit2025`**

- entradas: `participation_percentage` (decimal), `related_party_capital_ceded` (money), `related_party_equity_value` (money), `related_party_movable_capital_income` (money), `shareholding_relationship` (boolean)
- internos: `excess_capital` (money), `excess_capital_share` (decimal), `relevant_participation_percentage` (decimal)
- sub-scopes: —
- salidas: `excess_related_party_income` (money)

**`SavingsTaxBase2025`**

- entradas: `excess_related_party_income` (money), `net_movable_capital_income` (money), `pending_movable_capital_income_loss_from_prior_years` (money), `pending_savings_capital_loss_from_prior_years` (money), `savings_capital_gain_or_loss` (money)
- internos: `compensated_movable_capital_loss` (money), `compensated_savings_capital_loss` (money), `movable_capital_income_balance` (money), `savings_capital_balance` (money)
- sub-scopes: —
- salidas: `pending_movable_capital_income_loss_carried_forward` (money), `pending_savings_capital_loss_carried_forward` (money), `savings_tax_base` (money)

### `Withholdings_2025` — `src/lirpf/2025/withholdings_2025.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`EmploymentWithholdingRate2025`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `employment_relation_kind` (MinimumWithholdingRateCase2025), `housing_investment_deduction_communicated` (boolean), `income_obtained_in_ceuta_or_melilla_with_deduction` (boolean), `judicial_food_annuities_for_children` (money), `penitentiary_institution_income` (boolean), `personal_and_family_allowance_for_withholding_rate` (money), `special_employment_relation_with_disability` (boolean), `total_remuneration` (money), `withholding_exclusion_limit` (optional of money), `withholding_rate_base` (money)
- internos: `allowance_not_exceeded` (boolean), `food_annuities_case_applies` (boolean), `general_withholding_rate` (decimal), `housing_deduction_reduction_applies` (boolean), `minimum_rate` (decimal), `minimum_rate_applies` (boolean), `rate_after_ceuta_or_melilla_reduction` (decimal), `rate_after_housing_reduction` (decimal), `rate_before_art_81_exclusion` (decimal), `rate_before_housing_reduction` (decimal), `retention_excluded_by_art_81_1` (boolean), `scale_quota_on_allowance` (money), `scale_quota_on_base` (money), `scale_quota_on_food_annuities` (money), `scale_quota_on_increased_allowance` (money), `scale_quota_on_remaining_base` (money), `withholding_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: —
- salidas: `withholding_amount` (money), `withholding_quota` (money), `withholding_rate` (decimal)

**`FixedWithholdings2025`**

- entradas: `capital_gain_not_computed_under_art_94_1_a` (boolean), `income_class` (WithholdingIncomeClass2025), `income_obtained_in_ceuta_or_melilla_with_deduction` (boolean), `payer_net_turnover` (money), `payment_on_account_art_92_8` (boolean), `pork_or_poultry_fattening_livestock` (boolean), `prior_year_arts_works_gross_income` (money), `prior_year_economic_and_employment_gross_income` (money), `professional_seven_percent_rate_applies` (boolean), `seven_percent_intellectual_property_rate_applies` (boolean)
- internos: `arts_works_seven_percent_applies` (boolean), `ceuta_or_melilla_reduction_applies` (boolean), `statutory_rate` (decimal), `statutory_rate_is_ceuta_reducible` (boolean)
- sub-scopes: —
- salidas: `withholding_rate` (decimal)

**`QuarterlyInstallmentsMod1302025`**

- entradas: `activity_started_during_period` (boolean), `current_period_withheld_income_percentage` (decimal), `destines_amounts_to_housing_with_financing` (boolean), `economic_activity_net_income_for_period` (money), `employment_income_with_art_88_1_communication` (boolean), `foreseeable_gross_income_for_tax_period` (money), `housing_construction_or_extension` (boolean), `income_obtained_in_ceuta_or_melilla_with_deduction` (boolean), `previous_installments_without_prior_year_minoracion` (money), `prior_year_net_income` (money), `prior_year_withheld_income_percentage` (decimal), `professional_activity` (boolean), `retentions_and_payments_on_account_for_period` (money), `two_or_more_activities_in_different_ordinals` (boolean), `voluntary_higher_percentage` (optional of decimal)
- internos: `applicable_percentage` (decimal), `housing_deduction` (money), `housing_deduction_applies` (boolean), `installment_before_prior_year_minoracion` (money), `percentage_after_ceuta_or_melilla_reduction` (decimal), `prior_year_minoracion` (money), `reference_withheld_income_percentage` (decimal), `retentions_deduction` (money), `total_deductions` (money), `withholding_obligation_excluded` (boolean)
- sub-scopes: —
- salidas: `installment_obliged` (boolean), `installment_payment` (money)

**`WithholdingExclusionLimit2025`**

- entradas: `descendants_entitled_to_allowance` (integer), `recipient_receives_public_pension` (boolean), `recipient_receives_unemployment_benefit` (boolean), `taxpayer_situation` (WithholdingExclusionSituation2025)
- internos: `pension_or_unemployment_increment` (money), `table_limit` (optional of money)
- sub-scopes: —
- salidas: `exclusion_limit` (optional of money)

#### Enumeraciones

**`MinimumWithholdingRateCase2025`**

- variantes: `NoMinimumRate`, `ContractUnderOneYearOrArtisticSpecialRelation`, `OtherSpecialDependentEmploymentRelation`

**`WithholdingExclusionSituation2025`**

- variantes: `SingleWidowedDivorcedOrLegallySeparated`, `SpouseIncomeUpTo1500Euros`, `OtherSituations`

**`WithholdingIncomeClass2025`**

- variantes: `EmploymentBoardMembership`, `CoursesConferencesAndSeminars`, `LiteraryArtisticOrScientificWorks`, `EmploymentArrearsPriorYears`, `MovableCapitalIncome`, `ProfessionalActivity`, `AgriculturalOrLivestockActivity`, `ForestryActivity`, `BusinessActivityUnderObjectiveEstimation`, `CollectiveInvestmentTransferGain`, `PublicForestryUsufructGain`, `SubscriptionRightsTransferGain`, `GamesPrizes`, `UrbanPropertyLease`, `IndustrialPropertyTechnicalAssistanceAndMovablePropertyLease`, `IntellectualPropertyRights`, `ImageExploitationRights`

### `Beckham_regime` — `src/lirpf/2026/beckham_regime.catala_en.md`

Dependencias: `Differential_deductions`, `Fiscal_math`, `Fiscal_types`

#### Scopes

**`BeckhamEligibility`**

- entradas: `acquires_fiscal_residence_in_spain` (boolean), `activity_remuneration` (money), `activity_start_date` (date), `art_89_b_special_procedure_applied` (boolean), `days_of_presence_in_spain_after_displacement` (integer), `displacement_in_application_year_or_previous` (boolean), `employment_relationship_displacement` (boolean), `entity_administrator_displacement` (boolean), `entrepreneurial_activity_with_favourable_report` (boolean), `highly_qualified_professional` (boolean), `option_communication_date` (date), `option_exercised` (boolean), `patrimonial_entity_related_participation` (boolean), `periods_elapsed_since_residence_acquisition` (integer), `permanent_establishment_income` (boolean), `previously_renounced_or_excluded` (boolean), `professional_athlete_special_relationship` (boolean), `resident_in_spain_in_previous_five_tax_periods` (boolean), `total_business_professional_and_employment_income` (money), `training_research_development_innovation_activity` (boolean)
- internos: `administrator_circumstance_met` (boolean), `displacement_circumstance_met` (boolean), `employment_circumstance_met` (boolean), `highly_qualified_circumstance_met` (boolean), `highly_qualified_remuneration_met` (boolean), `option_deadline` (date), `option_exercised_within_deadline` (boolean), `permanent_establishment_exclusion_met` (boolean)
- sub-scopes: —
- salidas: `presence_rule_art_115_2_met` (boolean), `regime_applies_in_tax_period` (boolean), `regime_option_available` (boolean)

**`BeckhamEmploymentWithholding`**

- entradas: `employment_remunerations_from_single_payer` (money)
- internos: `withholding_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `withholding_scale_applied` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `employment_withholding_amount` (money), `excess_remunerations_threshold` (money), `excess_withholding_rate` (decimal), `ordinary_withholding_rate` (decimal)

**`BeckhamFamilyMemberEligibility`**

- entradas: `accrual_date` (date), `acquires_fiscal_residence_in_spain` (boolean), `birth_date` (date), `displacement_timing` (BeckhamDisplacementTiming), `family_taxable_bases_sum` (money), `has_disability` (boolean), `joint_exclusion_triggered` (boolean), `option_communication_date` (date), `option_exercised` (boolean), `permanent_establishment_income` (boolean), `relationship` (BeckhamFamilyRelationship), `residence_acquired_before_taxpayer_regime_start` (boolean), `resident_in_spain_in_previous_five_tax_periods` (boolean), `spain_entry_date` (date), `taxpayer_activity_start_date` (date), `taxpayer_first_regime_period_finished` (boolean), `taxpayer_regime_applies_in_tax_period` (boolean), `taxpayer_taxable_base` (money)
- internos: `child_age_condition_met` (boolean), `displacement_condition_met` (boolean), `option_deadline` (date), `option_exercised_within_deadline` (boolean), `relationship_condition_met` (boolean), `taxable_bases_condition_met` (boolean)
- sub-scopes: `member_completed_age` (scope `Fiscal_types.CompletedAge`)
- salidas: `family_regime_applies` (boolean)

**`BeckhamTaxLiability`**

- entradas: `deductions_against_gross_tax_art_26` (money), `foreign_employment_and_entrepreneurial_income` (money), `foreign_tax_paid_on_that_income` (money), `other_income` (money), `savings_income_art_25_1_f` (money)
- internos: `other_income_scale` (list of Fiscal_math.ScaleBracket), `savings_income_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: `international_double_taxation` (scope `Differential_deductions.InternationalDoubleTaxation`), `other_income_scale_applied` (scope `Fiscal_math.ProgressiveScale`), `savings_income_scale_applied` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `double_taxation_deduction_limit` (money), `final_tax_due` (money), `gross_tax` (money), `international_double_taxation_deduction` (money), `other_income_gross_tax` (money), `savings_income_gross_tax` (money), `taxable_base` (money)

#### Enumeraciones

**`BeckhamDisplacementTiming`**

- variantes: `BeforeTaxpayer`, `WithTaxpayer`, `AfterTaxpayer`

**`BeckhamFamilyRelationship`**

- variantes: `Spouse`, `Child`, `ParentWithoutMarriageBond`

### `Business_direct_estimation` — `src/lirpf/2026/business_direct_estimation.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`DirectBusinessNetIncome`**

- entradas: `deductible_business_expenses` (money), `gross_business_income` (money), `opts_for_art_26_1_reduction` (boolean), `simplified_modality_applies` (boolean)
- internos: `net_income_before_provisions` (money)
- sub-scopes: `simplified_expenses` (scope `SimplifiedDirectExpenses`)
- salidas: `direct_business_net_income` (money)

**`DirectEstimationEligibility`**

- entradas: `full_time_employee_for_leasing` (boolean), `net_turnover_previous_year` (money), `normal_modality_used_for_any_activity` (boolean), `objectively_estimated` (boolean), `real_estate_leasing` (boolean), `renounces_simplified_modality` (boolean)
- internos: `turnover_limit_exceeded` (boolean)
- sub-scopes: —
- salidas: `business_income_applies` (boolean), `direct_estimation_modality` (DirectEstimationModality), `estimation_method` (EstimationMethod), `real_estate_leasing_is_economic_activity` (boolean), `simplified_modality_applies` (boolean)

**`SimplifiedDirectExpenses`**

- entradas: `net_income_before_provisions` (money), `opts_for_art_26_1_reduction` (boolean)
- internos: `capped_amount` (money)
- sub-scopes: —
- salidas: `five_percent_of_net_income` (money), `provisions_and_hard_to_justify_expenses` (money)

#### Enumeraciones

**`DirectEstimationModality`**

- variantes: `Normal`, `Simplified`

**`EstimationMethod`**

- variantes: `DirectNormal`, `DirectSimplified`, `Objective`

### `Business_objective_and_reductions` — `src/lirpf/2026/business_objective_and_reductions.catala_en.md`

Dependencias: `Business_direct_estimation`, `Fiscal_types`

#### Scopes

**`BusinessIncomeReductions`**

- entradas: `activity_regularly_obtains_such_income` (boolean), `all_deliveries_to_single_non_related_customer` (boolean), `all_formal_obligations_met` (boolean), `business_net_income` (money), `deductible_expenses_within_30_percent_of_gross_income` (boolean), `disability_level` (Fiscal_types.DisabilityLevel), `employment_income` (money), `employment_income_reduction` (money), `estimation_method` (Business_direct_estimation.EstimationMethod), `imputed_in_single_tax_period` (boolean), `long_generation_period_net_income` (money), `no_income_attribution_entity_activity` (boolean), `non_exempt_income_including_business` (money), `notoriously_irregular_net_income` (money), `other_non_exempt_income_excluding_business` (money), `prior_employment_income_from_main_customer_over_50_percent` (boolean), `public_benefits_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `started_economic_activity` (boolean), `withheld_income_at_least_70_percent` (boolean), `within_first_or_next_positive_period` (boolean)
- internos: `art_20_combined_limit` (money), `business_income_determined_by_direct_estimation` (boolean), `computed_activity_income_reduction` (money), `disability_addition` (money), `employment_income_requirement_met` (boolean), `low_income_addition` (money), `low_total_income_activity_reduction` (money), `low_total_income_amount` (money), `reducible_generation_income` (money), `reduction_requirements_met` (boolean)
- sub-scopes: —
- salidas: `activity_income_reduction` (money), `business_net_income_after_reductions` (money), `generation_period_reduction` (money), `startup_reduction` (money), `startup_reduction_base` (money)

**`ObjectiveEstimationLimits`**

- entradas: `activities_performed_outside_tax_scope` (boolean), `attribution_entity_has_non_individual_member` (boolean), `determines_any_activity_under_direct_estimation` (boolean), `prior_year_agricultural_gross_income` (money), `prior_year_invoiced_to_business_customers_income` (money), `prior_year_non_agricultural_gross_income` (money), `prior_year_purchases_volume` (money), `waives_objective_estimation` (boolean), `waives_or_is_excluded_from_vat_special_regime` (boolean)
- internos: `art_31_1_3_a_direct_estimation_exclusion` (boolean), `art_31_1_3_b_agricultural_income_limit_exclusion` (boolean), `art_31_1_3_b_invoiced_to_business_customers_limit_exclusion` (boolean), `art_31_1_3_b_non_agricultural_income_limit_exclusion` (boolean), `art_31_1_3_c_purchases_limit_exclusion` (boolean), `art_31_1_3_d_activities_outside_tax_scope_exclusion` (boolean), `art_33_rirpf_waiver_exclusion` (boolean), `art_36_rirpf_vat_special_regime_exclusion` (boolean), `art_39_1_rirpf_attribution_entity_exclusion` (boolean), `objective_estimation_exclusion_grounds_met` (boolean)
- sub-scopes: —
- salidas: `objective_estimation_applies` (boolean)

### `Capital_gains_exemptions` — `src/lirpf/2026/capital_gains_exemptions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AbatementCoefficientsDT9`**

- entradas: `asset_type` (DT9AssetType), `pre_2006_gain` (money), `previous_transmissions_value_from_2015` (money), `transmission_value` (money), `years_of_prior_holding` (integer)
- internos: `abatement_percentage` (decimal), `accumulated_transmission_value` (money), `annual_abatement_percentage` (decimal), `full_abatement_holding_years` (integer), `protected_pre_2006_gain` (money)
- sub-scopes: —
- salidas: `abatement_amount` (money), `applied_abatement_percentage` (decimal), `protected_transmission_value` (money), `taxable_pre_2006_gain` (money)

**`NetCapitalGainsAndLosses`**

- entradas: `abatement_amount` (money), `computed_capital_gain_or_loss` (money), `over65_annuity_reinvestment_exemption` (money), `primary_residence_exemption` (money), `primary_residence_reinvestment_exemption` (money), `startup_reinvestment_exemption` (money), `unjustified_capital_gain` (money)
- internos: `total_savings_exemptions` (money)
- sub-scopes: —
- salidas: `general_capital_gain_or_loss` (money), `savings_capital_gain_or_loss` (money)

**`Over65AnnuityReinvestment`**

- entradas: `annuity_conditions_met` (boolean), `annuity_rights_advanced` (boolean), `capital_gain` (money), `previous_reinvested_amount` (money), `reinvested_amount` (money), `taxpayer_age` (integer), `total_amount_obtained` (money)
- internos: `maximum_reinvestment_amount` (money)
- sub-scopes: —
- salidas: `available_reinvestment_amount` (money), `eligible_reinvested_amount` (money), `exempt_capital_gain` (money)

**`PrimaryResidenceReinvestment`**

- entradas: `capital_gain` (money), `new_home_is_primary_residence` (boolean), `outstanding_loan_principal` (money), `reinvested_amount` (money), `reinvestment_within_two_years` (boolean), `third_party_financing_used` (boolean), `transmission_value` (money)
- internos: `legal_conditions_met` (boolean)
- sub-scopes: —
- salidas: `exempt_capital_gain` (money), `total_amount_obtained` (money)

**`StartupReinvestmentExemption`**

- entradas: `capital_gain` (money), `homogeneous_securities_acquired` (boolean), `reinvested_amount` (money), `reinvestment_within_one_year` (boolean), `retained_homogeneous_securities_capital_gain` (money), `total_amount_obtained` (money), `transmitted_to_related_party` (boolean)
- internos: —
- sub-scopes: —
- salidas: `eligible_capital_gain` (money), `exempt_capital_gain` (money)

**`UnjustifiedCapitalGain`**

- entradas: `assets_or_rights_value` (money), `nonexistent_liabilities_amount` (money), `title_proven_before_prescription_period` (boolean)
- internos: —
- sub-scopes: —
- salidas: `unjustified_capital_gain` (money)

#### Enumeraciones

**`DT9AssetType`**

- variantes: `RealEstate`, `ListedShares`, `OtherAssets`

### `Capital_gains_rules` — `src/lirpf/2026/capital_gains_rules.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`CapitalGainOrLoss`**

- entradas: `acquisition_amount` (money), `acquisition_expenses_and_taxes` (money), `acquisition_market_value` (money), `acquisition_title` (TransferTitle), `amortizations` (money), `asset_kind` (CapitalAssetKind), `independent_parties_price_evidence` (boolean), `investment_and_improvement_costs` (money), `is_transmission` (boolean), `isd_acquisition_value` (money), `isd_transmission_value` (money), `net_equity_value` (money), `normal_market_value` (money), `quotation_value` (money), `three_year_average_results` (money), `transmission_amount` (money), `transmission_expenses_and_taxes` (money), `transmission_title` (TransferTitle)
- internos: `acquisition_value` (money), `capitalized_three_year_average` (money), `gross_transmission_value` (money), `real_acquisition_amount` (money), `real_transmission_amount` (money), `transmission_value` (money), `transmission_value_floor` (money)
- sub-scopes: —
- salidas: `acquirer_acquisition_amount` (optional of money), `capital_gain_or_loss` (money)

**`Over65PrimaryResidenceExemption`**

- entradas: `capital_gain_or_loss` (money), `dependency_situation` (DependencySituation), `is_primary_residence` (boolean), `taxpayer_age` (integer)
- internos: `age_requirement_met` (boolean), `dependency_requirement_met` (boolean)
- sub-scopes: —
- salidas: `exempt_capital_gain` (money)

**`WashSaleLossBlock`**

- entradas: `asset_kind` (CapitalAssetKind), `capital_gain_or_loss` (money), `homogeneous_acquisition_date` (optional of date), `reacquisition_date` (optional of date), `transfer_date` (date)
- internos: `is_loss` (boolean), `listed_homogeneous_values_within_two_months` (boolean), `reacquired_within_following_year` (boolean), `unlisted_homogeneous_values_within_one_year` (boolean)
- sub-scopes: —
- salidas: `computed_capital_gain_or_loss` (money), `deferred_capital_loss` (money)

#### Enumeraciones

**`CapitalAssetKind`**

- variantes: `ListedSecurity`, `UnlistedSecurity`, `OtherAsset`

**`DependencySituation`**

- variantes: `NotDependent`, `ModerateDependency`, `SevereDependency`, `MajorDependency`

**`TransferTitle`**

- variantes: `Onerous`, `Lucrative`

### `Differential_deductions` — `src/lirpf/2026/differential_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`DisabledRelativeDeduction`**

- entradas: `contributions_limit_applies` (boolean), `relative` (DisabledRelative)
- internos: `computed_deduction` (money), `limit_shortens_deduction` (boolean), `requirements_met` (boolean), `requirements_not_met` (boolean)
- sub-scopes: —
- salidas: `deduction` (money)

**`DisabledSpouseDeduction`**

- entradas: `contributions_limit_applies` (boolean), `spouse` (DisabledSpouse)
- internos: `computed_deduction` (money), `income_within_limit` (boolean), `limit_shortens_deduction` (boolean), `requirements_met` (boolean), `requirements_not_met` (boolean)
- sub-scopes: —
- salidas: `deduction` (money)

**`InternationalDoubleTaxation`**

- entradas: `foreign_income` (money), `foreign_tax_paid` (money), `income_type_gross_tax` (money), `net_tax_liability` (money), `positive_income_components` (money), `taxable_base` (money), `total_gross_tax` (money)
- internos: —
- sub-scopes: —
- salidas: `effective_average_tax_rate` (optional of decimal), `effective_rate_limit` (money), `foreign_taxed_taxable_base` (money), `international_double_taxation_deduction` (money)

**`LargeFamilyAndDisabilityDeduction`**

- entradas: `advance_payment_received` (money), `advance_payment_requested` (boolean), `disabled_relatives` (list of DisabledRelative), `disabled_spouse` (optional of DisabledSpouse), `large_family_situations` (list of LargeFamilySituation), `performs_registered_activity` (boolean), `receives_seventh_paragraph_benefits` (boolean)
- internos: `activity_or_benefit_requirement_met` (boolean), `activity_or_benefit_requirement_not_met` (boolean), `contributions_limit_applies` (boolean)
- sub-scopes: —
- salidas: `disabled_ascendants_deduction` (money), `disabled_descendants_deduction` (money), `disabled_spouse_deduction` (money), `large_family_and_disability_deduction` (money), `large_family_and_disability_deduction_against_final_tax_due` (money), `large_family_deduction` (money)

**`LargeFamilyDeduction`**

- entradas: `contributions_limit_applies` (boolean), `situation` (LargeFamilySituation)
- internos: `children_exceeding_minimum_increment` (money), `limit_shortens_base_amount` (boolean), `limited_base_amount` (money), `proportional_base_amount` (money), `requirements_met` (boolean), `requirements_not_met` (boolean), `special_category_increment` (money)
- sub-scopes: —
- salidas: `deduction` (money)

**`MaternityDeduction`**

- entradas: `accrual_date` (date), `advance_payment_received` (money), `advance_payment_requested` (boolean), `children` (list of MaternityChild)
- internos: `children_generating_maternity_deduction` (list of MaternityChild), `children_meeting_requirements_except_age` (list of MaternityChild)
- sub-scopes: —
- salidas: `maternity_custody_increment` (money), `maternity_deduction` (money), `maternity_deduction_against_final_tax_due` (money), `total_maternity_deduction` (money)

#### Estructuras

**`DisabledRelative`**

- datos: `disability_level` (Fiscal_types.DisabilityLevel), `entitled_to_family_minimum` (boolean), `months_meeting_requirements` (integer), `relative_kind` (DisabledRelativeKind), `social_security_contributions` (money), `taxpayers_sharing_deduction` (integer)

**`DisabledSpouse`**

- datos: `months_meeting_requirements` (integer), `social_security_contributions` (money), `spouse_disability_level` (Fiscal_types.DisabilityLevel), `spouse_generates_disability_relative_deduction` (boolean), `spouse_legally_separated` (boolean), `spouse_non_exempt_annual_income` (money), `taxpayers_sharing_deduction` (integer)

**`LargeFamilySituation`**

- datos: `children_exceeding_minimum_number` (integer), `large_family_member` (boolean), `months_meeting_requirements` (integer), `separated_or_unmarried_ascendant_with_two_children` (boolean), `social_security_contributions` (money), `special_category` (boolean), `taxpayers_sharing_deduction` (integer)

**`MaternityChild`**

- datos: `custody_expense_months` (integer), `custody_expenses` (money), `entitled_to_descendants_minimum` (boolean), `entitlement_start_date` (date), `months_with_entitlement` (integer), `social_security_registered_at_birth` (boolean), `social_security_registered_later_with_30_days` (boolean), `taxpayers_sharing_deduction` (integer), `unemployment_benefit_at_birth` (boolean)

#### Enumeraciones

**`DisabledRelativeKind`**

- variantes: `Descendant`, `Ascendant`

### `Employment_gross` — `src/lirpf/2026/employment_gross.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`GrossEmploymentIncome`**

- entradas: `in_kind_income` (money), `monetary_compensations` (money), `reclassified_as_business_income` (boolean), `taxable_travel_and_subsistence_allowances` (money)
- internos: `total_compensations` (money)
- sub-scopes: —
- salidas: `gross_employment_income` (money)

**`InKindValuation`**

- entradas: `acquisition_value` (money), `administration_checked_value` (money), `amount_satisfied_by_payer` (money), `catastral_value` (money), `catastral_value_available` (boolean), `catastral_value_revised_last_ten_years` (boolean), `company_is_emerging_startup` (boolean), `income_class` (InKindEmploymentIncomeClass), `insured_disabled_persons` (integer), `insured_persons` (integer), `interest_paid` (money), `legal_interest_amount` (money), `meal_allowance_days` (integer), `offer_extended_to_all_employees` (boolean), `owns_over_five_percent_of_company` (boolean), `payer_delivers_cash_to_acquire_the_goods` (boolean), `payer_is_usual_provider` (boolean), `public_offer_price` (money), `remaining_employment_compensations` (money), `vehicle_acquisition_cost` (money), `vehicle_market_value_as_new` (money), `vehicle_owned_by_payer` (boolean), `vehicle_valuation_reduction_rate` (decimal), `withholding_on_account` (money), `withholding_repercutido_to_recipient` (boolean)
- internos: `catastral_base_amount` (money), `catastral_value_percentage` (decimal), `company_shares_exempt_limit` (money), `health_insurance_exempt_limit` (money), `housing_valuation` (money), `statutory_exempt_amount` (money), `vehicle_use_base` (money), `vehicle_valuation` (money)
- sub-scopes: —
- salidas: `exempt_amount` (money), `gross_value` (money), `taxable_in_kind_income` (money), `valuation_amount` (money)

**`IrregularWorkReduction`**

- entradas: `article_17_2_a_benefit` (boolean), `derives_from_termination_of_employment_or_mercantile_relationship` (boolean), `employer_contributions_imputed_reducing_tax_base` (boolean), `generation_period_over_two_years` (boolean), `gross_amount` (money), `imputed_in_single_tax_period` (boolean), `invalidity_benefit` (boolean), `is_article_17_2_a_1_or_2_benefit` (boolean), `more_than_two_years_since_first_contribution` (boolean), `notoriously_irregular_in_time` (boolean), `paid_as_income_stream` (boolean), `received_in_capital_form` (boolean), `reduction_applied_in_previous_five_tax_periods` (boolean)
- internos: `eligible_capital_benefit_art_18_3` (boolean), `eligible_irregular_income_art_18_2` (boolean), `generation_period_allows_reduction` (boolean), `qualifies_as_irregular_income` (boolean), `reduction_base_cap` (money)
- sub-scopes: —
- salidas: `irregular_work_reduction` (money)

#### Enumeraciones

**`InKindEmploymentIncomeClass`**

- variantes: `PayerOwnedHousing`, `RentedHousing`, `VehicleDelivery`, `VehicleUse`, `SubsidisedLoan`, `PayerCost`, `CompanyCanteen`, `HealthInsurance`, `PublicTransportCard`, `CompanyShares`, `TrainingNotInKind`, `AccidentInsuranceNotInKind`

### `Employment_net` — `src/lirpf/2026/employment_net.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`DeductibleEmploymentExpenses`**

- entradas: `active_worker` (boolean), `disability_level` (Fiscal_types.DisabilityLevel), `gross_employment_income` (money), `irregular_work_reduction` (money), `legal_defence_expenses` (money), `orphan_school_contributions` (money), `passive_rights_deductions` (money), `professional_college_fees` (money), `relocation_period_offset` (optional of integer), `relocation_requires_change_of_residence` (boolean), `requires_assistance_or_reduced_mobility` (boolean), `social_security_contributions` (money), `unemployed_registered_at_employment_office` (boolean), `union_fees` (money)
- internos: `disability_at_least_65` (boolean), `disability_increment` (money), `income_computed_after_art_18_2` (money), `is_disabled` (boolean), `legal_defence_expenses_deductible` (money), `other_expenses_before_limit` (money), `other_expenses_limit` (money), `professional_college_fees_deductible` (money), `relocation_increment` (money), `relocation_period_eligible` (boolean)
- sub-scopes: —
- salidas: `deductible_employment_expenses` (money), `expenses_excluding_other_expenses` (money), `other_deductible_expenses` (money)

**`EmploymentIncomeReduction`**

- entradas: `expenses_excluding_other_expenses` (money), `gross_employment_income` (money), `irregular_work_reduction` (money), `non_employment_income_excluding_exempt` (money)
- internos: `bracket_reduction` (money), `income_computed_after_art_18_2` (money), `income_limits_met` (boolean), `net_employment_income_for_reduction` (money)
- sub-scopes: —
- salidas: `employment_income_reduction` (money)

**`NetEmploymentIncome`**

- entradas: `deductible_employment_expenses` (money), `employment_income_reduction` (money), `gross_employment_income` (money), `irregular_work_reduction` (money)
- internos: `income_computed_after_art_18_2` (money), `net_employment_income_before_reduction` (money), `reduction_applied` (boolean)
- sub-scopes: —
- salidas: `net_employment_income` (money)

### `Exemptions_and_accrual` — `src/lirpf/2026/exemptions_and_accrual.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ForeignWorkExemption`**

- entradas: `annual_fixed_employment_income` (money), `days_abroad` (integer), `days_in_year` (integer), `excess_regime_applies` (boolean), `specific_foreign_services_income` (money), `taxed_abroad_on_identical_or_analogous_tax` (boolean), `works_for_non_resident_entity` (boolean)
- internos: `requirements_met` (boolean), `requirements_not_met` (boolean)
- sub-scopes: —
- salidas: `foreign_work_exempt_income` (money), `foreign_work_income` (money), `foreign_work_taxable_income` (money), `prorated_foreign_income` (money)

**`GeneralExemptions`**

- entradas: `accident_insurance_damages_income` (money), `accident_insurance_premiums_deductible` (boolean), `burial_expenses_incurred` (money), `burial_income` (money), `damages_recognised_amount` (money), `damages_recognised_income` (money), `damages_valuation_system_amount` (money), `income_subject_to_inheritance_and_gift_tax` (boolean), `mediated_damages_income` (money), `mediation_requirements_met` (boolean), `minimum_income_support_income` (money), `other_article_7_exempt_income` (money), `protected_assets_income` (money), `public_income_indicator` (money)
- internos: `exempt_accident_insurance_damages` (money), `exempt_legally_recognised_damages` (money), `exempt_mediated_damages` (money), `mediation_requirements_not_met` (boolean)
- sub-scopes: —
- salidas: `exempt_burial_income` (money), `exempt_damages_income` (money), `exempt_minimum_income_support_income` (money), `exempt_protected_assets_income` (money), `general_exempt_income` (money), `income_subject_to_irpf` (boolean)

**`SeveranceExemption`**

- entradas: `improper_dismissal_mandatory_amount` (money), `is_collective_or_objective_dismissal` (boolean), `mandatory_severance_amount` (money), `resumed_service_with_same_or_linked_employer` (boolean), `severance_paid` (money)
- internos: `statutory_exempt_limit` (money)
- sub-scopes: —
- salidas: `exempt_severance_income` (money), `severance_exemption_limit` (money), `taxable_severance_income` (money)

**`TemporalImputation`**

- entradas: `capital_gain_alteration_date` (date), `deceased_on` (optional of date), `delivery_date` (date), `employment_or_capital_income_due_date` (date), `is_capital_gain_or_loss` (boolean), `judicial_resolution_final_date` (date), `judicial_resolution_pending` (boolean), `last_installment_due_date` (date), `loses_contributor_status` (boolean), `public_aid_capital_gain` (boolean), `public_aid_collection_date` (date), `received_in_later_tax_period` (boolean), `tax_year` (integer)
- internos: `has_deceased` (boolean)
- sub-scopes: `period` (scope `Fiscal_types.TaxPeriod`)
- salidas: `complementary_self_assessment_required` (boolean), `imputation_date` (date), `imputation_within_tax_period` (boolean), `imputed_tax_year` (integer), `installment_price_deferral_exceeds_one_year` (boolean), `pending_income_imputed_to_final_period` (boolean)

### `Filing_obligation_and_modelo100` — `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md`

Dependencias: `Differential_deductions`, `Fiscal_types`, `Joint_filing`, `State_deductions`, `State_gross_tax`, `Tax_base_reductions`, `Tax_bases_integration`

#### Scopes

**`FilingObligation`**

- entradas: `base_reducing_contributions_made` (boolean), `compensatory_pension_or_food_annuities_received` (boolean), `employment_from_more_than_one_payer` (boolean), `employment_income_subject_to_fixed_withholding_rate` (boolean), `employment_payer_not_obliged_to_withhold` (boolean), `entitled_to_international_double_taxation_deduction` (boolean), `gross_employment_income` (money), `imputed_real_estate_and_non_withheld_income_amount` (money), `movable_capital_and_withheld_gains_amount` (money), `net_capital_loss_amount` (money), `obtains_imputed_income` (boolean), `obtains_income_outside_art_96_2_letters` (boolean), `only_passive_benefits_with_special_withholding_procedure` (boolean), `registered_in_reta_or_rem` (boolean), `requests_refund_of_payments_on_account` (boolean), `second_and_rest_payers_amount` (money), `total_gross_income` (money)
- internos: `always_obliged_case_met` (boolean), `income_and_losses_within_joint_limits` (boolean), `income_within_art_96_2_letter_limits` (boolean), `reduced_employment_income_limit_applies` (boolean)
- sub-scopes: —
- salidas: `applicable_employment_income_limit` (money), `filing_obligation` (boolean), `filing_required_to_request_refund` (boolean), `must_file` (boolean)

**`Modelo100StateReturn`**

- entradas: `article_68_1_and_68_6_deductions` (money), `article_68_2_to_68_5_deductions` (money), `article_91_and_92_deductions` (money), `business_net_income_after_reductions` (money), `cfc_imputed_income` (money), `children_entitled_to_descendants_allowance` (boolean), `compensatory_pension_and_alimony_reduction` (money), `corporate_transparency_imputed_income` (money), `disability_plan_reduction` (money), `electric_vehicle_and_charging_point_deduction` (money), `energy_efficiency_housing_deduction` (money), `excess_related_party_income` (money), `family_unit_modality` (Joint_filing.FamilyUnitModality), `filing_mode` (Fiscal_types.FilingMode), `food_annuities_to_children` (money), `foreign_income_general` (money), `foreign_income_savings` (money), `foreign_tax_paid_general` (money), `foreign_tax_paid_savings` (money), `general_capital_gain_or_loss` (money), `image_rights_imputed_income` (money), `imputed_real_estate_income` (money), `large_family_and_disability_deduction_against_final_tax_due` (money), `lives_with_parent_of_a_member_child` (boolean), `maternity_deduction_against_final_tax_due` (money), `net_employment_income` (money), `net_general_movable_capital_income` (money), `net_movable_capital_income` (money), `net_real_estate_income` (money), `pending_capital_losses_from_prior_years` (money), `pending_movable_capital_income_loss_from_prior_years` (money), `pending_savings_capital_loss_from_prior_years` (money), `positive_income_components_general` (money), `positive_income_components_savings` (money), `prevision_social_reduction` (money), `prior_regime_payments_on_residence_change` (money), `professional_athletes_mutuality_reduction` (money), `protected_patrimony_reduction` (money), `regional_general_gross_tax` (money), `regional_net_tax_liability` (money), `regional_savings_gross_tax` (money), `savings_capital_gain_or_loss` (money), `state_personal_and_family_allowance` (money), `tax_haven_iic_imputed_income` (money), `withholdings_and_payments_on_account` (money), `withholdings_art_99_11` (money)
- internos: —
- sub-scopes: `general_base_scope` (scope `Tax_bases_integration.GeneralTaxBase`), `general_double_taxation_scope` (scope `Differential_deductions.InternationalDoubleTaxation`), `savings_base_scope` (scope `Tax_bases_integration.SavingsTaxBase`), `savings_double_taxation_scope` (scope `Differential_deductions.InternationalDoubleTaxation`), `state_gross_tax_scope` (scope `State_gross_tax.StateGrossTax`), `state_net_tax_scope` (scope `State_deductions.StateNetTaxLiability`), `taxable_bases_scope` (scope `Tax_base_reductions.TaxableBases`)
- salidas: `final_tax_due` (money), `general_gross_tax` (money), `general_income_double_taxation_deduction` (money), `general_tax_base` (money), `general_taxable_base` (money), `international_double_taxation_deduction` (money), `payments_on_account` (money), `savings_gross_tax` (money), `savings_income_double_taxation_deduction` (money), `savings_tax_base` (money), `savings_taxable_base` (money), `self_assessment_result` (money), `state_gross_tax` (money), `state_net_tax_liability` (money), `state_net_tax_liability_art_67` (money), `total_gross_tax` (money), `total_net_tax_liability` (money), `total_taxable_base` (money)

### `Imputed_income` — `src/lirpf/2026/imputed_income.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`ImageRightsAndCFC`**

- entradas: `accredited_group_means_or_valid_economic_motives` (boolean), `employment_income_from_paying_entity` (money), `employment_relationship_with_paying_entity` (boolean), `entity_has_material_and_personal_means` (boolean), `entity_participation` (decimal), `eu_or_eea_entity_with_accredited_activity_or_iic` (boolean), `image_rights_ceded_or_authorised` (boolean), `image_rights_consideration_obtained_by_taxpayer` (money), `image_rights_consideration_obtained_while_taxpayer` (boolean), `image_rights_consideration_paid_by_entity` (money), `image_rights_obtained_by_employer_or_related_entity` (boolean), `image_rights_payment_on_account` (money), `non_resident_entity_total_income` (money), `participation_in_results` (decimal), `positive_income_from_source_art_91_3_i` (money), `positive_income_from_sources_art_91_3` (money), `taxes_due_under_corporate_tax_rules` (money), `taxes_paid_by_non_resident_entity` (money)
- internos: `cfc_de_minimis_not_exceeded` (boolean), `cfc_imputable_base` (money), `cfc_imputation_applies` (boolean), `cfc_imputation_not_applicable` (boolean), `cfc_shareholding_condition_met` (boolean), `cfc_taxation_condition_met` (boolean), `cfc_total_income_imputation` (boolean), `deductible_image_rights_consideration` (money), `image_rights_conditions_met` (boolean), `image_rights_conditions_not_met` (boolean), `image_rights_employment_income_threshold_met` (boolean)
- sub-scopes: —
- salidas: `cfc_imputed_income` (money), `image_rights_imputed_income` (money)

**`ImputedRealEstateIncome`**

- entradas: `acquisition_or_consideration_value` (money), `affected_to_economic_activity` (boolean), `cadastral_value` (optional of money), `cadastral_value_notified` (boolean), `generates_capital_income` (boolean), `imputed_days` (integer), `is_habitual_dwelling` (boolean), `is_non_built_land` (boolean), `is_rustic_estate_with_non_essential_constructions` (boolean), `is_shared_use_right` (boolean), `is_urban_estate` (boolean), `periods_since_collective_valuation_in_force` (optional of integer), `shared_use_right_acquisition_price` (money), `shared_use_right_annual_days` (integer), `tax_period_days` (integer), `under_construction_or_not_susceptible_of_use` (boolean), `value_verified_by_administration` (money)
- internos: `cadastral_value_missing` (boolean), `collective_valuation_in_force` (boolean), `day_share` (decimal), `imputable_estate` (boolean), `imputation_base` (money), `imputation_days` (integer), `imputation_rate` (decimal), `imputed_income_coefficient` (decimal), `non_imputable_estate` (boolean), `reference_cadastral_value` (money), `shared_use_right_within_two_weeks` (boolean)
- sub-scopes: —
- salidas: `imputed_real_estate_income` (money)

**`IncomeAttributionRegime`**

- entradas: `attribution_pacts_recorded` (boolean), `country_has_convention_with_information_exchange_clause` (boolean), `entity_total_income` (money), `exercises_economic_activity` (boolean), `foreign_negative_income` (money), `foreign_positive_income` (money), `is_agrarian_transformation_company` (boolean), `is_income_attribution_entity` (boolean), `members_count` (integer), `pact_attribution_share` (decimal), `withholding_on_entity_income` (money)
- internos: `equal_attribution_required` (boolean), `equal_attribution_share` (decimal), `foreign_negative_income_limit_applies` (boolean), `information_return_exempted` (boolean), `regime_not_applicable` (boolean)
- sub-scopes: —
- salidas: `attributed_income` (money), `attribution_share` (decimal), `computable_foreign_income` (money), `income_attribution_applies` (boolean), `information_return_required` (boolean), `member_withholding_share` (money)

### `Joint_filing` — `src/lirpf/2026/joint_filing.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`FamilyUnitEligibility`**

- entradas: `all_members_are_taxpayers` (boolean), `belongs_to_another_family_unit` (boolean), `children` (list of FamilyUnitChild), `declaration_filed` (boolean), `joint_filing_option_expressed` (boolean), `legally_separated` (boolean), `marital_bond` (boolean), `option_manifested_within_10_days_of_requirement` (boolean), `some_member_files_individually` (boolean)
- internos: `children_of_parent_and_children_modality` (list of FamilyUnitChild), `parent_and_children_modality_available` (boolean), `single_family_unit_membership` (boolean), `spouses_modality_available` (boolean)
- sub-scopes: —
- salidas: `children_meeting_rule_1_requirements` (list of FamilyUnitChild), `family_unit_modality` (FamilyUnitModality), `filing_mode` (Fiscal_types.FilingMode), `may_file_jointly` (boolean)

**`JointFilingReduction`**

- entradas: `family_unit_modality` (FamilyUnitModality), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `lives_with_parent_of_a_member_child` (boolean), `savings_tax_base` (money)
- internos: `reduction_remaining` (money)
- sub-scopes: —
- salidas: `general_tax_base_after_joint_filing_reduction` (money), `joint_filing_reduction` (money), `reduction_applied_to_general_base` (money), `reduction_applied_to_savings_base` (money), `savings_tax_base_after_joint_filing_reduction` (money)

#### Estructuras

**`FamilyUnitChild`**

- datos: `cohabits_with_taxpayer` (boolean), `is_minor` (boolean), `judicially_incapacitated` (boolean), `lives_independently_with_parental_consent` (boolean), `subject_to_prorogued_or_rehabilitated_parental_authority` (boolean)

#### Enumeraciones

**`FamilyUnitModality`**

- variantes: `SpousesModality`, `ParentAndChildrenModality`, `NotInFamilyUnit`

### `Minimo_personal` — `src/lirpf/2026/minimo_personal.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`AllowanceGeneratingAscendants`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant), `period_start` (date)
- internos: `ascendants_meeting_art_59_1` (list of Ascendant), `ascendants_with_declaration_over_threshold` (list of Ascendant), `has_declaration_over_threshold` (boolean)
- sub-scopes: —
- salidas: `allowance_generating_ascendants` (list of Ascendant)

**`AllowanceGeneratingDescendants`**

- entradas: `accrual_date` (date), `descendants` (list of Descendant)
- internos: `descendants_meeting_art_58_1` (list of Descendant), `descendants_with_declaration_over_threshold` (list of Descendant), `has_declaration_over_threshold` (boolean)
- sub-scopes: —
- salidas: `allowance_generating_descendants` (list of Descendant)

**`AscendantsAllowance`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant), `period_start` (date)
- internos: `allowance_generating_ascendants` (list of Ascendant), `ascendants_prorated_allowances` (list of decimal)
- sub-scopes: —
- salidas: `ascendants_allowance` (money)

**`DescendantsAllowance`**

- entradas: `accrual_date` (date), `descendants` (list of Descendant)
- internos: `allowance_generating_descendants` (list of Descendant), `first_descendant` (optional of Descendant), `first_descendant_allowance` (money), `first_descendant_died` (boolean), `first_descendant_prorated` (decimal), `first_descendant_share` (integer), `following_descendants` (list of Descendant), `following_descendants_prorated` (list of decimal), `second_descendant` (optional of Descendant), `second_descendant_allowance` (money), `second_descendant_died` (boolean), `second_descendant_prorated` (decimal), `second_descendant_share` (integer), `third_descendant` (optional of Descendant), `third_descendant_allowance` (money), `third_descendant_died` (boolean), `third_descendant_prorated` (decimal), `third_descendant_share` (integer), `under_three_increases` (list of money)
- sub-scopes: —
- salidas: `descendants_allowance` (money)

**`DisabilityAllowance`**

- entradas: `accrual_date` (date), `ascendants` (list of Ascendant), `contributor_disability_level` (Fiscal_types.DisabilityLevel), `contributor_requires_assistance_or_reduced_mobility` (boolean), `descendants` (list of Descendant), `period_start` (date)
- internos: `allowance_generating_ascendants` (list of Ascendant), `allowance_generating_descendants` (list of Descendant), `ascendants_prorated_disability_amounts` (list of decimal), `contributor_assistance_expenses` (money), `contributor_disability_minimum` (money), `descendants_prorated_disability_amounts` (list of decimal), `disability_ascendants` (list of Ascendant), `disability_descendants` (list of Descendant)
- sub-scopes: —
- salidas: `ascendants_disability_allowance` (money), `contributor_disability_allowance` (money), `descendants_disability_allowance` (money), `disability_allowance` (money)

**`TaxpayerPersonalAllowance`**

- entradas: `accrual_date` (date), `taxpayer_birth_date` (date)
- internos: `taxpayer_age` (integer)
- sub-scopes: —
- salidas: `taxpayer_personal_allowance` (money)

**`TotalPersonalAndFamilyAllowance`**

- entradas: `ascendants_allowance` (money), `descendants_allowance` (money), `disability_allowance` (money), `regional_allowance_adjustment` (money), `taxpayer_personal_allowance` (money)
- internos: —
- sub-scopes: —
- salidas: `state_personal_and_family_allowance` (money), `total_personal_and_family_allowance` (money)

#### Estructuras

**`Ascendant`**

- datos: `ascendant_birth_date` (date), `cohabitation_period` (Period), `death_date` (optional of date), `declaration_income` (money), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `non_exempt_annual_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `taxpayers_sharing_minimum` (integer)

**`Descendant`**

- datos: `adoption_or_foster_care_increase_period` (boolean), `death_date` (optional of date), `declaration_income` (money), `descendant_birth_date` (date), `disability_level` (Fiscal_types.DisabilityLevel), `files_declaration` (boolean), `lives_with_taxpayer` (boolean), `non_exempt_annual_income` (money), `requires_assistance_or_reduced_mobility` (boolean), `taxpayers_sharing_minimum` (integer)

### `Movable_capital_income` — `src/lirpf/2026/movable_capital_income.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`GeneralMovableCapital`**

- entradas: `image_rights_in_economic_activity` (boolean), `image_rights_income` (money), `intellectual_property_affected_to_economic_activity` (boolean), `intellectual_property_author_is_taxpayer` (boolean), `intellectual_property_income` (money), `movable_property_lease_income` (money), `movable_property_lease_is_economic_activity` (boolean), `technical_assistance_in_economic_activity` (boolean), `technical_assistance_income` (money)
- internos: `qualifying_image_rights_income` (money), `qualifying_intellectual_property_income` (money), `qualifying_movable_property_lease_income` (money), `qualifying_technical_assistance_income` (money)
- sub-scopes: —
- salidas: `gross_general_movable_capital_income` (money)

**`NetMovableCapitalIncome`**

- entradas: `accrued_in_single_tax_period` (boolean), `administration_and_deposit_expenses` (money), `assistance_technical_and_lease_expenses` (money), `generation_period_exceeds_two_years` (boolean), `gross_general_movable_capital_income` (money), `gross_movable_capital_income` (money), `irregularly_obtained_in_time` (boolean)
- internos: `deductible_expenses` (money), `net_income_before_reduction` (money), `reduction_base` (money), `reduction_qualifies` (boolean)
- sub-scopes: —
- salidas: `movable_capital_income_reduction` (money), `net_general_movable_capital_income` (money), `net_movable_capital_income` (money)

**`SavingsMovableCapital`**

- entradas: `benefits_distributed_from_equity_reserves` (money), `capitalization_insurance_and_annuity_income` (money), `debt_securities_accessory_expenses` (money), `debt_securities_acquisition_value` (money), `debt_securities_transfer_value` (money), `deferred_price_in_habitual_economic_activity` (boolean), `equity_value_of_last_closed_year` (money), `gratuitous_inter_vivos_transmission` (boolean), `interest_income` (money), `price_deferral_consideration` (money), `profit_participation_income` (money), `share_acquisition_value` (money), `share_premium_distribution_amount` (money), `share_premium_from_unlisted_securities` (boolean), `transmission_by_reason_of_death` (boolean), `unavailable_reserves_generated_after_acquisition` (money)
- internos: `applicable_equity_value` (money), `debt_securities_difference` (money), `debt_securities_income` (money), `equity_value_difference` (money), `price_deferral_income` (money), `share_premium_income` (money)
- sub-scopes: —
- salidas: `gross_savings_movable_capital_income` (money)

### `Pf_farming_forestry_and_objective_withholding` — `src/lirpf/2026/pf_farming_forestry_and_objective_withholding.catala_en.md`

Dependencias: —

#### Scopes

**`PfFarmingForestryAndObjectiveWithholding`**

- entradas: `activity_class` (PfEconomicActivityClass), `compensation_payments` (money), `current_and_capital_subsidies` (money), `gross_income_paid` (money), `taxpayer_communicated_direct_estimation_to_payer` (boolean), `withholding_rate` (decimal)
- internos: `direct_estimation_communication_applies` (boolean), `subsidies_and_compensations_amount` (money), `subsidies_and_compensations_excluded` (boolean)
- sub-scopes: —
- salidas: `retention_required` (boolean), `withholding_amount` (money), `withholding_base` (money)

#### Enumeraciones

**`PfEconomicActivityClass`**

- variantes: `AgriculturalOrLivestockActivity`, `PorkOrPoultryFatteningActivity`, `ForestryActivity`, `BusinessActivityUnderObjectiveEstimation`

### `Pf_objective_estimation_installment` — `src/lirpf/2026/pf_objective_estimation_installment.catala_en.md`

Dependencias: —

#### Scopes

**`PfObjectiveEstimationInstallment`**

- entradas: `income_obtained_in_ceuta_or_melilla_with_deduction` (boolean), `objective_estimation_data_base_available` (boolean), `objective_estimation_net_income` (money), `prior_year_net_income` (money), `quarter_sales_or_income_volume` (money), `retentions_and_payments_on_account_for_quarter` (money), `salaried_workers_count` (integer), `voluntary_higher_percentage` (optional of decimal)
- internos: `applicable_percentage` (decimal), `deduction_ceiling` (money), `installment_base` (money), `installment_before_deductions` (money), `percentage_after_ceuta_or_melilla_reduction` (decimal), `prior_year_income_minoracion` (money), `prior_year_minoracion_deduction` (money), `retentions_deduction` (money), `staff_based_percentage` (decimal), `statutory_percentage` (decimal)
- sub-scopes: —
- salidas: `applicable_installment_percentage` (decimal), `installment_payment` (money), `prior_year_minoracion_carried_forward` (money), `retentions_excess_carried_forward` (money)

### `Pf_other_income_withholding` — `src/lirpf/2026/pf_other_income_withholding.catala_en.md`

Dependencias: —

#### Scopes

**`PfImageRightsAndOtherIncomeWithholding`**

- entradas: `gross_income_paid` (money), `withholding_rate` (decimal)
- internos: —
- sub-scopes: —
- salidas: `withholding_amount` (money), `withholding_base` (money)

**`PfPrizesWithholding`**

- entradas: `prize_amount` (money), `prize_under_ley_16_1977_gaming_regulation` (boolean), `withholding_rate` (decimal)
- internos: `retention_excluded` (boolean)
- sub-scopes: —
- salidas: `retention_required` (boolean), `withholding_amount` (money), `withholding_base` (money)

**`PfSubscriptionRightsWithholding`**

- entradas: `amount_obtained_in_the_operation` (money), `amount_received_by_depositary_entity` (money), `withholding_obligor_is_depositary_entity` (boolean), `withholding_rate` (decimal)
- internos: —
- sub-scopes: —
- salidas: `withholding_amount` (money), `withholding_base` (money)

### `Pf_payments_in_kind_on_account` — `src/lirpf/2026/pf_payments_in_kind_on_account.catala_en.md`

Dependencias: —

#### Scopes

**`PfEmploymentPaymentInKindOnAccount`**

- entradas: `employment_withholding_rate` (decimal), `payment_in_kind_value` (money), `promoter_contribution_to_pension_plan_reducing_tax_base` (boolean)
- internos: —
- sub-scopes: —
- salidas: `payment_on_account_amount` (money), `payment_on_account_required` (boolean)

**`PfMovableCapitalPaymentInKindOnAccount`**

- entradas: `acquisition_value_or_cost_for_payer` (money), `agreed_value` (money), `market_value` (money), `movable_capital_withholding_rate` (decimal), `secondary_adjustment_under_article_18_11_lis` (boolean)
- internos: `payment_on_account_base` (decimal)
- sub-scopes: —
- salidas: `payment_on_account_amount` (money)

### `Pf_professional_activity_withholding` — `src/lirpf/2026/pf_professional_activity_withholding.catala_en.md`

Dependencias: —

#### Scopes

**`PfProfessionalActivityWithholding`**

- entradas: `gross_income_paid` (money), `income_obtained_in_ceuta_or_melilla_with_deduction` (boolean), `professional_activity_exercised_in_year_before_start` (boolean), `start_up_conditions_communicated_to_payer` (boolean), `tax_periods_since_activity_start` (integer), `withholding_rate` (decimal)
- internos: `start_up_period_applies` (boolean), `start_up_rate` (decimal), `start_up_seven_percent_applies` (boolean)
- sub-scopes: —
- salidas: `applicable_withholding_rate` (decimal), `withholding_amount` (money), `withholding_base` (money)

### `Pf_urban_lease_withholding` — `src/lirpf/2026/pf_urban_lease_withholding.catala_en.md`

Dependencias: —

#### Scopes

**`PfUrbanLeaseWithholding`**

- entradas: `annual_rent_paid_by_tenant_to_same_landlord` (money), `dwelling_leased_by_company_for_its_employees` (boolean), `landlord_activity_under_group_861_with_non_zero_quota` (boolean), `lease_consideration_excluding_vat` (money), `withholding_rate` (decimal)
- internos: `annual_amount_exclusion_applies` (boolean), `retention_excluded` (boolean)
- sub-scopes: —
- salidas: `retention_required` (boolean), `withholding_amount` (money), `withholding_base` (money)

### `Real_estate_income` — `src/lirpf/2026/real_estate_income.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`NetRealEstateIncome`**

- entradas: `acquisition_cost_satisfied` (money), `age_qualifying_tenant_share` (decimal), `amount_paid_for_all_concepts` (money), `asset` (RealEstateIncomeAsset), `cadastral_value_excluding_land` (money), `claimed_amortization` (money), `doubtful_balances` (money), `doubtful_balances_meet_requirements` (boolean), `dwelling_in_tensioned_residential_market_zone` (boolean), `dwelling_lease` (boolean), `dwelling_rehabilitated_in_previous_two_years` (boolean), `financing_and_repair_expenses` (money), `first_lease_of_the_dwelling` (boolean), `imputed_income` (money), `initial_rent` (money), `landlord_is_gran_tenedor` (boolean), `lessee_is_related_party` (boolean), `maximum_applicable_price_index_limit` (money), `minimum_term_or_last_extension_completed_with_same_tenant` (boolean), `net_income_self_assessed_before_verification` (boolean), `new_contract_by_same_lessor` (boolean), `new_contract_with_a_different_tenant` (boolean), `non_state_taxes_and_charges` (money), `other_necessary_expenses` (money), `previous_contract_rent` (money), `qualifying_social_housing_arrangement` (boolean), `simplified_amortization_coefficient` (decimal), `tacit_extension_of_lease` (boolean), `tenant_age` (integer), `third_party_personal_services` (money), `use_right_is_lifelong` (boolean), `use_right_term_years` (integer), `value_added_tax_or_igic` (money)
- internos: —
- sub-scopes: `deductible_expenses` (scope `RealEstateDeductibleExpenses`), `lease_reduction` (scope `ResidentialLeaseReduction`)
- salidas: `gross_real_estate_income` (money), `net_income_before_reduction` (money), `net_real_estate_income` (money), `residential_lease_reduction` (money)

**`RealEstateDeductibleExpenses`**

- entradas: `acquisition_cost_satisfied` (money), `asset` (RealEstateIncomeAsset), `cadastral_value_excluding_land` (money), `claimed_amortization` (money), `doubtful_balances` (money), `doubtful_balances_meet_requirements` (boolean), `financing_and_repair_expenses` (money), `gross_real_estate_income` (money), `non_state_taxes_and_charges` (money), `other_necessary_expenses` (money), `simplified_amortization_coefficient` (decimal), `third_party_personal_services` (money), `use_right_is_lifelong` (boolean), `use_right_term_years` (integer)
- internos: `amortization_ceiling` (money), `greater_property_value` (money), `use_right_annual_amortization` (money)
- sub-scopes: —
- salidas: `deductible_amortization` (money), `deductible_doubtful_balances` (money), `deductible_financing_and_repair_expenses` (money), `financing_and_repair_carryforward` (money), `total_deductible_expenses` (money)

**`ResidentialLeaseReduction`**

- entradas: `age_qualifying_tenant_share` (decimal), `dwelling_in_tensioned_residential_market_zone` (boolean), `dwelling_lease` (boolean), `dwelling_rehabilitated_in_previous_two_years` (boolean), `first_lease_of_the_dwelling` (boolean), `initial_rent` (money), `landlord_is_gran_tenedor` (boolean), `maximum_applicable_price_index_limit` (money), `minimum_term_or_last_extension_completed_with_same_tenant` (boolean), `net_income_before_reduction` (money), `net_income_self_assessed_before_verification` (boolean), `new_contract_by_same_lessor` (boolean), `new_contract_with_a_different_tenant` (boolean), `previous_contract_rent` (money), `qualifying_social_housing_arrangement` (boolean), `tacit_extension_of_lease` (boolean), `tenant_age` (integer)
- internos: `amount_under_letter_a` (money), `amount_under_letter_a_number_1` (money), `amount_under_letter_b` (money), `amount_under_letter_b_gated` (money), `amount_under_letter_c` (money), `amount_under_letter_d` (money), `highest_applicable_reduction` (money), `initial_rent_variation_rate` (decimal), `rate_under_letter_a_number_3` (decimal), `reduction_before_premises` (money), `reduction_premises_met` (boolean), `tenant_between_18_and_35` (boolean)
- sub-scopes: —
- salidas: `lease_reduction_rate` (decimal), `net_income_after_reduction` (money), `residential_lease_reduction` (money)

#### Enumeraciones

**`RealEstateIncomeAsset`**

- variantes: `Property`, `AttachedMovableAsset`, `UseRight`

### `State_deductions` — `src/lirpf/2026/state_deductions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`DonationsDeduction`**

- entradas: `donations_to_foundations_and_public_utility_associations` (money), `general_taxable_base` (money), `ley_49_2002_deduction_base` (money), `ley_49_2002_effective_rate` (decimal), `political_party_dues_and_contributions` (money), `savings_taxable_base` (money)
- internos: `base_scale_factor` (decimal), `contributor_taxable_base` (money), `deduction_base_limit` (money), `donations_deduction_base` (money), `foundations_and_associations_deduction` (money), `political_party_contribution_base` (money), `political_party_contribution_deduction` (money)
- sub-scopes: —
- salidas: `applied_deduction_base` (money), `donations_deduction` (money), `ley_49_2002_deduction` (money)

**`PrimaryResidenceTransitionalDeduction`**

- entradas: `amounts_paid_in_the_period` (money), `article_68_1_2_2012_wording_applied` (boolean), `deduction_practiced_before_2013` (boolean), `disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017` (boolean), `housing_acquired_or_construction_amounts_paid_before_2013` (boolean), `maximum_annual_deduction_base` (money), `rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017` (boolean), `transitional_housing_deduction_rate` (decimal)
- internos: `any_transitional_route_available` (boolean), `transitional_regime_requirements_met` (boolean), `transitional_regime_requirements_not_met` (boolean)
- sub-scopes: —
- salidas: `primary_residence_transitional_deduction` (money), `primary_residence_transitional_deduction_base` (money)

**`StartupInvestmentDeduction`**

- entradas: `amounts_with_regional_deduction` (money), `entity_and_holding_requirements_met` (boolean), `patrimony_at_period_end` (money), `patrimony_at_period_start` (money), `subscription_amounts_paid` (money)
- internos: `deduction_base_without_limit` (money), `maximum_deduction_base` (money), `patrimony_increase` (money), `patrimony_increase_insufficient` (boolean)
- sub-scopes: —
- salidas: `startup_investment_deduction` (money), `startup_investment_deduction_base` (money)

**`StateNetTaxLiability`**

- entradas: `article_68_1_and_68_6_deductions` (money), `article_68_2_to_68_5_deductions` (money), `electric_vehicle_and_charging_point_deduction` (money), `energy_efficiency_housing_deduction` (money), `state_gross_tax` (money)
- internos: `additional_state_deductions` (money), `article_67_deduction_sum` (money), `half_of_article_68_2_to_68_5_deductions` (money), `state_net_tax_liability_before_floor` (money)
- sub-scopes: —
- salidas: `state_net_tax_liability` (money), `state_net_tax_liability_after_additional_state_deductions` (money)

### `State_gross_tax` — `src/lirpf/2026/state_gross_tax.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`AbroadTaxScales`**

- entradas: —
- internos: —
- sub-scopes: —
- salidas: `abroad_general_scale` (list of Fiscal_math.ScaleBracket), `abroad_savings_scale` (list of Fiscal_math.ScaleBracket)

**`StateGeneralScale`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `minimum_in_general_base` (money), `state_personal_and_family_allowance` (money)
- internos: `art_64_applies` (boolean), `art_64_minimum_subtraction_base` (money), `food_annuities_allowance_increase` (money)
- sub-scopes: `art_64_minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `base_scale` (scope `Fiscal_math.ProgressiveScale`), `food_annuities_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`), `remaining_general_base_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `general_average_tax_rate` (optional of decimal), `general_base_gross_tax` (money), `state_general_scale` (list of Fiscal_math.ScaleBracket)

**`StateGrossTax`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `food_annuities_to_children` (money), `general_taxable_base` (money), `savings_taxable_base` (money), `state_personal_and_family_allowance` (money)
- internos: `minimum_not_in_general_base` (money)
- sub-scopes: `general_base_scale` (scope `StateGeneralScale`), `savings_base_scale` (scope `StateSavingsScale`)
- salidas: `general_base_gross_tax` (money), `minimum_in_general_base` (money), `minimum_in_savings_base` (money), `savings_base_gross_tax` (money), `state_gross_tax` (money)

**`StateSavingsScale`**

- entradas: `minimum_in_savings_base` (money), `savings_taxable_base` (money)
- internos: —
- sub-scopes: `base_scale` (scope `Fiscal_math.ProgressiveScale`), `minimum_scale` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `savings_base_gross_tax` (money), `state_savings_scale` (list of Fiscal_math.ScaleBracket)

### `Tax_base_reductions` — `src/lirpf/2026/tax_base_reductions.catala_en.md`

Dependencias: `Fiscal_types`, `Joint_filing`

#### Scopes

**`PensionPlanReductionLimit`**

- entradas: `business_contributions` (money), `carried_forward_contributions` (money), `company_collective_dependency_premiums` (money), `dependency_insurance_premiums` (money), `disability_plan_contributions_by_related_persons` (money), `disability_plan_contributions_by_taxpayer` (money), `employee_contributions_to_same_instrument` (money), `gross_employment_income_from_contributing_employer` (money), `net_employment_and_business_income` (money), `other_declarants_disability_plan_reductions` (money), `other_declarants_protected_patrimony_reductions` (money), `pension_plan_contributions` (money), `protected_patrimony_contributions` (money), `sectoral_and_own_business_plan_contributions` (money), `spouse_net_employment_and_business_income` (money), `spouse_prevision_social_contributions` (money)
- internos: `business_contribution_increase` (money), `current_year_eligible_contributions` (money), `disability_plan_available_room` (money), `disability_plan_own_reduction` (money), `disability_plan_related_persons_claim` (money), `disability_plan_related_persons_share` (money), `disability_plan_related_persons_total_claims` (money), `limit_after_carried_forward` (money), `protected_patrimony_claim` (money), `protected_patrimony_total_claims` (money), `self_employed_plan_increase` (money), `spouse_meets_income_requirement` (boolean)
- sub-scopes: —
- salidas: `applicable_increases` (money), `company_collective_dependency_premium_reduction` (money), `dependency_insurance_premium_reduction` (money), `disability_plan_reduction` (money), `employee_contribution_cap` (money), `net_income_percentage_limit` (money), `prevision_social_limit` (money), `prevision_social_reduction` (money), `protected_patrimony_reduction` (money), `reduction_applied_to_carried_forward_contributions` (money), `reduction_applied_to_current_year_contributions` (money), `spouse_prevision_social_reduction` (money), `total_prevision_social_reduction` (money)

**`TaxableBases`**

- entradas: `compensatory_pension_and_alimony_reduction` (money), `disability_plan_reduction` (money), `family_unit_modality` (Joint_filing.FamilyUnitModality), `filing_mode` (Fiscal_types.FilingMode), `general_tax_base` (money), `lives_with_parent_of_a_member_child` (boolean), `prevision_social_reduction` (money), `professional_athletes_mutuality_reduction` (money), `protected_patrimony_reduction` (money), `savings_tax_base` (money)
- internos: `compensatory_pension_applied_to_general_base` (money), `compensatory_pension_remaining` (money), `general_base_after_art_51` (money), `general_base_after_art_53` (money), `general_base_after_art_54` (money), `general_base_after_art_55` (money), `general_tax_base_after_joint_filing` (money), `savings_tax_base_after_joint_filing` (money)
- sub-scopes: —
- salidas: `general_reductions_applied` (money), `general_taxable_base` (money), `reduction_applied_to_savings_base` (money), `savings_taxable_base` (money)

### `Tax_bases_integration` — `src/lirpf/2026/tax_bases_integration.catala_en.md`

Dependencias: `Business_objective_and_reductions`, `Capital_gains_exemptions`, `Capital_gains_rules`, `Employment_net`, `Fiscal_types`, `Imputed_income`, `Movable_capital_income`, `Real_estate_income`

#### Scopes

**`GeneralTaxBase`**

- entradas: `business_net_income_after_reductions` (money), `cfc_imputed_income` (money), `corporate_transparency_imputed_income` (money), `excess_related_party_income` (money), `general_capital_gain_or_loss` (money), `image_rights_imputed_income` (money), `imputed_real_estate_income` (money), `net_employment_income` (money), `net_general_movable_capital_income` (money), `net_real_estate_income` (money), `pending_capital_losses_from_prior_years` (money), `tax_haven_iic_imputed_income` (money)
- internos: `capital_gain_or_loss_balance` (money), `compensated_capital_loss` (money), `compensation_limit` (money), `income_and_imputation_balance` (money)
- sub-scopes: —
- salidas: `general_tax_base` (money), `pending_capital_loss_carried_forward` (money)

**`RelatedEntityCapitalIncomeSplit`**

- entradas: `participation_percentage` (decimal), `related_party_capital_ceded` (money), `related_party_equity_value` (money), `related_party_movable_capital_income` (money), `shareholding_relationship` (boolean)
- internos: `excess_capital` (money), `excess_capital_share` (decimal), `relevant_participation_percentage` (decimal)
- sub-scopes: —
- salidas: `excess_related_party_income` (money)

**`SavingsTaxBase`**

- entradas: `excess_related_party_income` (money), `net_movable_capital_income` (money), `pending_movable_capital_income_loss_from_prior_years` (money), `pending_savings_capital_loss_from_prior_years` (money), `savings_capital_gain_or_loss` (money)
- internos: `compensated_movable_capital_loss` (money), `compensated_savings_capital_loss` (money), `movable_capital_income_balance` (money), `savings_capital_balance` (money)
- sub-scopes: —
- salidas: `pending_movable_capital_income_loss_carried_forward` (money), `pending_savings_capital_loss_carried_forward` (money), `savings_tax_base` (money)

### `Withholdings` — `src/lirpf/2026/withholdings.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`EmploymentWithholdingRate`**

- entradas: `children_entitled_to_descendants_allowance` (boolean), `employment_relation_kind` (MinimumWithholdingRateCase), `housing_investment_deduction_communicated` (boolean), `income_obtained_in_ceuta_or_melilla_with_deduction` (boolean), `judicial_food_annuities_for_children` (money), `penitentiary_institution_income` (boolean), `personal_and_family_allowance_for_withholding_rate` (money), `special_employment_relation_with_disability` (boolean), `total_remuneration` (money), `withholding_exclusion_limit` (optional of money), `withholding_rate_base` (money)
- internos: `allowance_not_exceeded` (boolean), `food_annuities_case_applies` (boolean), `general_withholding_rate` (decimal), `housing_deduction_reduction_applies` (boolean), `minimum_rate` (decimal), `minimum_rate_applies` (boolean), `rate_after_ceuta_or_melilla_reduction` (decimal), `rate_after_housing_reduction` (decimal), `rate_before_art_81_exclusion` (decimal), `rate_before_housing_reduction` (decimal), `retention_excluded_by_art_81_1` (boolean), `scale_quota_on_allowance` (money), `scale_quota_on_base` (money), `scale_quota_on_food_annuities` (money), `scale_quota_on_increased_allowance` (money), `scale_quota_on_remaining_base` (money), `withholding_scale` (list of Fiscal_math.ScaleBracket)
- sub-scopes: —
- salidas: `withholding_amount` (money), `withholding_quota` (money), `withholding_rate` (decimal)

**`FixedWithholdings`**

- entradas: `capital_gain_not_computed_under_art_94_1_a` (boolean), `income_class` (WithholdingIncomeClass), `income_obtained_in_ceuta_or_melilla_with_deduction` (boolean), `payer_net_turnover` (money), `payment_on_account_art_92_8` (boolean), `pork_or_poultry_fattening_livestock` (boolean), `prior_year_arts_works_gross_income` (money), `prior_year_economic_and_employment_gross_income` (money), `professional_seven_percent_rate_applies` (boolean), `seven_percent_intellectual_property_rate_applies` (boolean)
- internos: `arts_works_seven_percent_applies` (boolean), `ceuta_or_melilla_reduction_applies` (boolean), `statutory_rate` (decimal), `statutory_rate_is_ceuta_reducible` (boolean)
- sub-scopes: —
- salidas: `withholding_rate` (decimal)

**`QuarterlyInstallmentsMod130`**

- entradas: `activity_started_during_period` (boolean), `current_period_withheld_income_percentage` (decimal), `destines_amounts_to_housing_with_financing` (boolean), `economic_activity_net_income_for_period` (money), `employment_income_with_art_88_1_communication` (boolean), `foreseeable_gross_income_for_tax_period` (money), `housing_construction_or_extension` (boolean), `income_obtained_in_ceuta_or_melilla_with_deduction` (boolean), `previous_installments_without_prior_year_minoracion` (money), `prior_year_net_income` (money), `prior_year_withheld_income_percentage` (decimal), `professional_activity` (boolean), `retentions_and_payments_on_account_for_period` (money), `two_or_more_activities_in_different_ordinals` (boolean), `voluntary_higher_percentage` (optional of decimal)
- internos: `applicable_percentage` (decimal), `housing_deduction` (money), `housing_deduction_applies` (boolean), `installment_before_prior_year_minoracion` (money), `percentage_after_ceuta_or_melilla_reduction` (decimal), `prior_year_minoracion` (money), `reference_withheld_income_percentage` (decimal), `retentions_deduction` (money), `total_deductions` (money), `withholding_obligation_excluded` (boolean)
- sub-scopes: —
- salidas: `installment_obliged` (boolean), `installment_payment` (money)

**`WithholdingExclusionLimit`**

- entradas: `descendants_entitled_to_allowance` (integer), `recipient_receives_public_pension` (boolean), `recipient_receives_unemployment_benefit` (boolean), `taxpayer_situation` (WithholdingExclusionSituation)
- internos: `pension_or_unemployment_increment` (money), `table_limit` (optional of money)
- sub-scopes: —
- salidas: `exclusion_limit` (optional of money)

#### Enumeraciones

**`MinimumWithholdingRateCase`**

- variantes: `NoMinimumRate`, `ContractUnderOneYearOrArtisticSpecialRelation`, `OtherSpecialDependentEmploymentRelation`

**`WithholdingExclusionSituation`**

- variantes: `SingleWidowedDivorcedOrLegallySeparated`, `SpouseIncomeUpTo1500Euros`, `OtherSituations`

**`WithholdingIncomeClass`**

- variantes: `EmploymentBoardMembership`, `CoursesConferencesAndSeminars`, `LiteraryArtisticOrScientificWorks`, `EmploymentArrearsPriorYears`, `MovableCapitalIncome`, `ProfessionalActivity`, `AgriculturalOrLivestockActivity`, `ForestryActivity`, `BusinessActivityUnderObjectiveEstimation`, `CollectiveInvestmentTransferGain`, `PublicForestryUsufructGain`, `SubscriptionRightsTransferGain`, `GamesPrizes`, `UrbanPropertyLease`, `IndustrialPropertyTechnicalAssistanceAndMovablePropertyLease`, `IntellectualPropertyRights`, `ImageExploitationRights`

### `Lis_accounting_policy_change` — `src/lis/2026/lis_accounting_policy_change.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LisAccountingPolicyChange`**

- entradas: `arises_from_accounting_criterion_change` (boolean), `integrated_in_prior_period_taxable_base` (boolean), `relates_to_prior_period_income_or_expense` (boolean), `reserve_charge_or_credit_amount` (money)
- internos: `excluded_by_prior_period_integration` (boolean), `within_scope_of_the_ordinal` (boolean)
- sub-scopes: —
- salidas: `amount_integrated_in_period` (money)

### `Lis_deferred_price_open_interpretations` — `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LisDeferredInstalmentCreditImpairment`**

- entradas: `impairment_loss_amount` (money), `receivable_amount_corresponding_to_integrated_cost_or_rent` (money), `total_receivable_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `outcome` (LisDeferredCreditImpairmentOutcome)

**`LisDeferredPriceAccrualElection`**

- entradas: `accrual_option_elected_in_first_return` (boolean), `operation_accrual_date` (date), `operation_rent` (money), `period_end_date` (date), `tax_period_start_date` (date)
- internos: —
- sub-scopes: —
- salidas: `rent_integrated_in_period` (money)

**`LisDeferredPriceFinancialComponent`**

- entradas: `commercial_transfer_rent` (money), `explicit_or_implicit_financial_component` (money), `financial_component_separable` (boolean)
- internos: —
- sub-scopes: —
- salidas: `outcome` (LisDeferredPriceFinancialOutcome)

**`LisDeferredPricePartialEarlyRealisation`**

- entradas: `amount_early_realised` (money), `deferred_price_pending` (money), `pending_rent_not_integrated` (money)
- internos: —
- sub-scopes: —
- salidas: `rent_integrated_on_early_realisation` (money)

#### Estructuras

**`LisDeferredCreditImpairmentOutcome`**

- datos: `deductible_impairment_loss` (optional of money), `determination_status` (LisDeferredCreditImpairmentStatus)

**`LisDeferredPriceFinancialOutcome`**

- datos: `commercial_rent` (optional of money), `determination_status` (LisDeferredPriceFinancialStatus), `financial_component` (optional of money)

#### Enumeraciones

**`LisDeferredCreditImpairmentStatus`**

- variantes: `ImpairmentDeductionDetermined`, `NoIntegratedCreditAmount`

**`LisDeferredPriceFinancialStatus`**

- variantes: `FinancialComponentSeparated`, `FinancialComponentNotSeparable`

### `Lis_gross_tax` — `src/lis/2026/lis_gross_tax.catala_en.md`

Dependencias: `Fiscal_math`, `Lis_tax_rate`, `Lis_taxable_base`

#### Scopes

**`LisGrossTax`**

- entradas: `accounting_result` (money), `adjustments_certification` (Lis_taxable_base.LisAdjustmentsCertification), `entity_applies_article_105` (boolean), `entity_is_asset_holding_entity` (boolean), `entity_is_newly_created` (boolean), `entity_meets_article_101` (boolean), `loss_offset_limit_certification` (Lis_taxable_base.LisLossOffsetLimitCertification), `net_turnover_previous_period` (money), `positive_base_period_ordinal_as_new_entity` (integer), `prior_period_loss_offset` (money), `tax_adjustments` (list of Lis_taxable_base.LisTaxAdjustment), `tax_period_days` (integer)
- internos: `base_amount_is_published` (boolean), `gross_tax_amount` (optional of money), `gross_tax_status` (LisGrossTaxStatus), `rate_regime_is_unambiguous` (boolean), `taxable_base_when_determined` (money)
- sub-scopes: `base_scope` (scope `Lis_taxable_base.LisTaxableBase`), `rate_scope` (scope `Lis_tax_rate.LisTaxRate`), `scale_scope` (scope `Fiscal_math.ProgressiveScale`)
- salidas: `outcome` (LisGrossTaxOutcome), `scale_applies` (boolean), `single_tax_rate_applies` (boolean)

#### Estructuras

**`LisGrossTaxOutcome`**

- datos: `gross_tax` (optional of money), `gross_tax_status` (LisGrossTaxStatus)

#### Enumeraciones

**`LisGrossTaxStatus`**

- variantes: `GrossTaxDetermined`, `TaxableBaseNotDetermined`, `TaxableBaseNotPositive`, `Article105AdjustmentNotModeled`, `TaxRateRegimeIndeterminate`

### `Lis_instalment_payment` — `src/lis/2026/lis_instalment_payment.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LisInstalmentPaymentObligation`**

- entradas: `entity_under_article_29_4_or_5` (boolean), `net_turnover_previous_twelve_months` (money), `period_instalment_option_exercised` (boolean)
- internos: —
- sub-scopes: —
- salidas: `instalment_payment_required` (boolean), `period_instalment_modality_applies` (boolean), `period_instalment_modality_compulsory` (boolean)

**`LisPeriodInstalmentPayment`**

- entradas: `applicable_tax_rate` (decimal), `partial_period_taxable_base` (money), `period_bonuses` (money), `prior_instalments_of_the_period` (money), `withholdings_and_payments_on_account` (money)
- internos: `gross_instalment_payment` (money), `instalment_percentage` (decimal)
- sub-scopes: —
- salidas: `instalment_payment_amount` (money)

**`LisPriorPeriodInstalmentPayment`**

- entradas: `prior_period_deductions_and_bonuses` (money), `prior_period_gross_tax` (money), `prior_period_withholdings_and_payments_on_account` (money)
- internos: `instalment_payment_base` (money)
- sub-scopes: —
- salidas: `instalment_payment_amount` (money)

### `Lis_loss_offset` — `src/lis/2026/lis_loss_offset.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LisLossOffset`**

- entradas: `acquirer_prior_participation_below_25_percent` (boolean), `debt_waiver_income` (money), `entity_inactive_three_months_before_acquisition` (boolean), `entity_is_asset_holding` (boolean), `entity_is_newly_created` (boolean), `net_turnover_previous_twelve_months` (money), `ownership_acquired_after_period_end` (boolean), `pending_negative_bases` (list of LisNegativeBaseCarryforward), `period_is_entity_extinction` (boolean), `positive_base_periods_as_new_entity` (integer), `prior_taxable_base` (money), `tax_period_days` (integer)
- internos: `applicable_offset_limit` (money), `million_euro_limit` (money), `offset_limit_rate` (decimal), `percentage_limit` (money), `total_pending_negative_bases` (money)
- sub-scopes: —
- salidas: `applied_loss_offset` (money), `offset_limit_applies` (boolean), `remaining_negative_bases` (list of LisNegativeBaseCarryforward)

#### Estructuras

**`LisNegativeBaseCarryforward`**

- datos: `generation_tax_year` (integer), `pending_amount` (money)

### `Lis_net_tax` — `src/lis/2026/lis_net_tax.catala_en.md`

Dependencias: `Lis_gross_tax`, `Lis_taxable_base`

#### Scopes

**`LisNetTax`**

- entradas: `accounting_result` (money), `adjustments_certification` (Lis_taxable_base.LisAdjustmentsCertification), `entity_applies_article_105` (boolean), `entity_is_asset_holding_entity` (boolean), `entity_is_newly_created` (boolean), `entity_meets_article_101` (boolean), `entity_subject_to_article_30_bis` (boolean), `loss_offset_limit_certification` (Lis_taxable_base.LisLossOffsetLimitCertification), `net_tax_adjustments_certification` (LisNetTaxAdjustmentsCertification), `net_turnover_previous_period` (money), `positive_base_period_ordinal_as_new_entity` (integer), `prior_period_loss_offset` (money), `tax_adjustments` (list of Lis_taxable_base.LisTaxAdjustment), `tax_period_days` (integer)
- internos: `gross_tax_amount` (optional of money), `gross_tax_status` (Lis_gross_tax.LisGrossTaxStatus), `net_tax_amount` (optional of money), `net_tax_status` (LisNetTaxStatus)
- sub-scopes: `gross_scope` (scope `Lis_gross_tax.LisGrossTax`)
- salidas: `outcome` (LisNetTaxOutcome)

#### Estructuras

**`LisNetTaxOutcome`**

- datos: `net_tax` (optional of money), `net_tax_status` (LisNetTaxStatus)

#### Enumeraciones

**`LisNetTaxAdjustmentsCertification`**

- variantes: `NetTaxAdjustmentsCertifiedNil`, `NetTaxAdjustmentsPresentOrNotCertified`

**`LisNetTaxStatus`**

- variantes: `NetTaxDetermined`, `GrossTaxNotDetermined`, `NetTaxAdjustmentsPresent`, `Article30BisNotModeled`

### `Lis_non_deductible_expense_reversal` — `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md`

Dependencias: `Fiscal_types`, `Lis_non_deductible_expenses`

#### Scopes

**`LisNonDeductibleExpenseReversal`**

- entradas: `reversals` (list of LisExpenseReversal)
- internos: `outcome_when_determined` (LisReversalOutcome), `reversal_input_status` (LisReversalDeterminationStatus)
- sub-scopes: —
- salidas: `outcome` (LisReversalOutcome)

#### Estructuras

**`LisExpenseReversal`**

- datos: `origin` (LisReversalOrigin), `reversal_amount` (money), `reversal_attribution` (LisReversalAttribution), `reversal_expense_class` (Lis_non_deductible_expenses.LisNonDeductibleExpenseClass)

**`LisReversalAmounts`**

- datos: `integrable_reversal_amount` (money), `non_integrated_reversal_amount` (money)

**`LisReversalOrigin`**

- datos: `already_reversed_deducted_amount` (money), `already_reversed_non_deducted_amount` (money), `origin_deducted_amount` (money), `origin_deduction_cap` (money), `origin_evidence` (LisReversalOriginEvidence), `origin_expense_amount` (money), `origin_non_deducted_amount` (money)

**`LisReversalOutcome`**

- datos: `amounts` (optional of LisReversalAmounts), `reversal_status` (LisReversalDeterminationStatus)

#### Enumeraciones

**`LisReversalAttribution`**

- variantes: `AttributedToDeductedPart`, `AttributedToNonDeductedPart`, `AttributedToBothParts`, `AttributionNotTraceable`

**`LisReversalDeterminationStatus`**

- variantes: `ReversalDetermined`, `ReversalBlockedByMissingOriginEvidence`, `ReversalBlockedByUntraceableAttribution`, `ReversalBlockedByInconsistentAmounts`

**`LisReversalOriginEvidence`**

- variantes: `ReversalOriginDeterminedByExpenseClass`, `ReversalOriginEvidenced`, `ReversalOriginNotAvailable`, `ReversalOriginInconsistent`

### `Lis_non_deductible_expenses` — `src/lis/2026/lis_non_deductible_expenses.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LisNonDeductibleExpenses`**

- entradas: `expenses` (list of LisExpenseItem), `net_turnover_amount` (money)
- internos: `customer_entertainment_deductible_amount` (money), `customer_entertainment_limit` (money), `deductible_amount_by_item` (list of money)
- sub-scopes: —
- salidas: `deductible_expenses` (money), `non_deductible_expenses` (money)

**`LisSeverancePaymentDeduction`**

- entradas: `mandatory_employment_statute_amount` (money), `severance_payment_for_each_recipient` (list of money)
- internos: `deductible_threshold_per_recipient` (money)
- sub-scopes: —
- salidas: `deductible_severance_payments` (money), `non_deductible_severance_payments` (money)

#### Estructuras

**`LisExpenseItem`**

- datos: `effective_transaction_proven` (boolean), `expense_amount` (money), `expense_class` (LisNonDeductibleExpenseClass), `is_correlated_with_income` (boolean), `is_customary_personnel_expense` (boolean), `is_customer_or_supplier_entertainment` (boolean), `is_high_management_director_remuneration` (boolean), `is_sales_promotion_expense` (boolean), `prior_increase_in_taxable_base` (money), `valid_economic_reasons_proven` (boolean)

#### Enumeraciones

**`LisNonDeductibleExpenseClass`**

- variantes: `OwnFundsRemuneration`, `CorporateIncomeTaxAccounting`, `FinesAndPenalties`, `GamblingLosses`, `GiftsAndLiberalities`, `ActsContraryToLegalOrder`, `TaxHavenServices`, `IntragroupAcquisitionFinancingExpenses`, `EquityImpairmentLosses`, `FairValueDecreases`, `DocumentedLegalActsDuty`, `Article38BisDeductedExpenses`

### `Lis_provisions` — `src/lis/2026/lis_provisions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LisProvisionDeduction`**

- entradas: `contributions_meet_article_14_2_requirements` (boolean), `environmental_plan_approved_by_tax_administration` (boolean), `equity_instruments_delivered_to_employees` (boolean), `provision_class` (LisProvisionClass), `provision_expense_amount` (money), `restructuring_refers_to_legal_or_contractual_obligations` (boolean)
- internos: `provision_is_deductible` (boolean)
- sub-scopes: —
- salidas: `deductible_provision_expense` (money), `non_deductible_provision_expense` (money)

**`LisWarrantyProvisionLimit`**

- entradas: `live_sales_with_warranty` (money), `sales_with_warranty_in_period_and_previous_two` (money), `warranty_expenses_in_period_and_previous_two` (money)
- internos: `warranty_expense_ratio` (decimal)
- sub-scopes: —
- salidas: `maximum_warranty_provision_balance` (money)

#### Enumeraciones

**`LisProvisionClass`**

- variantes: `PensionPlanContingencyProvision`, `LongTermEmployeeBenefit`, `ImplicitOrTacitObligationProvision`, `OnerousContractProvision`, `RestructuringProvision`, `SalesReturnRiskProvision`, `CashSettledShareBasedPaymentExpense`, `EquitySettledShareBasedPaymentExpense`, `EnvironmentalActionExpense`

### `Lis_related_party_transactions` — `src/lis/2026/lis_related_party_transactions.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LisCapitalReductionIncome`**

- entradas: `capital_reduction_returns_contributions` (boolean), `market_value_of_element_received` (money), `tax_value_of_participation` (money)
- internos: —
- sub-scopes: —
- salidas: `integrated_income` (money)

**`LisMarketValueIncome`**

- entradas: `market_value_of_element` (money), `tax_value_of_element` (money)
- internos: —
- sub-scopes: —
- salidas: `integrated_income` (money)

**`LisNetFinancialExpensesDeduction`**

- entradas: `acquisition_debt_at_most_70_percent_of_price` (boolean), `entity_is_credit_institution_or_insurer` (boolean), `net_financial_expenses` (money), `operating_profit` (money), `period_is_entity_extinction` (boolean), `tax_period_days` (integer)
- internos: `applicable_financial_expense_limit` (money), `million_euro_limit` (money), `thirty_percent_limit` (money)
- sub-scopes: —
- salidas: `deductible_net_financial_expenses` (money), `non_deductible_net_financial_expenses` (money), `unused_limit_to_carry_forward` (money)

**`LisRelatedPartyDifferenceAllocation`**

- entradas: `agreed_value` (money), `market_value` (money), `participation_percentage` (decimal)
- internos: `difference_favouring_entity` (money), `difference_favouring_partner` (money)
- sub-scopes: —
- salidas: `own_funds_remuneration_amount` (money), `partner_income_amount` (money), `partner_liberality_amount` (money), `partner_profit_distribution_amount` (money)

**`LisRelatedPartyDocumentation`**

- entradas: `counterparty_transactions_amount` (money), `entity_and_counterparty_in_same_fiscal_group` (boolean), `net_turnover_amount` (money), `objective_estimation_related_party_transaction` (boolean), `transaction_is_business_transfer` (boolean), `transaction_is_intangible_asset` (boolean), `transaction_is_real_estate` (boolean), `transaction_is_share_transfer` (boolean)
- internos: `simplified_documentation_applicable` (boolean)
- sub-scopes: —
- salidas: `simplified_documentation_required` (boolean), `specific_documentation_required` (boolean)

**`LisRelatedPartyProfessionalServices`**

- entradas: `average_salary_of_comparable_employees` (money), `comparable_employees_exist` (boolean), `partner_remuneration_amount` (money), `partners_remuneration_over_prior_result` (decimal), `professional_activity_income_share` (decimal), `public_multiple_income_indicator` (money)
- internos: `minimum_remuneration_per_partner` (money)
- sub-scopes: —
- salidas: `market_value_presumption_applicable` (boolean)

### `Lis_tax_rate` — `src/lis/2026/lis_tax_rate.catala_en.md`

Dependencias: `Fiscal_math`, `Fiscal_types`

#### Scopes

**`LisTaxRate`**

- entradas: `entity_is_asset_holding_entity` (boolean), `entity_is_newly_created` (boolean), `entity_meets_article_101` (boolean), `net_turnover_previous_period` (money), `positive_base_period_ordinal_as_new_entity` (integer), `tax_period_days` (integer)
- internos: `microenterprise_scale_applies` (boolean), `microenterprise_scale_first_limit` (money), `new_creation_rate_applies` (boolean), `reduced_dimension_rate_applies` (boolean)
- sub-scopes: —
- salidas: `applicable_scale` (list of Fiscal_math.ScaleBracket), `scale_applies` (boolean), `single_tax_rate` (decimal), `single_tax_rate_applies` (boolean)

### `Lis_taxable_base` — `src/lis/2026/lis_taxable_base.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LisAccountingImputation`**

- entradas: `accounting_record` (LisAccountingRecord), `accounting_record_date` (date), `accounting_record_period_end_date` (date), `accrual_date` (date), `accrual_period_end_date` (date), `freely_or_accelerated_depreciable_asset` (boolean), `item_amount` (money), `item_is_expense` (boolean), `no_lower_taxation_evidence` (list of LisLowerTaxationComparison), `period_end_date` (date), `previous_period_end_date` (date), `reserve_account_backed_by_legal_or_regulatory_norm` (boolean)
- internos: `accounting_record_is_effective` (boolean), `accounting_record_period_earlier_than_accrual_period` (boolean), `accounting_record_period_later_than_accrual_period` (boolean), `affected_period_ends` (list of date), `dates_are_coherent` (boolean), `evidence_covers_every_affected_period` (boolean), `evidence_has_no_unaffected_period` (boolean), `evidence_periods_are_distinct` (boolean), `exception_applies_to_accounting_record_period` (boolean), `exception_is_material` (boolean), `exception_status_when_determined` (LisAccountingRecordExceptionStatus), `expense_recording_requirement_not_met` (boolean), `imputation_outcome_when_determined` (LisImputationOutcome), `imputation_period_is_accounting_record_period` (boolean), `no_lower_taxation_proof_from_evidence` (LisLowerTaxationProof), `no_lower_taxation_proof_is_complete` (boolean)
- sub-scopes: —
- salidas: `outcome` (LisAccountingImputationOutcome)

**`LisDeferredPriceOperation`**

- entradas: `accounting_rent_in_period` (money), `deferred_price_has_financial_component` (boolean), `early_realisation_covers_all_deferred_amounts` (boolean), `early_realisation_date` (optional of date), `entity_applies_accrual_criterion` (boolean), `instalments` (list of LisDeferredInstalment), `last_or_only_instalment_due_date` (date), `operation_accrual_date` (date), `operation_rent` (money), `period_end_date` (date), `previous_period_end_date` (date), `total_consideration` (money)
- internos: `amounts_are_not_negative` (boolean), `deferred_price_inputs_are_coherent` (boolean), `deferred_price_period_exceeds_one_year` (boolean), `due_instalments_through_period_end` (money), `due_instalments_through_previous_period_end` (money), `early_realisation_not_before_operation_accrual` (boolean), `instalments_are_ordered_and_not_before_operation_accrual` (boolean), `instalments_sum_matches_total_consideration` (boolean), `last_instalment_matches_maximum_due_date` (boolean), `outcome_status` (LisDeferredRentStatus), `payable_share_through_period_end` (decimal), `payable_share_through_previous_period_end` (decimal), `pending_rent_amount` (money), `period_closes_are_ordered` (boolean), `period_rent_amount` (money), `rent_imputable_through_period_end` (money), `rent_imputable_through_previous_period_end` (money), `tax_adjustment_delta` (money)
- sub-scopes: —
- salidas: `outcome` (LisDeferredRentOutcome)

**`LisTaxableBase`**

- entradas: `accounting_result` (money), `adjustments_certification` (LisAdjustmentsCertification), `loss_offset_limit_certification` (LisLossOffsetLimitCertification), `prior_period_loss_offset` (money), `tax_adjustments` (list of LisTaxAdjustment)
- internos: `amounts_when_determined` (LisTaxableBaseAmounts), `base_status_when_determined` (LisTaxableBaseStatus), `income_before_loss_offset` (money)
- sub-scopes: —
- salidas: `outcome` (LisTaxableBaseOutcome)

#### Estructuras

**`LisAccountingImputationDetermination`**

- datos: `deductible_expense` (money), `exception_status` (LisAccountingRecordExceptionStatus), `imputation_outcome` (LisImputationOutcome), `integrable_income` (money)

**`LisAccountingImputationOutcome`**

- datos: `determination` (optional of LisAccountingImputationDetermination), `lower_taxation_proof` (LisLowerTaxationProof), `outcome_status` (LisAccountingImputationStatus)

**`LisDeferredInstalment`**

- datos: `instalment_amount` (money), `instalment_due_date` (date)

**`LisDeferredRentAmounts`**

- datos: `pending_rent_not_integrated` (money), `period_rent` (money), `tax_adjustment_amount` (money)

**`LisDeferredRentOutcome`**

- datos: `amounts` (optional of LisDeferredRentAmounts), `imputation_criterion` (LisImputationCriterion), `outcome_status` (LisDeferredRentStatus)

**`LisLowerTaxationComparison`**

- datos: `evidence_period_end` (date), `quota_under_accounting_record` (money), `quota_under_preceding_apartados` (money)

**`LisTaxAdjustment`**

- datos: `adjustment_amount` (money)

**`LisTaxableBaseAmounts`**

- datos: `income_before_loss_offset` (money), `taxable_base` (money)

**`LisTaxableBaseOutcome`**

- datos: `amounts` (optional of LisTaxableBaseAmounts), `base_status` (LisTaxableBaseStatus)

#### Enumeraciones

**`LisAccountingImputationStatus`**

- variantes: `ImputationDetermined`, `ImputationDatesIncoherent`, `ImputationEvidenceIncomplete`

**`LisAccountingRecord`**

- variantes: `ProfitAndLossAccount`, `ReserveAccount`, `NotRecordedInAccounts`

**`LisAccountingRecordExceptionStatus`**

- variantes: `AccountingRecordExceptionNotApplicable`, `AccountingRecordExceptionApplied`, `AccountingRecordExceptionRejectedLowerTaxation`, `AccountingRecordExceptionRejectedProofNotAvailable`

**`LisAdjustmentsCertification`**

- variantes: `AdjustmentsCertifiedComplete`, `AdjustmentsCertifiedIncomplete`

**`LisDeferredRentStatus`**

- variantes: `DeterministicRentComputed`, `DeferredPriceInputsIncoherent`, `NotADeferredPriceOperation`, `FinancialComponentNotSeparable`, `AccrualElectionNotAccredited`, `PartialEarlyRealisationNotDeterminable`

**`LisImputationCriterion`**

- variantes: `DueInstalmentsOfDeferredPrice`, `AccrualNotADeferredOperation`

**`LisImputationOutcome`**

- variantes: `ImputedInPeriodByAccrual`, `ImputedInPeriodByAccountingRecord`, `ImputedInAnotherPeriod`, `ExpenseNotDeductible`

**`LisLossOffsetLimitCertification`**

- variantes: `LossOffsetLimitCertified`, `LossOffsetLimitNotCertified`

**`LisLowerTaxationProof`**

- variantes: `ProvenNoLowerTaxation`, `ProvenLowerTaxation`, `ProofNotAvailable`

**`LisTaxableBaseStatus`**

- variantes: `BaseDeterminedFromCertifiedInputs`, `AdjustmentsNotCertifiedComplete`, `LossOffsetLimitNotCertified`

### `Lis_value_corrections` — `src/lis/2026/lis_value_corrections.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LisAssetImpairmentDeduction`**

- entradas: `article_21_1_a_requirement_met` (boolean), `article_21_1_b_requirement_met` (boolean), `asset_impairment_loss_amount` (money), `participation_in_non_resident_entity` (boolean), `relates_to_debt_securities` (boolean), `relates_to_equity_instruments` (boolean), `relates_to_intangible_assets_including_goodwill` (boolean), `relates_to_property_plant_equipment_or_investment_property` (boolean)
- internos: —
- sub-scopes: —
- salidas: `deductible_asset_impairment_loss` (money), `non_deductible_asset_impairment_loss` (money)

**`LisConstantPercentageDepreciation`**

- entradas: `amortisation_years` (integer), `asset_is_building_furniture_or_fixtures` (boolean)
- internos: `constant_percentage` (decimal), `weighting_factor` (decimal)
- sub-scopes: —
- salidas: `constant_amortisation_percentage` (decimal), `constant_percentage_applicable` (boolean)

**`LisCreditImpairmentDeduction`**

- entradas: `accrual_date` (date), `credit_owed_by_public_law_entity` (boolean), `credit_owed_by_related_party` (boolean), `credit_subject_to_arbitral_or_judicial_proceedings` (boolean), `debtor_declared_in_insolvency_proceedings` (boolean), `debtor_prosecuted_for_asset_concealment` (boolean), `due_date` (date), `global_estimate_of_insolvency_risk` (boolean), `impairment_loss_amount` (money), `obligations_claimed_judicially_or_in_litigation` (boolean), `related_party_liquidation_phase_opened` (boolean)
- internos: `circumstance_concurring` (boolean), `six_month_period_elapsed` (boolean)
- sub-scopes: —
- salidas: `deductible_impairment_loss` (money), `non_deductible_impairment_loss` (money)

**`LisFreeDepreciation`**

- entradas: `investment_in_new_assets` (money), `new_asset_unit_value` (money), `tax_period_days` (integer)
- internos: `free_depreciation_period_limit` (money)
- sub-scopes: —
- salidas: `deductible_free_depreciation` (money)

**`LisIntangibleDepreciationLimit`**

- entradas: `intangible_or_goodwill_amount` (money)
- internos: —
- sub-scopes: —
- salidas: `annual_depreciation_limit` (money)

**`LisStraightLineDepreciation`**

- entradas: `asset_class` (LisDepreciationAssetClass), `asset_value` (money)
- internos: `maximum_amortisation_years` (integer), `maximum_linear_coefficient` (decimal)
- sub-scopes: —
- salidas: `maximum_linear_depreciation` (money)

**`LisSumOfDigitsDepreciation`**

- entradas: `amortisation_years` (integer), `asset_is_building_furniture_or_fixtures` (boolean)
- internos: `sum_of_digits` (integer)
- sub-scopes: —
- salidas: `first_year_depreciation_share` (decimal), `sum_of_digits_applicable` (boolean)

#### Enumeraciones

**`LisDepreciationAssetClass`**

- variantes: `CivilWorksGeneral`, `Pavements`, `MiningInfrastructureAndWorks`, `HydroelectricPowerPlants`, `NuclearPowerPlants`, `CoalPowerPlants`, `RenewablePowerPlants`, `OtherPowerPlants`, `IndustrialBuildings`, `LandExclusivelyForSlagHeaps`, `WarehousesAndDeposits`, `CommercialAdministrativeServiceBuildingsAndDwellings`, `SubstationsTransmissionAndDistributionNetworks`, `Cables`, `OtherInstallations`, `Machinery`, `MedicalAndSimilarEquipment`, `LocomotivesWagonsAndTractionEquipment`, `ShipsAndAircraft`, `InternalTransportElements`, `ExternalTransportElements`, `Lorries`, `Furniture`, `Linen`, `Glassware`, `Tools`, `MouldsMatricesAndModels`, `OtherFixtures`, `ElectronicEquipment`, `DataProcessingEquipment`, `ComputerSystemsAndPrograms`, `CinematographicPhonographicVideoAndAudiovisualProductions`, `OtherElements`

### `Lsc_director_remuneration` — `src/lsc/2026/lsc_director_remuneration.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LscDirectorRemunerationMaximum`**

- entradas: `annual_maximum_approved_by_general_meeting` (money), `directors_remuneration` (list of LscDirectorRemunerationItem)
- internos: `excess_over_approved_maximum` (money), `total_remuneration_of_the_board` (money)
- sub-scopes: —
- salidas: `excess_remuneration` (money), `remuneration_within_approved_maximum` (boolean), `total_annual_remuneration` (money)

**`LscDirectorRemunerationRegime`**

- entradas: `remuneration_system_set_in_bylaws` (boolean)
- internos: —
- sub-scopes: —
- salidas: `office_is_gratuitous` (boolean)

**`LscExecutiveDirectorContract`**

- entradas: `amount_provided_in_contract` (money), `contract_approved_by_the_board` (boolean), `contract_conforms_to_remuneration_policy` (boolean), `executive_functions_remuneration` (money), `unforeseeable_concepts_remuneration` (money)
- internos: `accrued_executive_remuneration` (money), `contractual_amount_applied` (money), `foreseeable_executive_remuneration` (money), `payable_determined` (money), `remuneration_input_out_of_domain` (boolean), `unforeseeable_concepts_applied` (money)
- sub-scopes: —
- salidas: `non_contractual_remuneration` (optional of money), `payable_executive_remuneration` (optional of money), `remuneration_status` (LscExecutiveRemunerationStatus)

#### Estructuras

**`LscDirectorRemunerationItem`**

- datos: `amount` (money), `concept` (LscDirectorRemunerationConcept)

#### Enumeraciones

**`LscDirectorRemunerationConcept`**

- variantes: `FixedAllowance`, `AttendanceFees`, `ProfitParticipation`, `VariableRemunerationWithIndicators`, `SharesOrShareLinkedRemuneration`, `SeveranceIndemnities`, `SavingsOrPensionSchemes`

**`LscExecutiveRemunerationStatus`**

- variantes: `RemunerationDetermined`, `InputOutOfDomain`

### `Lsc_dividend_distribution` — `src/lsc/2026/lsc_dividend_distribution.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LscDividendDistribution`**

- entradas: `distributed_amount` (money), `is_limited_liability_company` (boolean), `partner_paid_in_share` (decimal), `partner_share_in_share_capital` (decimal)
- internos: `partner_share` (decimal)
- sub-scopes: —
- salidas: `partner_dividend` (money)

**`LscDividendDistributionLimit`**

- entradas: `freely_disposable_reserves` (money), `legal_reserve_endowment` (money), `net_assets` (money), `prior_years_losses` (money), `profit_directly_recognised_in_net_assets` (money), `profit_of_the_year` (money), `share_capital` (money)
- internos: `distributable_reserves_and_profit` (money), `net_assets_room_for_distribution` (money), `profit_after_legal_reserve` (money)
- sub-scopes: —
- salidas: `distributable_profit` (money), `net_assets_after_distribution` (money), `profit_applied_to_prior_years_losses` (money)

**`LscResearchAndDevelopmentDistributionLimit`**

- entradas: `available_reserves` (money), `research_and_development_assets` (money)
- internos: —
- sub-scopes: —
- salidas: `available_reserves_required` (money), `distribution_permitted` (boolean)

### `Lsc_interim_dividend` — `src/lsc/2026/lsc_interim_dividend.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LscInterimDividendMaximum`**

- entradas: `estimated_tax_payable` (money), `mandatory_reserve_endowment` (money), `prior_years_losses` (money), `results_since_last_financial_year_end` (money)
- internos: `amounts_deductible_from_results` (money)
- sub-scopes: —
- salidas: `interim_dividend_maximum` (money)

**`LscInterimDividendRequirement`**

- entradas: `agreed_by_general_meeting_or_directors` (boolean), `interim_dividend_amount` (money), `interim_dividend_maximum` (money), `sufficient_liquidity_statement` (boolean)
- internos: `excess_over_maximum` (money)
- sub-scopes: —
- salidas: `interim_dividend_admissible` (boolean), `interim_dividend_excess` (money)

### `Lsc_legal_reserve` — `src/lsc/2026/lsc_legal_reserve.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LscLegalReserveAfterCapitalReduction`**

- entradas: `legal_reserve_balance` (money), `new_share_capital` (money)
- internos: `required_legal_reserve` (money)
- sub-scopes: —
- salidas: `legal_reserve_condition_met` (boolean), `legal_reserve_required_after_reduction` (money)

**`LscLegalReserveAvailability`**

- entradas: `available_reserves` (money), `legal_reserve_balance` (money), `losses_to_be_offset` (money), `share_capital` (money)
- internos: `available_reserves_shortfall` (money), `reserve_ceiling` (money)
- sub-scopes: —
- salidas: `available_reserves_required` (money), `legal_reserve_usable_for_losses` (money), `legal_reserve_within_ceiling` (boolean)

**`LscLegalReserveEndowment`**

- entradas: `legal_reserve_balance` (money), `profit_of_the_year` (money), `share_capital` (money)
- internos: `reserve_amount_missing_from_ceiling` (money), `reserve_ceiling` (money)
- sub-scopes: —
- salidas: `legal_reserve_ceiling` (money), `legal_reserve_endowment` (money), `legal_reserve_reaches_ceiling` (boolean)

### `Lsc_losses_and_dissolution` — `src/lsc/2026/lsc_losses_and_dissolution.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LscDissolutionByCapitalBelowLegalMinimum`**

- entradas: `consequence_of_legal_compliance` (boolean), `minimum_share_capital` (money), `share_capital` (money)
- internos: `capital_below_legal_minimum` (boolean)
- sub-scopes: —
- salidas: `dissolution_by_capital_below_minimum_due` (boolean)

**`LscDissolutionByLosses`**

- entradas: `capital_modified_to_sufficient_amount` (boolean), `insolvency_proceedings_applicable` (boolean), `net_assets` (money), `share_capital` (money)
- internos: `net_assets_below_half` (boolean)
- sub-scopes: —
- salidas: `dissolution_by_losses_due` (boolean), `dissolution_threshold` (money)

**`LscMandatoryCapitalReduction`**

- entradas: `financial_year_elapsed_without_recovery` (boolean), `is_public_limited_company` (boolean), `net_assets` (money), `share_capital` (money)
- internos: `net_assets_below_two_thirds` (boolean)
- sub-scopes: —
- salidas: `mandatory_capital_reduction_due` (boolean), `mandatory_reduction_threshold` (money)

### `Lsc_minimum_capital` — `src/lsc/2026/lsc_minimum_capital.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LscCapitalBelowLegalMinimum`**

- entradas: `consequence_of_legal_compliance` (boolean), `minimum_share_capital` (money), `subscribed_capital` (money)
- internos: —
- sub-scopes: —
- salidas: `capital_below_legal_minimum` (boolean)

**`LscMinimumShareCapital`**

- entradas: `is_limited_liability_company` (boolean)
- internos: —
- sub-scopes: —
- salidas: `minimum_share_capital` (money)

**`LscSubMinimumCapitalRules`**

- entradas: `equity_insufficient_to_meet_social_obligations` (boolean), `is_limited_liability_company` (boolean), `legal_reserve_balance` (money), `profit_of_the_year` (money), `share_capital` (money)
- internos: `reserve_amount_missing_from_threshold` (money), `rules_apply` (boolean), `sub_minimum_capital_threshold` (money)
- sub-scopes: —
- salidas: `mandatory_reserve_endowment` (money), `partners_solidary_liability_amount` (money), `sub_minimum_capital_rules_apply` (boolean)

### `Lsc_own_shares` — `src/lsc/2026/lsc_own_shares.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LscLimitedLiabilityOwnSharesAcquisition`**

- entradas: `acquisition_case` (LscOwnSharesAcquisitionCase), `authorised_by_general_meeting` (boolean), `charged_to_profits_or_freely_disposable_reserves` (boolean), `separated_excluded_or_restricted_shareholding` (boolean)
- internos: `case_requirements_met` (boolean)
- sub-scopes: —
- salidas: `acquisition_null` (boolean), `acquisition_permitted` (boolean)

**`LscOwnSharesAuthorisationDuration`**

- entradas: `acquisition_date` (date), `authorisation_date` (date)
- internos: —
- sub-scopes: —
- salidas: `acquisition_within_authorisation` (boolean), `authorisation_end_date` (date)

**`LscOwnSharesIndisposableReserve`**

- entradas: `parent_shares_amount_in_assets` (money), `shares_still_held` (boolean)
- internos: —
- sub-scopes: —
- salidas: `indisposable_reserve_amount` (money)

**`LscPublicLimitedOwnSharesLimit`**

- entradas: `acquired_own_shares_nominal_value` (money), `equity_recognised_in_annual_accounts` (money), `group_own_shares_nominal_value` (money), `legal_and_statutory_indisposable_reserves` (money), `nominal_and_share_premium_recorded_as_liability` (money), `prior_own_shares_nominal_value` (money), `profit_directly_recognised_in_equity` (money), `share_capital` (money), `uncalled_subscribed_capital` (money)
- internos: `net_assets_condition_met` (boolean), `own_shares_percentage` (decimal)
- sub-scopes: —
- salidas: `net_assets_condition_met_for_acquisition` (boolean), `net_assets_for_acquisition` (money), `own_shares_acquisition_permitted` (boolean), `own_shares_nominal_limit` (money)

#### Enumeraciones

**`LscOwnSharesAcquisitionCase`**

- variantes: `UniversalPatrimonyGratuitousTitleOrJudicialAward`, `CapitalReductionAgreementExecution`, `AcquisitionUnderArticle109_3`, `AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves`

### `Lsc_profit_sharing_remuneration` — `src/lsc/2026/lsc_profit_sharing_remuneration.catala_en.md`

Dependencias: `Fiscal_types`

#### Scopes

**`LscDirectorProfitSharingAmount`**

- entradas: `distributable_profit` (money), `is_limited_liability_company` (boolean), `legal_reserve_endowment` (money), `nominal_share_value` (money), `percentage_applicable` (decimal), `profit_for_the_year` (money), `statutory_preferential_dividend_percentage` (decimal), `statutory_reserve_endowment` (money)
- internos: `priority_dividend_percentage` (decimal), `profit_available_for_sharing` (money)
- sub-scopes: —
- salidas: `priority_dividend_amount` (money), `profit_sharing_amount` (money)

**`LscDirectorProfitSharingPercentage`**

- entradas: `general_meeting_percentage` (decimal), `is_limited_liability_company` (boolean), `statutory_maximum_percentage` (decimal)
- internos: `applicable_percentage` (decimal)
- sub-scopes: —
- salidas: `percentage_applicable` (decimal), `statutory_maximum_exceeded` (boolean)

**`LscShareBasedDirectorRemuneration`**

- entradas: `general_meeting_agreement` (boolean), `maximum_shares_agreed` (integer), `share_based_remuneration_set_in_bylaws` (boolean), `shares_assigned_in_the_year` (integer)
- internos: `shares_exceeding_agreed_maximum` (integer)
- sub-scopes: —
- salidas: `share_based_remuneration_applicable` (boolean), `shares_exceeding_agreement` (integer)

## 3. Índice alfabético

| Símbolo | Clase | Módulo | Archivo |
| :--- | :--- | :--- | :--- |
| `AbatementCoefficientsDT9` | scope | `Capital_gains_exemptions` | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` |
| `AbatementCoefficientsDT92025` | scope | `Capital_gains_exemptions_2025` | `src/lirpf/2025/capital_gains_exemptions_2025.catala_en.md` |
| `AbroadTaxScales` | scope | `State_gross_tax` | `src/lirpf/2026/state_gross_tax.catala_en.md` |
| `AbroadTaxScales2022` | scope | `State_gross_tax_2022` | `src/lirpf/2022/state_gross_tax_2022.catala_en.md` |
| `AbroadTaxScales2023` | scope | `State_gross_tax_2023` | `src/lirpf/2023/state_gross_tax_2023.catala_en.md` |
| `AbroadTaxScales2024` | scope | `State_gross_tax_2024` | `src/lirpf/2024/state_gross_tax_2024.catala_en.md` |
| `AbroadTaxScales2025` | scope | `State_gross_tax_2025` | `src/lirpf/2025/state_gross_tax_2025.catala_en.md` |
| `AlavaAgeDeduction` | scope | `Alava_age_deduction` | `src/ccaa/2026/alava/alava_age_deduction.catala_en.md` |
| `AlavaDisabilityPlan` | structure | `Alava_social_security_reductions` | `src/ccaa/2026/alava/alava_social_security_reductions.catala_en.md` |
| `AlavaEmploymentGrossIncome` | scope | `Alava_employment_income` | `src/ccaa/2026/alava/alava_employment_income.catala_en.md` |
| `AlavaEmploymentIncomeItem` | structure | `Alava_employment_income` | `src/ccaa/2026/alava/alava_employment_income.catala_en.md` |
| `AlavaEmploymentIncomeKind` | enumeration | `Alava_employment_income` | `src/ccaa/2026/alava/alava_employment_income.catala_en.md` |
| `AlavaEmploymentNetIncome` | scope | `Alava_employment_net` | `src/ccaa/2026/alava/alava_employment_net.catala_en.md` |
| `AlavaEmploymentPay` | scope | `Alava_employment_pay` | `src/ccaa/2026/alava/alava_employment_pay.catala_en.md` |
| `AlavaFamilyAmounts` | structure | `Alava_family_deductions` | `src/ccaa/2026/alava/alava_family_deductions.catala_en.md` |
| `AlavaFamilyDeductions` | scope | `Alava_family_deductions` | `src/ccaa/2026/alava/alava_family_deductions.catala_en.md` |
| `AlavaFamilyMember` | structure | `Alava_family_deductions` | `src/ccaa/2026/alava/alava_family_deductions.catala_en.md` |
| `AlavaFamilyRelation` | enumeration | `Alava_family_deductions` | `src/ccaa/2026/alava/alava_family_deductions.catala_en.md` |
| `AlavaFamilyTotals` | scope | `Alava_family_deductions` | `src/ccaa/2026/alava/alava_family_deductions.catala_en.md` |
| `AlavaGeneralScale` | scope | `Alava_scale` | `src/ccaa/2026/alava/alava_scale.catala_en.md` |
| `AlavaGrossTax` | scope | `Alava_gross_tax` | `src/ccaa/2026/alava/alava_gross_tax.catala_en.md` |
| `AlavaHousingBenefit` | scope | `Alava_employment_pay` | `src/ccaa/2026/alava/alava_employment_pay.catala_en.md` |
| `AlavaHousingMonth` | structure | `Alava_employment_pay` | `src/ccaa/2026/alava/alava_employment_pay.catala_en.md` |
| `AlavaIncomeIntegration` | scope | `Alava_income_integration` | `src/ccaa/2026/alava/alava_income_integration.catala_en.md` |
| `AlavaIntegration` | structure | `Alava_employment_income` | `src/ccaa/2026/alava/alava_employment_income.catala_en.md` |
| `AlavaIntegrationRate` | scope | `Alava_employment_income` | `src/ccaa/2026/alava/alava_employment_income.catala_en.md` |
| `AlavaListedSecuritiesSpecialLevy` | scope | `Alava_listed_securities` | `src/ccaa/2026/alava/alava_listed_securities.catala_en.md` |
| `AlavaMemberRights` | scope | `Alava_family_deductions` | `src/ccaa/2026/alava/alava_family_deductions.catala_en.md` |
| `AlavaPendingDescendantDeduction` | structure | `Alava_settlement` | `src/ccaa/2026/alava/alava_settlement.catala_en.md` |
| `AlavaReducedAmounts` | structure | `Alava_employment_income` | `src/ccaa/2026/alava/alava_employment_income.catala_en.md` |
| `AlavaSavingsScale` | scope | `Alava_scale` | `src/ccaa/2026/alava/alava_scale.catala_en.md` |
| `AlavaSettlement` | scope | `Alava_settlement` | `src/ccaa/2026/alava/alava_settlement.catala_en.md` |
| `AlavaSocialSecurityReductions` | scope | `Alava_social_security_reductions` | `src/ccaa/2026/alava/alava_social_security_reductions.catala_en.md` |
| `AlavaTaxLiability` | scope | `Alava_settlement` | `src/ccaa/2026/alava/alava_settlement.catala_en.md` |
| `AlavaTaxableBase` | scope | `Alava_taxable_base` | `src/ccaa/2026/alava/alava_taxable_base.catala_en.md` |
| `AllowanceGeneratingAscendants` | scope | `Minimo_personal` | `src/lirpf/2026/minimo_personal.catala_en.md` |
| `AllowanceGeneratingAscendants2022` | scope | `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` |
| `AllowanceGeneratingAscendants2023` | scope | `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` |
| `AllowanceGeneratingAscendants2024` | scope | `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` |
| `AllowanceGeneratingAscendants2025` | scope | `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` |
| `AllowanceGeneratingDescendants` | scope | `Minimo_personal` | `src/lirpf/2026/minimo_personal.catala_en.md` |
| `AllowanceGeneratingDescendants2022` | scope | `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` |
| `AllowanceGeneratingDescendants2023` | scope | `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` |
| `AllowanceGeneratingDescendants2024` | scope | `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` |
| `AllowanceGeneratingDescendants2025` | scope | `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` |
| `AndaluciaAscendantsAllowance` | scope | `Andalucia_minimum` | `src/ccaa/2026/andalucia/andalucia_minimum.catala_en.md` |
| `AndaluciaAscendantsAllowance2024` | scope | `Andalucia_minimum_2024` | `src/ccaa/2024/andalucia/andalucia_minimum_2024.catala_en.md` |
| `AndaluciaAscendantsAllowance2025` | scope | `Andalucia_minimum_2025` | `src/ccaa/2025/andalucia/andalucia_minimum_2025.catala_en.md` |
| `AndaluciaBirthAdoptionOrFosterDeduction` | scope | `Andalucia_birth_and_adoption_deductions` | `src/ccaa/2026/andalucia/andalucia_birth_and_adoption_deductions.catala_en.md` |
| `AndaluciaCeliacDiseaseFamilyDeduction` | scope | `Andalucia_sport_veterinary_and_celiac_deductions` | `src/ccaa/2026/andalucia/andalucia_sport_veterinary_and_celiac_deductions.catala_en.md` |
| `AndaluciaCompanyInvestmentDeduction` | scope | `Andalucia_company_investment_deduction` | `src/ccaa/2026/andalucia/andalucia_company_investment_deduction.catala_en.md` |
| `AndaluciaDependentCareContributionsDeduction` | scope | `Andalucia_care_deductions` | `src/ccaa/2026/andalucia/andalucia_care_deductions.catala_en.md` |
| `AndaluciaDescendantsAllowance` | scope | `Andalucia_minimum` | `src/ccaa/2026/andalucia/andalucia_minimum.catala_en.md` |
| `AndaluciaDescendantsAllowance2024` | scope | `Andalucia_minimum_2024` | `src/ccaa/2024/andalucia/andalucia_minimum_2024.catala_en.md` |
| `AndaluciaDescendantsAllowance2025` | scope | `Andalucia_minimum_2025` | `src/ccaa/2025/andalucia/andalucia_minimum_2025.catala_en.md` |
| `AndaluciaDisabilityAllowance` | scope | `Andalucia_minimum` | `src/ccaa/2026/andalucia/andalucia_minimum.catala_en.md` |
| `AndaluciaDisabilityAllowance2024` | scope | `Andalucia_minimum_2024` | `src/ccaa/2024/andalucia/andalucia_minimum_2024.catala_en.md` |
| `AndaluciaDisabilityAllowance2025` | scope | `Andalucia_minimum_2025` | `src/ccaa/2025/andalucia/andalucia_minimum_2025.catala_en.md` |
| `AndaluciaDisabledPersonAssistanceDeduction` | scope | `Andalucia_care_deductions` | `src/ccaa/2026/andalucia/andalucia_care_deductions.catala_en.md` |
| `AndaluciaEcologicalDonationsDeduction` | scope | `Andalucia_legal_defence_and_donations_deductions` | `src/ccaa/2026/andalucia/andalucia_legal_defence_and_donations_deductions.catala_en.md` |
| `AndaluciaEducationExpensesDeduction` | scope | `Andalucia_education_deduction` | `src/ccaa/2026/andalucia/andalucia_education_deduction.catala_en.md` |
| `AndaluciaGeneralScale` | scope | `Andalucia_scale` | `src/ccaa/2026/andalucia/andalucia_scale.catala_en.md` |
| `AndaluciaGeneralScale2023` | scope | `Andalucia_scale_2023` | `src/ccaa/2023/andalucia/andalucia_scale_2023.catala_en.md` |
| `AndaluciaGeneralScale2024` | scope | `Andalucia_scale_2024` | `src/ccaa/2024/andalucia/andalucia_scale_2024.catala_en.md` |
| `AndaluciaGeneralScale2025` | scope | `Andalucia_scale_2025` | `src/ccaa/2025/andalucia/andalucia_scale_2025.catala_en.md` |
| `AndaluciaGrossTax` | scope | `Andalucia_scale` | `src/ccaa/2026/andalucia/andalucia_scale.catala_en.md` |
| `AndaluciaHouseholdEmploymentDeduction` | scope | `Andalucia_care_deductions` | `src/ccaa/2026/andalucia/andalucia_care_deductions.catala_en.md` |
| `AndaluciaInternationalAdoptionDeduction` | scope | `Andalucia_birth_and_adoption_deductions` | `src/ccaa/2026/andalucia/andalucia_birth_and_adoption_deductions.catala_en.md` |
| `AndaluciaLargeFamilyDeduction` | scope | `Andalucia_family_deductions` | `src/ccaa/2026/andalucia/andalucia_family_deductions.catala_en.md` |
| `AndaluciaLegalDefenceExpensesDeduction` | scope | `Andalucia_legal_defence_and_donations_deductions` | `src/ccaa/2026/andalucia/andalucia_legal_defence_and_donations_deductions.catala_en.md` |
| `AndaluciaMinimumAllocation` | scope | `Andalucia_scale` | `src/ccaa/2026/andalucia/andalucia_scale.catala_en.md` |
| `AndaluciaPersonalAndFamilyAllowance` | scope | `Andalucia_minimum` | `src/ccaa/2026/andalucia/andalucia_minimum.catala_en.md` |
| `AndaluciaPersonalAndFamilyAllowance2024` | scope | `Andalucia_minimum_2024` | `src/ccaa/2024/andalucia/andalucia_minimum_2024.catala_en.md` |
| `AndaluciaPersonalAndFamilyAllowance2025` | scope | `Andalucia_minimum_2025` | `src/ccaa/2025/andalucia/andalucia_minimum_2025.catala_en.md` |
| `AndaluciaPrimaryResidenceInvestmentDeduction` | scope | `Andalucia_housing_deductions` | `src/ccaa/2026/andalucia/andalucia_housing_deductions.catala_en.md` |
| `AndaluciaPrimaryResidenceRentDeduction` | scope | `Andalucia_housing_deductions` | `src/ccaa/2026/andalucia/andalucia_housing_deductions.catala_en.md` |
| `AndaluciaSavingsScale` | scope | `Andalucia_scale` | `src/ccaa/2026/andalucia/andalucia_scale.catala_en.md` |
| `AndaluciaSingleParentFamilyDeduction` | scope | `Andalucia_family_deductions` | `src/ccaa/2026/andalucia/andalucia_family_deductions.catala_en.md` |
| `AndaluciaSportAndPhysicalActivityDeduction` | scope | `Andalucia_sport_veterinary_and_celiac_deductions` | `src/ccaa/2026/andalucia/andalucia_sport_veterinary_and_celiac_deductions.catala_en.md` |
| `AndaluciaSpouseDisabilityDeduction` | scope | `Andalucia_disability_deductions` | `src/ccaa/2026/andalucia/andalucia_disability_deductions.catala_en.md` |
| `AndaluciaTaxLiability` | scope | `Andalucia_tax_liability` | `src/ccaa/2026/andalucia/andalucia_tax_liability.catala_en.md` |
| `AndaluciaTaxpayerAllowance` | scope | `Andalucia_minimum` | `src/ccaa/2026/andalucia/andalucia_minimum.catala_en.md` |
| `AndaluciaTaxpayerAllowance2024` | scope | `Andalucia_minimum_2024` | `src/ccaa/2024/andalucia/andalucia_minimum_2024.catala_en.md` |
| `AndaluciaTaxpayerAllowance2025` | scope | `Andalucia_minimum_2025` | `src/ccaa/2025/andalucia/andalucia_minimum_2025.catala_en.md` |
| `AndaluciaTaxpayerDisabilityDeduction` | scope | `Andalucia_disability_deductions` | `src/ccaa/2026/andalucia/andalucia_disability_deductions.catala_en.md` |
| `AndaluciaTaxpayerMinimum2023` | scope | `Andalucia_minimum_2023` | `src/ccaa/2023/andalucia/andalucia_minimum_2023.catala_en.md` |
| `AndaluciaVeterinaryExpensesDeduction` | scope | `Andalucia_sport_veterinary_and_celiac_deductions` | `src/ccaa/2026/andalucia/andalucia_sport_veterinary_and_celiac_deductions.catala_en.md` |
| `AragonAutonomyTrainingDeduction` | scope | `Aragon_support_classes_and_autonomy_training_deductions` | `src/ccaa/2026/aragon/aragon_support_classes_and_autonomy_training_deductions.catala_en.md` |
| `AragonBirthOrAdoptionChild` | structure | `Aragon_adoption_and_first_child_deductions` | `src/ccaa/2026/aragon/aragon_adoption_and_first_child_deductions.catala_en.md` |
| `AragonBornOrAdoptedChild` | structure | `Aragon_birth_and_disability_deductions` | `src/ccaa/2026/aragon/aragon_birth_and_disability_deductions.catala_en.md` |
| `AragonChildcareDeduction` | scope | `Aragon_childcare_deduction` | `src/ccaa/2026/aragon/aragon_childcare_deduction.catala_en.md` |
| `AragonChildcareExpense` | structure | `Aragon_childcare_deduction` | `src/ccaa/2026/aragon/aragon_childcare_deduction.catala_en.md` |
| `AragonDacionEnPagoRentDeduction` | scope | `Aragon_rent_deductions` | `src/ccaa/2026/aragon/aragon_rent_deductions.catala_en.md` |
| `AragonDependentCareDeduction` | scope | `Aragon_dependent_care_deduction` | `src/ccaa/2026/aragon/aragon_dependent_care_deduction.catala_en.md` |
| `AragonDependentPerson` | structure | `Aragon_dependent_care_deduction` | `src/ccaa/2026/aragon/aragon_dependent_care_deduction.catala_en.md` |
| `AragonDepopulationResidenceDeduction` | scope | `Aragon_depopulation_residence_deduction` | `src/ccaa/2026/aragon/aragon_depopulation_residence_deduction.catala_en.md` |
| `AragonDescendantTrainingExpense` | structure | `Aragon_support_classes_and_autonomy_training_deductions` | `src/ccaa/2026/aragon/aragon_support_classes_and_autonomy_training_deductions.catala_en.md` |
| `AragonDisabledChildBirthDeduction` | scope | `Aragon_birth_and_disability_deductions` | `src/ccaa/2026/aragon/aragon_birth_and_disability_deductions.catala_en.md` |
| `AragonEcologicalAndResearchDonationsDeduction` | scope | `Aragon_ecological_and_research_donations_deduction` | `src/ccaa/2026/aragon/aragon_ecological_and_research_donations_deduction.catala_en.md` |
| `AragonFirstAndSecondChildRuralDeduction` | scope | `Aragon_adoption_and_first_child_deductions` | `src/ccaa/2026/aragon/aragon_adoption_and_first_child_deductions.catala_en.md` |
| `AragonGeneralScale` | scope | `Aragon_scale` | `src/ccaa/2026/aragon/aragon_scale.catala_en.md` |
| `AragonGrossTax` | scope | `Aragon_scale` | `src/ccaa/2026/aragon/aragon_scale.catala_en.md` |
| `AragonInternationalAdoptionDeduction` | scope | `Aragon_adoption_and_first_child_deductions` | `src/ccaa/2026/aragon/aragon_adoption_and_first_child_deductions.catala_en.md` |
| `AragonMABExpansionInvestmentDeduction` | scope | `Aragon_investment_deductions` | `src/ccaa/2026/aragon/aragon_investment_deductions.catala_en.md` |
| `AragonMinimumAllocation` | scope | `Aragon_scale` | `src/ccaa/2026/aragon/aragon_scale.catala_en.md` |
| `AragonNewCompanyInvestmentDeduction` | scope | `Aragon_investment_deductions` | `src/ccaa/2026/aragon/aragon_investment_deductions.catala_en.md` |
| `AragonOver70Deduction` | scope | `Aragon_senior_and_transport_deductions` | `src/ccaa/2026/aragon/aragon_senior_and_transport_deductions.catala_en.md` |
| `AragonRuralHousingDeduction` | scope | `Aragon_rural_housing_deductions` | `src/ccaa/2026/aragon/aragon_rural_housing_deductions.catala_en.md` |
| `AragonSavingsScale` | scope | `Aragon_scale` | `src/ccaa/2026/aragon/aragon_scale.catala_en.md` |
| `AragonSchoolMaterialsDeduction` | scope | `Aragon_school_materials_deduction` | `src/ccaa/2026/aragon/aragon_school_materials_deduction.catala_en.md` |
| `AragonSchoolMaterialsExpense` | structure | `Aragon_school_materials_deduction` | `src/ccaa/2026/aragon/aragon_school_materials_deduction.catala_en.md` |
| `AragonSocialEconomyInvestmentDeduction` | scope | `Aragon_investment_deductions` | `src/ccaa/2026/aragon/aragon_investment_deductions.catala_en.md` |
| `AragonSocialHousingRentDeduction` | scope | `Aragon_rent_deductions` | `src/ccaa/2026/aragon/aragon_rent_deductions.catala_en.md` |
| `AragonSupportClassesDeduction` | scope | `Aragon_support_classes_and_autonomy_training_deductions` | `src/ccaa/2026/aragon/aragon_support_classes_and_autonomy_training_deductions.catala_en.md` |
| `AragonTaxLiability` | scope | `Aragon_tax_liability` | `src/ccaa/2026/aragon/aragon_tax_liability.catala_en.md` |
| `AragonTerrorismVictimHousingDeduction` | scope | `Aragon_rural_housing_deductions` | `src/ccaa/2026/aragon/aragon_rural_housing_deductions.catala_en.md` |
| `AragonThirdOrLaterChildDeduction` | scope | `Aragon_birth_and_disability_deductions` | `src/ccaa/2026/aragon/aragon_birth_and_disability_deductions.catala_en.md` |
| `AragonTransportPassDeduction` | scope | `Aragon_senior_and_transport_deductions` | `src/ccaa/2026/aragon/aragon_senior_and_transport_deductions.catala_en.md` |
| `Ascendant` | structure | `Minimo_personal` | `src/lirpf/2026/minimo_personal.catala_en.md` |
| `Ascendant2022` | structure | `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` |
| `Ascendant2023` | structure | `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` |
| `Ascendant2024` | structure | `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` |
| `Ascendant2025` | structure | `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` |
| `AscendantsAllowance` | scope | `Minimo_personal` | `src/lirpf/2026/minimo_personal.catala_en.md` |
| `AscendantsAllowance2022` | scope | `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` |
| `AscendantsAllowance2023` | scope | `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` |
| `AscendantsAllowance2024` | scope | `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` |
| `AscendantsAllowance2025` | scope | `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` |
| `AsturiasAlsSubsidyDeduction` | scope | `Asturias_subsidy_and_celiac_deductions` | `src/ccaa/2026/asturias/asturias_subsidy_and_celiac_deductions.catala_en.md` |
| `AsturiasAscendantsMinimum` | scope | `Asturias_taxpayer_and_ascendants_minimum` | `src/ccaa/2026/asturias/asturias_taxpayer_and_ascendants_minimum.catala_en.md` |
| `AsturiasCeliacDeduction` | scope | `Asturias_subsidy_and_celiac_deductions` | `src/ccaa/2026/asturias/asturias_subsidy_and_celiac_deductions.catala_en.md` |
| `AsturiasChildcareDeduction` | scope | `Asturias_childcare_deductions` | `src/ccaa/2026/asturias/asturias_childcare_deductions.catala_en.md` |
| `AsturiasChildcareExpense` | structure | `Asturias_childcare_deductions` | `src/ccaa/2026/asturias/asturias_childcare_deductions.catala_en.md` |
| `AsturiasCollectiveHousingDeduction` | scope | `Asturias_housing_and_vehicle_deductions` | `src/ccaa/2026/asturias/asturias_housing_and_vehicle_deductions.catala_en.md` |
| `AsturiasCompanyInvestmentDeduction` | scope | `Asturias_company_investment_deduction` | `src/ccaa/2026/asturias/asturias_company_investment_deduction.catala_en.md` |
| `AsturiasDepopulationBirthDeduction` | scope | `Asturias_birth_and_adoption_deductions` | `src/ccaa/2026/asturias/asturias_birth_and_adoption_deductions.catala_en.md` |
| `AsturiasDescendantCareDeduction` | scope | `Asturias_childcare_deductions` | `src/ccaa/2026/asturias/asturias_childcare_deductions.catala_en.md` |
| `AsturiasDescendantsMinimum` | scope | `Asturias_descendants_minimum` | `src/ccaa/2026/asturias/asturias_descendants_minimum.catala_en.md` |
| `AsturiasDisabilityMinimum` | scope | `Asturias_disability_minimum` | `src/ccaa/2026/asturias/asturias_disability_minimum.catala_en.md` |
| `AsturiasDisabledHousingDeduction` | scope | `Asturias_home_acquisition_deductions` | `src/ccaa/2026/asturias/asturias_home_acquisition_deductions.catala_en.md` |
| `AsturiasElectricVehicleDeduction` | scope | `Asturias_housing_and_vehicle_deductions` | `src/ccaa/2026/asturias/asturias_housing_and_vehicle_deductions.catala_en.md` |
| `AsturiasEmancipationDeduction` | scope | `Asturias_emancipation_and_vital_expenses_deductions` | `src/ccaa/2026/asturias/asturias_emancipation_and_vital_expenses_deductions.catala_en.md` |
| `AsturiasFamilyFosterCareDeduction` | scope | `Asturias_foster_care_deductions` | `src/ccaa/2026/asturias/asturias_foster_care_deductions.catala_en.md` |
| `AsturiasForestCertificationDeduction` | scope | `Asturias_forest_certification_deduction` | `src/ccaa/2026/asturias/asturias_forest_certification_deduction.catala_en.md` |
| `AsturiasGeneralScale` | scope | `Asturias_scale` | `src/ccaa/2026/asturias/asturias_scale.catala_en.md` |
| `AsturiasGrossTax` | scope | `Asturias_scale` | `src/ccaa/2026/asturias/asturias_scale.catala_en.md` |
| `AsturiasInternationalAdoptionDeduction` | scope | `Asturias_birth_and_adoption_deductions` | `src/ccaa/2026/asturias/asturias_birth_and_adoption_deductions.catala_en.md` |
| `AsturiasLargeFamilyCategory` | enumeration | `Asturias_family_deductions` | `src/ccaa/2026/asturias/asturias_family_deductions.catala_en.md` |
| `AsturiasLargeFamilyDeduction` | scope | `Asturias_family_deductions` | `src/ccaa/2026/asturias/asturias_family_deductions.catala_en.md` |
| `AsturiasLeaseManagementExpensesDeduction` | scope | `Asturias_rent_deductions` | `src/ccaa/2026/asturias/asturias_rent_deductions.catala_en.md` |
| `AsturiasMinimumAllocation` | scope | `Asturias_scale` | `src/ccaa/2026/asturias/asturias_scale.catala_en.md` |
| `AsturiasMultipleBirthDeduction` | scope | `Asturias_birth_and_adoption_deductions` | `src/ccaa/2026/asturias/asturias_birth_and_adoption_deductions.catala_en.md` |
| `AsturiasNewSelfEmploymentDeduction` | scope | `Asturias_selfemployment_and_transport_deductions` | `src/ccaa/2026/asturias/asturias_selfemployment_and_transport_deductions.catala_en.md` |
| `AsturiasNonRemuneratedFosterCareDeduction` | scope | `Asturias_foster_care_deductions` | `src/ccaa/2026/asturias/asturias_foster_care_deductions.catala_en.md` |
| `AsturiasProtectedHousingDeduction` | scope | `Asturias_home_acquisition_deductions` | `src/ccaa/2026/asturias/asturias_home_acquisition_deductions.catala_en.md` |
| `AsturiasPublicTransportDeduction` | scope | `Asturias_selfemployment_and_transport_deductions` | `src/ccaa/2026/asturias/asturias_selfemployment_and_transport_deductions.catala_en.md` |
| `AsturiasRelocationDeduction` | scope | `Asturias_qualification_and_relocation_deductions` | `src/ccaa/2026/asturias/asturias_qualification_and_relocation_deductions.catala_en.md` |
| `AsturiasRentDeduction` | scope | `Asturias_rent_deductions` | `src/ccaa/2026/asturias/asturias_rent_deductions.catala_en.md` |
| `AsturiasSavingsScale` | scope | `Asturias_scale` | `src/ccaa/2026/asturias/asturias_scale.catala_en.md` |
| `AsturiasSchoolExpense` | structure | `Asturias_school_materials_deduction` | `src/ccaa/2026/asturias/asturias_school_materials_deduction.catala_en.md` |
| `AsturiasSchoolMaterialsDeduction` | scope | `Asturias_school_materials_deduction` | `src/ccaa/2026/asturias/asturias_school_materials_deduction.catala_en.md` |
| `AsturiasSingleParentFamilyDeduction` | scope | `Asturias_family_deductions` | `src/ccaa/2026/asturias/asturias_family_deductions.catala_en.md` |
| `AsturiasTaxLiability` | scope | `Asturias_tax_liability` | `src/ccaa/2026/asturias/asturias_tax_liability.catala_en.md` |
| `AsturiasTaxpayerMinimum` | scope | `Asturias_taxpayer_and_ascendants_minimum` | `src/ccaa/2026/asturias/asturias_taxpayer_and_ascendants_minimum.catala_en.md` |
| `AsturiasTrainingExpensesDeduction` | scope | `Asturias_qualification_and_relocation_deductions` | `src/ccaa/2026/asturias/asturias_qualification_and_relocation_deductions.catala_en.md` |
| `AsturiasVitalExpensesDeduction` | scope | `Asturias_emancipation_and_vital_expenses_deductions` | `src/ccaa/2026/asturias/asturias_emancipation_and_vital_expenses_deductions.catala_en.md` |
| `AsturiasWorkAccidentDescendantsDeduction` | scope | `Asturias_work_accident_descendants_deduction` | `src/ccaa/2026/asturias/asturias_work_accident_descendants_deduction.catala_en.md` |
| `AutonomousCity` | enumeration | `Fiscal_types` | `src/core/fiscal_types.catala_en.md` |
| `BalearicIslandsAdoptionDeduction` | scope | `BalearicIslands_birth_and_adoption_deductions` | `src/ccaa/2026/illes_balears/balearicislands_birth_and_adoption_deductions.catala_en.md` |
| `BalearicIslandsAscendantsAllowance` | scope | `BalearicIslands_minimum` | `src/ccaa/2026/illes_balears/balearicislands_minimum.catala_en.md` |
| `BalearicIslandsBirthDeduction` | scope | `BalearicIslands_birth_and_adoption_deductions` | `src/ccaa/2026/illes_balears/balearicislands_birth_and_adoption_deductions.catala_en.md` |
| `BalearicIslandsCareRecipient` | structure | `BalearicIslands_care_deductions` | `src/ccaa/2026/illes_balears/balearicislands_care_deductions.catala_en.md` |
| `BalearicIslandsCatalanLanguageDonationsDeduction` | scope | `BalearicIslands_language_and_third_sector_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_language_and_third_sector_donations_deductions.catala_en.md` |
| `BalearicIslandsChildcareDeduction` | scope | `BalearicIslands_care_deductions` | `src/ccaa/2026/illes_balears/balearicislands_care_deductions.catala_en.md` |
| `BalearicIslandsCivilProtectionEmergencyAidDeduction` | scope | `BalearicIslands_subsidy_average_rate_deductions` | `src/ccaa/2026/illes_balears/balearicislands_subsidy_average_rate_deductions.catala_en.md` |
| `BalearicIslandsCompanyInvestment` | structure | `BalearicIslands_company_investment_deduction` | `src/ccaa/2026/illes_balears/balearicislands_company_investment_deduction.catala_en.md` |
| `BalearicIslandsCompanyInvestmentDeduction` | scope | `BalearicIslands_company_investment_deduction` | `src/ccaa/2026/illes_balears/balearicislands_company_investment_deduction.catala_en.md` |
| `BalearicIslandsCulturalPatronageDeduction` | scope | `BalearicIslands_cultural_and_research_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_cultural_and_research_donations_deductions.catala_en.md` |
| `BalearicIslandsDescendantsAllowance` | scope | `BalearicIslands_minimum` | `src/ccaa/2026/illes_balears/balearicislands_minimum.catala_en.md` |
| `BalearicIslandsDestinationIsland` | enumeration | `BalearicIslands_selfemployment_and_hard_to_fill_deductions` | `src/ccaa/2026/illes_balears/balearicislands_selfemployment_and_hard_to_fill_deductions.catala_en.md` |
| `BalearicIslandsDisabilityAllowance` | scope | `BalearicIslands_minimum` | `src/ccaa/2026/illes_balears/balearicislands_minimum.catala_en.md` |
| `BalearicIslandsDisabilityDeduction` | scope | `BalearicIslands_disability_and_ela_deductions` | `src/ccaa/2026/illes_balears/balearicislands_disability_and_ela_deductions.catala_en.md` |
| `BalearicIslandsDisabilityType` | enumeration | `BalearicIslands_disability_and_ela_deductions` | `src/ccaa/2026/illes_balears/balearicislands_disability_and_ela_deductions.catala_en.md` |
| `BalearicIslandsDisabledFamilyMember` | structure | `BalearicIslands_disability_and_ela_deductions` | `src/ccaa/2026/illes_balears/balearicislands_disability_and_ela_deductions.catala_en.md` |
| `BalearicIslandsElaExpensesDeduction` | scope | `BalearicIslands_disability_and_ela_deductions` | `src/ccaa/2026/illes_balears/balearicislands_disability_and_ela_deductions.catala_en.md` |
| `BalearicIslandsElderlyOrDisabledCareDeduction` | scope | `BalearicIslands_care_deductions` | `src/ccaa/2026/illes_balears/balearicislands_care_deductions.catala_en.md` |
| `BalearicIslandsForeignLanguageLearningDeduction` | scope | `BalearicIslands_education_deductions` | `src/ccaa/2026/illes_balears/balearicislands_education_deductions.catala_en.md` |
| `BalearicIslandsGeneralScale` | scope | `BalearicIslands_scale` | `src/ccaa/2026/illes_balears/balearicislands_scale.catala_en.md` |
| `BalearicIslandsGrossTax` | scope | `BalearicIslands_scale` | `src/ccaa/2026/illes_balears/balearicislands_scale.catala_en.md` |
| `BalearicIslandsHardToFillPostDeduction` | scope | `BalearicIslands_selfemployment_and_hard_to_fill_deductions` | `src/ccaa/2026/illes_balears/balearicislands_selfemployment_and_hard_to_fill_deductions.catala_en.md` |
| `BalearicIslandsHigherEducationAwayFromIslandDeduction` | scope | `BalearicIslands_education_deductions` | `src/ccaa/2026/illes_balears/balearicislands_education_deductions.catala_en.md` |
| `BalearicIslandsIllegallyOccupiedHomeDeduction` | scope | `BalearicIslands_landlord_and_occupied_home_deductions` | `src/ccaa/2026/illes_balears/balearicislands_landlord_and_occupied_home_deductions.catala_en.md` |
| `BalearicIslandsJobRelocationRentDeduction` | scope | `BalearicIslands_rent_deductions` | `src/ccaa/2026/illes_balears/balearicislands_rent_deductions.catala_en.md` |
| `BalearicIslandsLandlordExpensesDeduction` | scope | `BalearicIslands_landlord_and_occupied_home_deductions` | `src/ccaa/2026/illes_balears/balearicislands_landlord_and_occupied_home_deductions.catala_en.md` |
| `BalearicIslandsLandlordInsurancePremiumDeduction` | scope | `BalearicIslands_landlord_and_occupied_home_deductions` | `src/ccaa/2026/illes_balears/balearicislands_landlord_and_occupied_home_deductions.catala_en.md` |
| `BalearicIslandsLeaseRenewalDeduction` | scope | `BalearicIslands_landlord_and_occupied_home_deductions` | `src/ccaa/2026/illes_balears/balearicislands_landlord_and_occupied_home_deductions.catala_en.md` |
| `BalearicIslandsMiddleEastWarAidDeduction` | scope | `BalearicIslands_subsidy_average_rate_deductions` | `src/ccaa/2026/illes_balears/balearicislands_subsidy_average_rate_deductions.catala_en.md` |
| `BalearicIslandsMinimumAllocation` | scope | `BalearicIslands_scale` | `src/ccaa/2026/illes_balears/balearicislands_scale.catala_en.md` |
| `BalearicIslandsPersonalAndFamilyAllowance` | scope | `BalearicIslands_minimum` | `src/ccaa/2026/illes_balears/balearicislands_minimum.catala_en.md` |
| `BalearicIslandsPrimaryResidenceRentDeduction` | scope | `BalearicIslands_rent_deductions` | `src/ccaa/2026/illes_balears/balearicislands_rent_deductions.catala_en.md` |
| `BalearicIslandsResearchDonationsDeduction` | scope | `BalearicIslands_cultural_and_research_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_cultural_and_research_donations_deductions.catala_en.md` |
| `BalearicIslandsSavingsScale` | scope | `BalearicIslands_scale` | `src/ccaa/2026/illes_balears/balearicislands_scale.catala_en.md` |
| `BalearicIslandsSelfEmploymentStartupDeduction` | scope | `BalearicIslands_selfemployment_and_hard_to_fill_deductions` | `src/ccaa/2026/illes_balears/balearicislands_selfemployment_and_hard_to_fill_deductions.catala_en.md` |
| `BalearicIslandsSportsPatronageDeduction` | scope | `BalearicIslands_cultural_and_research_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_cultural_and_research_donations_deductions.catala_en.md` |
| `BalearicIslandsSustainabilityInvestmentDeduction` | scope | `BalearicIslands_home_sustainability_and_mortgage_deductions` | `src/ccaa/2026/illes_balears/balearicislands_home_sustainability_and_mortgage_deductions.catala_en.md` |
| `BalearicIslandsTaxLiability` | scope | `BalearicIslands_tax_liability` | `src/ccaa/2026/illes_balears/balearicislands_tax_liability.catala_en.md` |
| `BalearicIslandsTaxpayerAllowance` | scope | `BalearicIslands_minimum` | `src/ccaa/2026/illes_balears/balearicislands_minimum.catala_en.md` |
| `BalearicIslandsTextbooksDeduction` | scope | `BalearicIslands_education_deductions` | `src/ccaa/2026/illes_balears/balearicislands_education_deductions.catala_en.md` |
| `BalearicIslandsThalidomideAidDeduction` | scope | `BalearicIslands_subsidy_average_rate_deductions` | `src/ccaa/2026/illes_balears/balearicislands_subsidy_average_rate_deductions.catala_en.md` |
| `BalearicIslandsThirdSectorDonationsDeduction` | scope | `BalearicIslands_language_and_third_sector_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_language_and_third_sector_donations_deductions.catala_en.md` |
| `BalearicIslandsVariableMortgageInterestDeduction` | scope | `BalearicIslands_home_sustainability_and_mortgage_deductions` | `src/ccaa/2026/illes_balears/balearicislands_home_sustainability_and_mortgage_deductions.catala_en.md` |
| `BasqueHistoricalTerritory` | enumeration | `Fiscal_types` | `src/core/fiscal_types.catala_en.md` |
| `BeckhamDisplacementTiming` | enumeration | `Beckham_regime` | `src/lirpf/2026/beckham_regime.catala_en.md` |
| `BeckhamEligibility` | scope | `Beckham_regime` | `src/lirpf/2026/beckham_regime.catala_en.md` |
| `BeckhamEmploymentWithholding` | scope | `Beckham_regime` | `src/lirpf/2026/beckham_regime.catala_en.md` |
| `BeckhamFamilyMemberEligibility` | scope | `Beckham_regime` | `src/lirpf/2026/beckham_regime.catala_en.md` |
| `BeckhamFamilyRelationship` | enumeration | `Beckham_regime` | `src/lirpf/2026/beckham_regime.catala_en.md` |
| `BeckhamTaxLiability` | scope | `Beckham_regime` | `src/lirpf/2026/beckham_regime.catala_en.md` |
| `BizkaiaAffectedAssets` | scope | `Bizkaia_business_income` | `src/ccaa/2026/bizkaia/bizkaia_business_income.catala_en.md` |
| `BizkaiaAgeDeduction` | scope | `Bizkaia_age_deduction` | `src/ccaa/2026/bizkaia/bizkaia_age_deduction.catala_en.md` |
| `BizkaiaAscendant` | structure | `Bizkaia_ascendants_and_disability_deduction` | `src/ccaa/2026/bizkaia/bizkaia_ascendants_and_disability_deduction.catala_en.md` |
| `BizkaiaAscendantsDeduction` | scope | `Bizkaia_ascendants_and_disability_deduction` | `src/ccaa/2026/bizkaia/bizkaia_ascendants_and_disability_deduction.catala_en.md` |
| `BizkaiaBenefitInKindKind` | enumeration | `Bizkaia_benefit_in_kind` | `src/ccaa/2026/bizkaia/bizkaia_benefit_in_kind.catala_en.md` |
| `BizkaiaBenefitInKindValuation` | scope | `Bizkaia_benefit_in_kind` | `src/ccaa/2026/bizkaia/bizkaia_benefit_in_kind.catala_en.md` |
| `BizkaiaBusinessIncome` | scope | `Bizkaia_business_income` | `src/ccaa/2026/bizkaia/bizkaia_business_income.catala_en.md` |
| `BizkaiaBusinessIncomeItem` | structure | `Bizkaia_business_income` | `src/ccaa/2026/bizkaia/bizkaia_business_income.catala_en.md` |
| `BizkaiaBusinessIncomeKind` | enumeration | `Bizkaia_business_income` | `src/ccaa/2026/bizkaia/bizkaia_business_income.catala_en.md` |
| `BizkaiaCapitalGainOrLoss` | scope | `Bizkaia_capital_gains` | `src/ccaa/2026/bizkaia/bizkaia_capital_gains.catala_en.md` |
| `BizkaiaCapitalGainsExemption` | scope | `Bizkaia_capital_gains_exemptions` | `src/ccaa/2026/bizkaia/bizkaia_capital_gains_exemptions.catala_en.md` |
| `BizkaiaCapitalGainsExemptionGround` | enumeration | `Bizkaia_capital_gains_exemptions` | `src/ccaa/2026/bizkaia/bizkaia_capital_gains_exemptions.catala_en.md` |
| `BizkaiaCareDeduction` | scope | `Bizkaia_care_deductions` | `src/ccaa/2026/bizkaia/bizkaia_care_deductions.catala_en.md` |
| `BizkaiaCarePauseDeduction` | scope | `Bizkaia_care_deductions` | `src/ccaa/2026/bizkaia/bizkaia_care_deductions.catala_en.md` |
| `BizkaiaChargingPointDeduction` | scope | `Bizkaia_energy_and_vehicle_deductions` | `src/ccaa/2026/bizkaia/bizkaia_energy_and_vehicle_deductions.catala_en.md` |
| `BizkaiaDeductibleExpensesWithAmount` | scope | `Bizkaia_business_direct_estimation` | `src/ccaa/2026/bizkaia/bizkaia_business_direct_estimation.catala_en.md` |
| `BizkaiaDeductionCarryforward` | scope | `Bizkaia_deduction_carryforward` | `src/ccaa/2026/bizkaia/bizkaia_deduction_carryforward.catala_en.md` |
| `BizkaiaDependencyDegree` | enumeration | `Bizkaia_ascendants_and_disability_deduction` | `src/ccaa/2026/bizkaia/bizkaia_ascendants_and_disability_deduction.catala_en.md` |
| `BizkaiaDescendant` | structure | `Bizkaia_descendants_deduction` | `src/ccaa/2026/bizkaia/bizkaia_descendants_deduction.catala_en.md` |
| `BizkaiaDescendantsAlimonyDeduction` | scope | `Bizkaia_descendants_deduction` | `src/ccaa/2026/bizkaia/bizkaia_descendants_deduction.catala_en.md` |
| `BizkaiaDescendantsDeduction` | scope | `Bizkaia_descendants_deduction` | `src/ccaa/2026/bizkaia/bizkaia_descendants_deduction.catala_en.md` |
| `BizkaiaDisabilityOrDependencyDeduction` | scope | `Bizkaia_ascendants_and_disability_deduction` | `src/ccaa/2026/bizkaia/bizkaia_ascendants_and_disability_deduction.catala_en.md` |
| `BizkaiaDisabledRelative` | structure | `Bizkaia_ascendants_and_disability_deduction` | `src/ccaa/2026/bizkaia/bizkaia_ascendants_and_disability_deduction.catala_en.md` |
| `BizkaiaDoubleTaxationDeduction` | scope | `Bizkaia_double_taxation_and_dues_deductions` | `src/ccaa/2026/bizkaia/bizkaia_double_taxation_and_dues_deductions.catala_en.md` |
| `BizkaiaElectricVehicleDeduction` | scope | `Bizkaia_energy_and_vehicle_deductions` | `src/ccaa/2026/bizkaia/bizkaia_energy_and_vehicle_deductions.catala_en.md` |
| `BizkaiaEmploymentGrossIncome` | scope | `Bizkaia_employment_income` | `src/ccaa/2026/bizkaia/bizkaia_employment_income.catala_en.md` |
| `BizkaiaEmploymentIncomeItem` | structure | `Bizkaia_employment_income` | `src/ccaa/2026/bizkaia/bizkaia_employment_income.catala_en.md` |
| `BizkaiaEmploymentIncomeKind` | enumeration | `Bizkaia_employment_income` | `src/ccaa/2026/bizkaia/bizkaia_employment_income.catala_en.md` |
| `BizkaiaEmploymentNetIncome` | scope | `Bizkaia_employment_net` | `src/ccaa/2026/bizkaia/bizkaia_employment_net.catala_en.md` |
| `BizkaiaEnergyEfficiencyDeduction` | scope | `Bizkaia_energy_and_vehicle_deductions` | `src/ccaa/2026/bizkaia/bizkaia_energy_and_vehicle_deductions.catala_en.md` |
| `BizkaiaEstimatedIncomeValuation` | scope | `Bizkaia_benefit_in_kind` | `src/ccaa/2026/bizkaia/bizkaia_benefit_in_kind.catala_en.md` |
| `BizkaiaEuropeanFundsDeduction` | scope | `Bizkaia_business_investment_deductions` | `src/ccaa/2026/bizkaia/bizkaia_business_investment_deductions.catala_en.md` |
| `BizkaiaExemptIncome` | scope | `Bizkaia_exempt_income` | `src/ccaa/2026/bizkaia/bizkaia_exempt_income.catala_en.md` |
| `BizkaiaExemptIncomeItem` | structure | `Bizkaia_exempt_income` | `src/ccaa/2026/bizkaia/bizkaia_exempt_income.catala_en.md` |
| `BizkaiaExemptIncomeKind` | enumeration | `Bizkaia_exempt_income` | `src/ccaa/2026/bizkaia/bizkaia_exempt_income.catala_en.md` |
| `BizkaiaFamilyUnitModality` | enumeration | `Bizkaia_family_unit` | `src/ccaa/2026/bizkaia/bizkaia_family_unit.catala_en.md` |
| `BizkaiaFamilyUnitReduction` | scope | `Bizkaia_family_unit` | `src/ccaa/2026/bizkaia/bizkaia_family_unit.catala_en.md` |
| `BizkaiaGeneralScale` | scope | `Bizkaia_scale` | `src/ccaa/2026/bizkaia/bizkaia_scale.catala_en.md` |
| `BizkaiaGrossTax` | scope | `Bizkaia_scale` | `src/ccaa/2026/bizkaia/bizkaia_scale.catala_en.md` |
| `BizkaiaHousingAcquisitionDeduction` | scope | `Bizkaia_housing_deductions` | `src/ccaa/2026/bizkaia/bizkaia_housing_deductions.catala_en.md` |
| `BizkaiaIncomeIntegration` | scope | `Bizkaia_income_integration` | `src/ccaa/2026/bizkaia/bizkaia_income_integration.catala_en.md` |
| `BizkaiaJointFilingLimits` | scope | `Bizkaia_family_unit` | `src/ccaa/2026/bizkaia/bizkaia_family_unit.catala_en.md` |
| `BizkaiaListedSecuritiesSpecialLevy` | scope | `Bizkaia_settlement` | `src/ccaa/2026/bizkaia/bizkaia_settlement.catala_en.md` |
| `BizkaiaMovableCapitalIncome` | scope | `Bizkaia_savings_capital_income` | `src/ccaa/2026/bizkaia/bizkaia_savings_capital_income.catala_en.md` |
| `BizkaiaMovableCapitalIncomeItem` | structure | `Bizkaia_savings_capital_income` | `src/ccaa/2026/bizkaia/bizkaia_savings_capital_income.catala_en.md` |
| `BizkaiaMovableCapitalIncomeKind` | enumeration | `Bizkaia_savings_capital_income` | `src/ccaa/2026/bizkaia/bizkaia_savings_capital_income.catala_en.md` |
| `BizkaiaNewCompanyInvestment` | structure | `Bizkaia_business_investment_deductions` | `src/ccaa/2026/bizkaia/bizkaia_business_investment_deductions.catala_en.md` |
| `BizkaiaNewCompanyInvestmentDeduction` | scope | `Bizkaia_business_investment_deductions` | `src/ccaa/2026/bizkaia/bizkaia_business_investment_deductions.catala_en.md` |
| `BizkaiaPreferenceSocialPlanDeduction` | scope | `Bizkaia_social_security_deductions` | `src/ccaa/2026/bizkaia/bizkaia_social_security_deductions.catala_en.md` |
| `BizkaiaPrimaryResidenceRentDeduction` | scope | `Bizkaia_protected_assets_and_rent_deductions` | `src/ccaa/2026/bizkaia/bizkaia_protected_assets_and_rent_deductions.catala_en.md` |
| `BizkaiaProtectedAssetsDeduction` | scope | `Bizkaia_protected_assets_and_rent_deductions` | `src/ccaa/2026/bizkaia/bizkaia_protected_assets_and_rent_deductions.catala_en.md` |
| `BizkaiaProtectedRehabilitationDeduction` | scope | `Bizkaia_housing_deductions` | `src/ccaa/2026/bizkaia/bizkaia_housing_deductions.catala_en.md` |
| `BizkaiaRealEstateIncome` | scope | `Bizkaia_real_estate_income` | `src/ccaa/2026/bizkaia/bizkaia_real_estate_income.catala_en.md` |
| `BizkaiaRealEstateItem` | structure | `Bizkaia_real_estate_income` | `src/ccaa/2026/bizkaia/bizkaia_real_estate_income.catala_en.md` |
| `BizkaiaRealEstateUse` | enumeration | `Bizkaia_real_estate_income` | `src/ccaa/2026/bizkaia/bizkaia_real_estate_income.catala_en.md` |
| `BizkaiaReincorporationDeduction` | scope | `Bizkaia_care_deductions` | `src/ccaa/2026/bizkaia/bizkaia_care_deductions.catala_en.md` |
| `BizkaiaRelativeRelation` | enumeration | `Bizkaia_ascendants_and_disability_deduction` | `src/ccaa/2026/bizkaia/bizkaia_ascendants_and_disability_deduction.catala_en.md` |
| `BizkaiaResidence` | scope | `Bizkaia_residence` | `src/ccaa/2026/bizkaia/bizkaia_residence.catala_en.md` |
| `BizkaiaSavingsScale` | scope | `Bizkaia_scale` | `src/ccaa/2026/bizkaia/bizkaia_scale.catala_en.md` |
| `BizkaiaSelfEmployedEmploymentPlanDeduction` | scope | `Bizkaia_social_security_deductions` | `src/ccaa/2026/bizkaia/bizkaia_social_security_deductions.catala_en.md` |
| `BizkaiaSettlement` | scope | `Bizkaia_settlement` | `src/ccaa/2026/bizkaia/bizkaia_settlement.catala_en.md` |
| `BizkaiaSimplifiedDirectEstimation` | scope | `Bizkaia_business_direct_estimation` | `src/ccaa/2026/bizkaia/bizkaia_business_direct_estimation.catala_en.md` |
| `BizkaiaSocialSecurityReduction` | scope | `Bizkaia_social_security_reductions` | `src/ccaa/2026/bizkaia/bizkaia_social_security_reductions.catala_en.md` |
| `BizkaiaTaxLiability` | scope | `Bizkaia_tax_liability` | `src/ccaa/2026/bizkaia/bizkaia_tax_liability.catala_en.md` |
| `BizkaiaTaxableBase` | scope | `Bizkaia_taxable_base` | `src/ccaa/2026/bizkaia/bizkaia_taxable_base.catala_en.md` |
| `BizkaiaUnionAndPartyDuesDeduction` | scope | `Bizkaia_double_taxation_and_dues_deductions` | `src/ccaa/2026/bizkaia/bizkaia_double_taxation_and_dues_deductions.catala_en.md` |
| `BizkaiaVehicleExpenseLimits` | scope | `Bizkaia_business_direct_estimation` | `src/ccaa/2026/bizkaia/bizkaia_business_direct_estimation.catala_en.md` |
| `BizkaiaWidowhoodDeduction` | scope | `Bizkaia_age_deduction` | `src/ccaa/2026/bizkaia/bizkaia_age_deduction.catala_en.md` |
| `BizkaiaWorkerParticipationDeduction` | scope | `Bizkaia_business_investment_deductions` | `src/ccaa/2026/bizkaia/bizkaia_business_investment_deductions.catala_en.md` |
| `BusinessIncomeReductions` | scope | `Business_objective_and_reductions` | `src/lirpf/2026/business_objective_and_reductions.catala_en.md` |
| `CanariasAidReducedDeductionBase` | scope | `Canarias_deduction_limits` | `src/ccaa/2026/canarias/canarias_deduction_limits.catala_en.md` |
| `CanariasAscendantsAllowance` | scope | `Canarias_minimum` | `src/ccaa/2026/canarias/canarias_minimum.catala_en.md` |
| `CanariasBirthOrAdoptionDeduction` | scope | `Canarias_birth_and_large_family_deductions` | `src/ccaa/2026/canarias/canarias_birth_and_large_family_deductions.catala_en.md` |
| `CanariasBuiltHeritageRestorationDeduction` | scope | `Canarias_built_heritage_and_home_investment_deductions` | `src/ccaa/2026/canarias/canarias_built_heritage_and_home_investment_deductions.catala_en.md` |
| `CanariasChildcareDeduction` | scope | `Canarias_foster_care_and_childcare_deductions` | `src/ccaa/2026/canarias/canarias_foster_care_and_childcare_deductions.catala_en.md` |
| `CanariasChildcareExpense` | structure | `Canarias_foster_care_and_childcare_deductions` | `src/ccaa/2026/canarias/canarias_foster_care_and_childcare_deductions.catala_en.md` |
| `CanariasCompanyInvestmentDeduction` | scope | `Canarias_company_investment_deduction` | `src/ccaa/2026/canarias/canarias_company_investment_deduction.catala_en.md` |
| `CanariasCulturalDonationsDeduction` | scope | `Canarias_cultural_and_nonprofit_donations` | `src/ccaa/2026/canarias/canarias_cultural_and_nonprofit_donations.catala_en.md` |
| `CanariasDeductionIncomeLimit` | scope | `Canarias_deduction_limits` | `src/ccaa/2026/canarias/canarias_deduction_limits.catala_en.md` |
| `CanariasDeductionsTotalLimit` | scope | `Canarias_deduction_limits` | `src/ccaa/2026/canarias/canarias_deduction_limits.catala_en.md` |
| `CanariasDeedInLieuRentDeduction` | scope | `Canarias_primary_residence_rent_deductions` | `src/ccaa/2026/canarias/canarias_primary_residence_rent_deductions.catala_en.md` |
| `CanariasDescendantsAllowance` | scope | `Canarias_minimum` | `src/ccaa/2026/canarias/canarias_minimum.catala_en.md` |
| `CanariasDisabilityAllowance` | scope | `Canarias_minimum` | `src/ccaa/2026/canarias/canarias_minimum.catala_en.md` |
| `CanariasDisabilityHomeAdaptationDeduction` | scope | `Canarias_home_works_deductions` | `src/ccaa/2026/canarias/canarias_home_works_deductions.catala_en.md` |
| `CanariasDisabledDependentDeduction` | scope | `Canarias_health_and_care_deductions` | `src/ccaa/2026/canarias/canarias_health_and_care_deductions.catala_en.md` |
| `CanariasDonationRecipient` | structure | `Canarias_cultural_and_nonprofit_donations` | `src/ccaa/2026/canarias/canarias_cultural_and_nonprofit_donations.catala_en.md` |
| `CanariasEcologicalDonationsDeduction` | scope | `Canarias_ecological_and_heritage_donations` | `src/ccaa/2026/canarias/canarias_ecological_and_heritage_donations.catala_en.md` |
| `CanariasEnergyRehabilitationDeduction` | scope | `Canarias_home_works_deductions` | `src/ccaa/2026/canarias/canarias_home_works_deductions.catala_en.md` |
| `CanariasFosterCareDeduction` | scope | `Canarias_foster_care_and_childcare_deductions` | `src/ccaa/2026/canarias/canarias_foster_care_and_childcare_deductions.catala_en.md` |
| `CanariasFosteredMinor` | structure | `Canarias_foster_care_and_childcare_deductions` | `src/ccaa/2026/canarias/canarias_foster_care_and_childcare_deductions.catala_en.md` |
| `CanariasGeneralScale` | scope | `Canarias_scale` | `src/ccaa/2026/canarias/canarias_scale.catala_en.md` |
| `CanariasGrossTax` | scope | `Canarias_scale` | `src/ccaa/2026/canarias/canarias_scale.catala_en.md` |
| `CanariasHeritageDonationsDeduction` | scope | `Canarias_ecological_and_heritage_donations` | `src/ccaa/2026/canarias/canarias_ecological_and_heritage_donations.catala_en.md` |
| `CanariasHigherEducationDeduction` | scope | `Canarias_study_expense_deductions` | `src/ccaa/2026/canarias/canarias_study_expense_deductions.catala_en.md` |
| `CanariasHigherEducationStudent` | structure | `Canarias_study_expense_deductions` | `src/ccaa/2026/canarias/canarias_study_expense_deductions.catala_en.md` |
| `CanariasHouseholdEmployeeContributionsDeduction` | scope | `Canarias_health_and_care_deductions` | `src/ccaa/2026/canarias/canarias_health_and_care_deductions.catala_en.md` |
| `CanariasHousingDeductionsCap` | scope | `Canarias_home_works_deductions` | `src/ccaa/2026/canarias/canarias_home_works_deductions.catala_en.md` |
| `CanariasIllnessExpenseDeduction` | scope | `Canarias_health_and_care_deductions` | `src/ccaa/2026/canarias/canarias_health_and_care_deductions.catala_en.md` |
| `CanariasIslandRelocationDeduction` | scope | `Canarias_relocation_and_unemployment_deductions` | `src/ccaa/2026/canarias/canarias_relocation_and_unemployment_deductions.catala_en.md` |
| `CanariasLargeFamilyCategory` | enumeration | `Canarias_birth_and_large_family_deductions` | `src/ccaa/2026/canarias/canarias_birth_and_large_family_deductions.catala_en.md` |
| `CanariasLargeFamilyDeduction` | scope | `Canarias_birth_and_large_family_deductions` | `src/ccaa/2026/canarias/canarias_birth_and_large_family_deductions.catala_en.md` |
| `CanariasMinimumAllocation` | scope | `Canarias_scale` | `src/ccaa/2026/canarias/canarias_scale.catala_en.md` |
| `CanariasNewbornChild` | structure | `Canarias_birth_and_large_family_deductions` | `src/ccaa/2026/canarias/canarias_birth_and_large_family_deductions.catala_en.md` |
| `CanariasNonHigherEducationDeduction` | scope | `Canarias_study_expense_deductions` | `src/ccaa/2026/canarias/canarias_study_expense_deductions.catala_en.md` |
| `CanariasNonProfitDonationsDeduction` | scope | `Canarias_cultural_and_nonprofit_donations` | `src/ccaa/2026/canarias/canarias_cultural_and_nonprofit_donations.catala_en.md` |
| `CanariasPersonalAndFamilyAllowance` | scope | `Canarias_minimum` | `src/ccaa/2026/canarias/canarias_minimum.catala_en.md` |
| `CanariasPrimaryResidenceInvestmentDeduction` | scope | `Canarias_built_heritage_and_home_investment_deductions` | `src/ccaa/2026/canarias/canarias_built_heritage_and_home_investment_deductions.catala_en.md` |
| `CanariasPrimaryResidenceRentDeduction` | scope | `Canarias_primary_residence_rent_deductions` | `src/ccaa/2026/canarias/canarias_primary_residence_rent_deductions.catala_en.md` |
| `CanariasPropertyPlacedInRentalMarket` | structure | `Canarias_rental_market_placement_deduction` | `src/ccaa/2026/canarias/canarias_rental_market_placement_deduction.catala_en.md` |
| `CanariasRentDefaultInsuranceDeduction` | scope | `Canarias_landlord_expense_deductions` | `src/ccaa/2026/canarias/canarias_landlord_expense_deductions.catala_en.md` |
| `CanariasRentalMarketPlacementDeduction` | scope | `Canarias_rental_market_placement_deduction` | `src/ccaa/2026/canarias/canarias_rental_market_placement_deduction.catala_en.md` |
| `CanariasRentalPropertyPreparationDeduction` | scope | `Canarias_landlord_expense_deductions` | `src/ccaa/2026/canarias/canarias_landlord_expense_deductions.catala_en.md` |
| `CanariasRentedPropertyExpense` | structure | `Canarias_landlord_expense_deductions` | `src/ccaa/2026/canarias/canarias_landlord_expense_deductions.catala_en.md` |
| `CanariasSavingsScale` | scope | `Canarias_scale` | `src/ccaa/2026/canarias/canarias_scale.catala_en.md` |
| `CanariasSchoolExpense` | structure | `Canarias_study_expense_deductions` | `src/ccaa/2026/canarias/canarias_study_expense_deductions.catala_en.md` |
| `CanariasSingleParentFamilyDeduction` | scope | `Canarias_personal_circumstances_deductions` | `src/ccaa/2026/canarias/canarias_personal_circumstances_deductions.catala_en.md` |
| `CanariasTaxLiability` | scope | `Canarias_tax_liability` | `src/ccaa/2026/canarias/canarias_tax_liability.catala_en.md` |
| `CanariasTaxpayerAllowance` | scope | `Canarias_minimum` | `src/ccaa/2026/canarias/canarias_minimum.catala_en.md` |
| `CanariasTaxpayerCircumstance` | structure | `Canarias_personal_circumstances_deductions` | `src/ccaa/2026/canarias/canarias_personal_circumstances_deductions.catala_en.md` |
| `CanariasTaxpayerCircumstancesDeduction` | scope | `Canarias_personal_circumstances_deductions` | `src/ccaa/2026/canarias/canarias_personal_circumstances_deductions.catala_en.md` |
| `CanariasUnemployedDeduction` | scope | `Canarias_relocation_and_unemployment_deductions` | `src/ccaa/2026/canarias/canarias_relocation_and_unemployment_deductions.catala_en.md` |
| `CantabriaAlsExpenseDeduction` | scope | `Cantabria_health_expense_deductions` | `src/ccaa/2026/cantabria/cantabria_health_expense_deductions.catala_en.md` |
| `CantabriaBirthOrAdoption` | structure | `Cantabria_family_care_and_birth_deductions` | `src/ccaa/2026/cantabria/cantabria_family_care_and_birth_deductions.catala_en.md` |
| `CantabriaBirthOrAdoptionDeduction` | scope | `Cantabria_family_care_and_birth_deductions` | `src/ccaa/2026/cantabria/cantabria_family_care_and_birth_deductions.catala_en.md` |
| `CantabriaChildcareDeduction` | scope | `Cantabria_childcare_deductions` | `src/ccaa/2026/cantabria/cantabria_childcare_deductions.catala_en.md` |
| `CantabriaChildcareExpense` | structure | `Cantabria_childcare_deductions` | `src/ccaa/2026/cantabria/cantabria_childcare_deductions.catala_en.md` |
| `CantabriaDepopulationChildcareDeduction` | scope | `Cantabria_childcare_deductions` | `src/ccaa/2026/cantabria/cantabria_childcare_deductions.catala_en.md` |
| `CantabriaDepopulationRelocationDeduction` | scope | `Cantabria_depopulation_relocation_deductions` | `src/ccaa/2026/cantabria/cantabria_depopulation_relocation_deductions.catala_en.md` |
| `CantabriaDepopulationRentDeduction` | scope | `Cantabria_rent_deductions` | `src/ccaa/2026/cantabria/cantabria_rent_deductions.catala_en.md` |
| `CantabriaDepopulationResidenceDeduction` | scope | `Cantabria_depopulation_residence_deduction` | `src/ccaa/2026/cantabria/cantabria_depopulation_residence_deduction.catala_en.md` |
| `CantabriaDepopulationStudiesDeduction` | scope | `Cantabria_depopulation_relocation_deductions` | `src/ccaa/2026/cantabria/cantabria_depopulation_relocation_deductions.catala_en.md` |
| `CantabriaDonationsDeduction` | scope | `Cantabria_donations_deduction` | `src/ccaa/2026/cantabria/cantabria_donations_deduction.catala_en.md` |
| `CantabriaEducationDeduction` | scope | `Cantabria_education_deduction` | `src/ccaa/2026/cantabria/cantabria_education_deduction.catala_en.md` |
| `CantabriaEnvironmentalCommitmentDeduction` | scope | `Cantabria_sport_and_environment_deductions` | `src/ccaa/2026/cantabria/cantabria_sport_and_environment_deductions.catala_en.md` |
| `CantabriaFamilyCareDeduction` | scope | `Cantabria_family_care_and_birth_deductions` | `src/ccaa/2026/cantabria/cantabria_family_care_and_birth_deductions.catala_en.md` |
| `CantabriaForeignNewTaxpayerInvestmentDeduction` | scope | `Cantabria_new_residents_deductions` | `src/ccaa/2026/cantabria/cantabria_new_residents_deductions.catala_en.md` |
| `CantabriaFosterCareDeduction` | scope | `Cantabria_foster_and_single_parent_deductions` | `src/ccaa/2026/cantabria/cantabria_foster_and_single_parent_deductions.catala_en.md` |
| `CantabriaGeneralScale` | scope | `Cantabria_scale` | `src/ccaa/2026/cantabria/cantabria_scale.catala_en.md` |
| `CantabriaGrossTax` | scope | `Cantabria_scale` | `src/ccaa/2026/cantabria/cantabria_scale.catala_en.md` |
| `CantabriaHealthExpenseDeduction` | scope | `Cantabria_health_expense_deductions` | `src/ccaa/2026/cantabria/cantabria_health_expense_deductions.catala_en.md` |
| `CantabriaHomeImprovementDeduction` | scope | `Cantabria_home_improvement_deduction` | `src/ccaa/2026/cantabria/cantabria_home_improvement_deduction.catala_en.md` |
| `CantabriaHouseholdEmployeeDeduction` | scope | `Cantabria_household_employee_deduction` | `src/ccaa/2026/cantabria/cantabria_household_employee_deduction.catala_en.md` |
| `CantabriaMinimumAllocation` | scope | `Cantabria_scale` | `src/ccaa/2026/cantabria/cantabria_scale.catala_en.md` |
| `CantabriaNewCompanyInvestmentDeduction` | scope | `Cantabria_investment_deductions` | `src/ccaa/2026/cantabria/cantabria_investment_deductions.catala_en.md` |
| `CantabriaNewResidentRelocationDeduction` | scope | `Cantabria_new_residents_deductions` | `src/ccaa/2026/cantabria/cantabria_new_residents_deductions.catala_en.md` |
| `CantabriaPrimaryResidenceRentDeduction` | scope | `Cantabria_rent_deductions` | `src/ccaa/2026/cantabria/cantabria_rent_deductions.catala_en.md` |
| `CantabriaRareDiseaseExpenseDeduction` | scope | `Cantabria_health_expense_deductions` | `src/ccaa/2026/cantabria/cantabria_health_expense_deductions.catala_en.md` |
| `CantabriaSavingsScale` | scope | `Cantabria_scale` | `src/ccaa/2026/cantabria/cantabria_scale.catala_en.md` |
| `CantabriaSingleParentFamilyDeduction` | scope | `Cantabria_foster_and_single_parent_deductions` | `src/ccaa/2026/cantabria/cantabria_foster_and_single_parent_deductions.catala_en.md` |
| `CantabriaSocialEconomyDeduction` | scope | `Cantabria_investment_deductions` | `src/ccaa/2026/cantabria/cantabria_investment_deductions.catala_en.md` |
| `CantabriaSportDeduction` | scope | `Cantabria_sport_and_environment_deductions` | `src/ccaa/2026/cantabria/cantabria_sport_and_environment_deductions.catala_en.md` |
| `CantabriaTaxLiability` | scope | `Cantabria_tax_liability` | `src/ccaa/2026/cantabria/cantabria_tax_liability.catala_en.md` |
| `CantabriaVacantDwellingLease` | structure | `Cantabria_vacant_dwelling_deduction` | `src/ccaa/2026/cantabria/cantabria_vacant_dwelling_deduction.catala_en.md` |
| `CantabriaVacantDwellingRentalDeduction` | scope | `Cantabria_vacant_dwelling_deduction` | `src/ccaa/2026/cantabria/cantabria_vacant_dwelling_deduction.catala_en.md` |
| `CantabriaYoungHomeAcquisitionDeduction` | scope | `Cantabria_young_home_acquisition_deduction` | `src/ccaa/2026/cantabria/cantabria_young_home_acquisition_deduction.catala_en.md` |
| `CantabriaYoungHomeDepositDeduction` | scope | `Cantabria_young_home_acquisition_deduction` | `src/ccaa/2026/cantabria/cantabria_young_home_acquisition_deduction.catala_en.md` |
| `CapitalAssetKind` | enumeration | `Capital_gains_rules` | `src/lirpf/2026/capital_gains_rules.catala_en.md` |
| `CapitalAssetKind2025` | enumeration | `Capital_gains_rules_2025` | `src/lirpf/2025/capital_gains_rules_2025.catala_en.md` |
| `CapitalGainOrLoss` | scope | `Capital_gains_rules` | `src/lirpf/2026/capital_gains_rules.catala_en.md` |
| `CapitalGainOrLoss2025` | scope | `Capital_gains_rules_2025` | `src/lirpf/2025/capital_gains_rules_2025.catala_en.md` |
| `CastileAndLeonAdoptionExpensesDeduction` | scope | `CastileAndLeon_multiple_birth_and_adoption_expenses_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_multiple_birth_and_adoption_expenses_deductions.catala_en.md` |
| `CastileAndLeonAscendantsAllowance` | scope | `CastileAndLeon_minimum` | `src/ccaa/2026/castilla_y_leon/castileandleon_minimum.catala_en.md` |
| `CastileAndLeonBirthOrAdoptionDeduction` | scope | `CastileAndLeon_birth_and_adoption_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_birth_and_adoption_deductions.catala_en.md` |
| `CastileAndLeonDescendantsAllowance` | scope | `CastileAndLeon_minimum` | `src/ccaa/2026/castilla_y_leon/castileandleon_minimum.catala_en.md` |
| `CastileAndLeonDisabilityAllowance` | scope | `CastileAndLeon_minimum` | `src/ccaa/2026/castilla_y_leon/castileandleon_minimum.catala_en.md` |
| `CastileAndLeonDisabilityDeduction` | scope | `CastileAndLeon_disability_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_disability_deduction.catala_en.md` |
| `CastileAndLeonElectricVehicleDeduction` | scope | `CastileAndLeon_electric_vehicle_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_electric_vehicle_deduction.catala_en.md` |
| `CastileAndLeonEntrepreneurshipDeduction` | scope | `CastileAndLeon_entrepreneurship_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_entrepreneurship_deduction.catala_en.md` |
| `CastileAndLeonFoundationDonationDeduction` | scope | `CastileAndLeon_donations_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_donations_deductions.catala_en.md` |
| `CastileAndLeonGeneralScale` | scope | `CastileAndLeon_scale` | `src/ccaa/2026/castilla_y_leon/castileandleon_scale.catala_en.md` |
| `CastileAndLeonGrossTax` | scope | `CastileAndLeon_scale` | `src/ccaa/2026/castilla_y_leon/castileandleon_scale.catala_en.md` |
| `CastileAndLeonHeritageDonationDeduction` | scope | `CastileAndLeon_heritage_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_heritage_deductions.catala_en.md` |
| `CastileAndLeonHeritageInvestmentDeduction` | scope | `CastileAndLeon_heritage_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_heritage_deductions.catala_en.md` |
| `CastileAndLeonHouseholdEmployeeChildcareDeduction` | scope | `CastileAndLeon_childcare_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_childcare_deductions.catala_en.md` |
| `CastileAndLeonHouseholdEmployeeContributionsDeduction` | scope | `CastileAndLeon_household_employee_contributions_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_household_employee_contributions_deduction.catala_en.md` |
| `CastileAndLeonLargeFamilyDeduction` | scope | `CastileAndLeon_large_family_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_large_family_deduction.catala_en.md` |
| `CastileAndLeonMinimumAllocation` | scope | `CastileAndLeon_scale` | `src/ccaa/2026/castilla_y_leon/castileandleon_scale.catala_en.md` |
| `CastileAndLeonMultipleBirthDeduction` | scope | `CastileAndLeon_multiple_birth_and_adoption_expenses_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_multiple_birth_and_adoption_expenses_deductions.catala_en.md` |
| `CastileAndLeonNaturalSpaceDonationDeduction` | scope | `CastileAndLeon_donations_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_donations_deductions.catala_en.md` |
| `CastileAndLeonNewChild` | structure | `CastileAndLeon_birth_and_adoption_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_birth_and_adoption_deductions.catala_en.md` |
| `CastileAndLeonNurseryChildcareDeduction` | scope | `CastileAndLeon_childcare_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_childcare_deductions.catala_en.md` |
| `CastileAndLeonPersonalAndFamilyAllowance` | scope | `CastileAndLeon_minimum` | `src/ccaa/2026/castilla_y_leon/castileandleon_minimum.catala_en.md` |
| `CastileAndLeonRentContract` | structure | `CastileAndLeon_young_tenant_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_young_tenant_deductions.catala_en.md` |
| `CastileAndLeonResearchDonationDeduction` | scope | `CastileAndLeon_donations_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_donations_deductions.catala_en.md` |
| `CastileAndLeonRuralHousingRehabilitationForLeaseDeduction` | scope | `CastileAndLeon_housing_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_housing_deductions.catala_en.md` |
| `CastileAndLeonRuralYouthHousingAcquisitionDeduction` | scope | `CastileAndLeon_housing_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_housing_deductions.catala_en.md` |
| `CastileAndLeonSavingsScale` | scope | `CastileAndLeon_scale` | `src/ccaa/2026/castilla_y_leon/castileandleon_scale.catala_en.md` |
| `CastileAndLeonSubsidisedRehabilitationDeduction` | scope | `CastileAndLeon_housing_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_housing_deductions.catala_en.md` |
| `CastileAndLeonTaxLiability` | scope | `CastileAndLeon_tax_liability` | `src/ccaa/2026/castilla_y_leon/castileandleon_tax_liability.catala_en.md` |
| `CastileAndLeonTaxpayerAllowance` | scope | `CastileAndLeon_minimum` | `src/ccaa/2026/castilla_y_leon/castileandleon_minimum.catala_en.md` |
| `CastileAndLeonYoungTenantDeduction` | scope | `CastileAndLeon_young_tenant_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_young_tenant_deductions.catala_en.md` |
| `CastileLaManchaAssistanceDogDeduction` | scope | `CastileLaMancha_assistance_dog_deduction` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_assistance_dog_deduction.catala_en.md` |
| `CastileLaManchaBirthOrAdoptionDeduction` | scope | `CastileLaMancha_birth_and_family_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_birth_and_family_deductions.catala_en.md` |
| `CastileLaManchaChildcareDeduction` | scope | `CastileLaMancha_education_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_education_deductions.catala_en.md` |
| `CastileLaManchaCompanySharesInvestmentDeduction` | scope | `CastileLaMancha_investment_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_investment_deductions.catala_en.md` |
| `CastileLaManchaCulturalHeritageDonationsDeduction` | scope | `CastileLaMancha_donations_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_donations_deductions.catala_en.md` |
| `CastileLaManchaDebtReliefTenantRentDeduction` | scope | `CastileLaMancha_rent_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_rent_deductions.catala_en.md` |
| `CastileLaManchaDependentDisabilityDeduction` | scope | `CastileLaMancha_disability_and_elderly_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_disability_and_elderly_deductions.catala_en.md` |
| `CastileLaManchaDevelopmentCooperationDonationsDeduction` | scope | `CastileLaMancha_donations_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_donations_deductions.catala_en.md` |
| `CastileLaManchaDisabledTenantRentDeduction` | scope | `CastileLaMancha_family_rent_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_family_rent_deductions.catala_en.md` |
| `CastileLaManchaEducationExpensesDeduction` | scope | `CastileLaMancha_education_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_education_deductions.catala_en.md` |
| `CastileLaManchaElderlyDeduction` | scope | `CastileLaMancha_disability_and_elderly_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_disability_and_elderly_deductions.catala_en.md` |
| `CastileLaManchaElderlyFosterCareDeduction` | scope | `CastileLaMancha_foster_care_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_foster_care_deductions.catala_en.md` |
| `CastileLaManchaFirstHomeInterestDeduction` | scope | `CastileLaMancha_housing_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_housing_deductions.catala_en.md` |
| `CastileLaManchaFosterCareDeduction` | scope | `CastileLaMancha_foster_care_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_foster_care_deductions.catala_en.md` |
| `CastileLaManchaGeneralScale` | scope | `CastileLaMancha_scale` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_scale.catala_en.md` |
| `CastileLaManchaGrossTax` | scope | `CastileLaMancha_scale` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_scale.catala_en.md` |
| `CastileLaManchaHomeSavingsAccountDeduction` | scope | `CastileLaMancha_housing_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_housing_deductions.catala_en.md` |
| `CastileLaManchaLargeFamilyDeduction` | scope | `CastileLaMancha_birth_and_family_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_birth_and_family_deductions.catala_en.md` |
| `CastileLaManchaLargeFamilyRentDeduction` | scope | `CastileLaMancha_family_rent_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_family_rent_deductions.catala_en.md` |
| `CastileLaManchaMinimumAllocation` | scope | `CastileLaMancha_scale` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_scale.catala_en.md` |
| `CastileLaManchaRelocationDeduction` | scope | `CastileLaMancha_relocation_deduction` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_relocation_deduction.catala_en.md` |
| `CastileLaManchaResearchDonationsDeduction` | scope | `CastileLaMancha_donations_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_donations_deductions.catala_en.md` |
| `CastileLaManchaRuralHomeAcquisitionDeduction` | scope | `CastileLaMancha_housing_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_housing_deductions.catala_en.md` |
| `CastileLaManchaRuralResidenceDeduction` | scope | `CastileLaMancha_rural_residence_deduction` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_rural_residence_deduction.catala_en.md` |
| `CastileLaManchaSavingsScale` | scope | `CastileLaMancha_scale` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_scale.catala_en.md` |
| `CastileLaManchaSingleParentFamilyDeduction` | scope | `CastileLaMancha_birth_and_family_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_birth_and_family_deductions.catala_en.md` |
| `CastileLaManchaSingleParentRentDeduction` | scope | `CastileLaMancha_family_rent_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_family_rent_deductions.catala_en.md` |
| `CastileLaManchaSocialEconomyInvestmentDeduction` | scope | `CastileLaMancha_investment_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_investment_deductions.catala_en.md` |
| `CastileLaManchaTaxLiability` | scope | `CastileLaMancha_tax_liability` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_tax_liability.catala_en.md` |
| `CastileLaManchaTaxpayerDisabilityDeduction` | scope | `CastileLaMancha_disability_and_elderly_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_disability_and_elderly_deductions.catala_en.md` |
| `CastileLaManchaYoungTenantRentDeduction` | scope | `CastileLaMancha_rent_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_rent_deductions.catala_en.md` |
| `CataloniaAngelInvestorDeduction` | scope | `Catalonia_angel_investor_deduction` | `src/ccaa/2026/cataluna/catalonia_angel_investor_deduction.catala_en.md` |
| `CataloniaBirthOrAdoptionDeduction` | scope | `Catalonia_birth_and_foster_deductions` | `src/ccaa/2026/cataluna/catalonia_birth_and_foster_deductions.catala_en.md` |
| `CataloniaCeliacDeduction` | scope | `Catalonia_widowhood_and_celiac_deductions` | `src/ccaa/2026/cataluna/catalonia_widowhood_and_celiac_deductions.catala_en.md` |
| `CataloniaCooperativeDeduction` | scope | `Catalonia_cooperative_deduction` | `src/ccaa/2026/cataluna/catalonia_cooperative_deduction.catala_en.md` |
| `CataloniaEnvironmentDonationsDeduction` | scope | `Catalonia_environment_and_forest_deductions` | `src/ccaa/2026/cataluna/catalonia_environment_and_forest_deductions.catala_en.md` |
| `CataloniaForestInvestmentDeduction` | scope | `Catalonia_environment_and_forest_deductions` | `src/ccaa/2026/cataluna/catalonia_environment_and_forest_deductions.catala_en.md` |
| `CataloniaGenderViolenceRentDeduction` | scope | `Catalonia_rent_deductions` | `src/ccaa/2026/cataluna/catalonia_rent_deductions.catala_en.md` |
| `CataloniaGeneralScale` | scope | `Catalonia_scale` | `src/ccaa/2026/cataluna/catalonia_scale.catala_en.md` |
| `CataloniaGeneralScale2024` | scope | `Catalonia_scale_2024` | `src/ccaa/2024/cataluna/catalonia_scale_2024.catala_en.md` |
| `CataloniaGeneralScale2025` | scope | `Catalonia_scale_2025` | `src/ccaa/2025/cataluna/catalonia_scale_2025.catala_en.md` |
| `CataloniaGrossTax` | scope | `Catalonia_scale` | `src/ccaa/2026/cataluna/catalonia_scale.catala_en.md` |
| `CataloniaLanguageDonationsDeduction` | scope | `Catalonia_language_and_research_donations_deductions` | `src/ccaa/2026/cataluna/catalonia_language_and_research_donations_deductions.catala_en.md` |
| `CataloniaMasterLoanInterestDeduction` | scope | `Catalonia_master_loan_and_multipayer_deductions` | `src/ccaa/2026/cataluna/catalonia_master_loan_and_multipayer_deductions.catala_en.md` |
| `CataloniaMinimumAllocation` | scope | `Catalonia_scale` | `src/ccaa/2026/cataluna/catalonia_scale.catala_en.md` |
| `CataloniaMultiplePayersDeduction` | scope | `Catalonia_master_loan_and_multipayer_deductions` | `src/ccaa/2026/cataluna/catalonia_master_loan_and_multipayer_deductions.catala_en.md` |
| `CataloniaPersonalAndFamilyAllowance` | scope | `Catalonia_minimum` | `src/ccaa/2026/cataluna/catalonia_minimum.catala_en.md` |
| `CataloniaPersonalAndFamilyAllowance2024` | scope | `Catalonia_minimum_2024` | `src/ccaa/2024/cataluna/catalonia_minimum_2024.catala_en.md` |
| `CataloniaPrimaryResidenceInvestmentDeduction` | scope | `Catalonia_housing_deductions` | `src/ccaa/2026/cataluna/catalonia_housing_deductions.catala_en.md` |
| `CataloniaPrimaryResidenceRentDeduction` | scope | `Catalonia_rent_deductions` | `src/ccaa/2026/cataluna/catalonia_rent_deductions.catala_en.md` |
| `CataloniaRehabilitationDeduction` | scope | `Catalonia_housing_deductions` | `src/ccaa/2026/cataluna/catalonia_housing_deductions.catala_en.md` |
| `CataloniaResearchDonationsDeduction` | scope | `Catalonia_language_and_research_donations_deductions` | `src/ccaa/2026/cataluna/catalonia_language_and_research_donations_deductions.catala_en.md` |
| `CataloniaSavingsScale` | scope | `Catalonia_scale` | `src/ccaa/2026/cataluna/catalonia_scale.catala_en.md` |
| `CataloniaTaxLiability` | scope | `Catalonia_tax_liability` | `src/ccaa/2026/cataluna/catalonia_tax_liability.catala_en.md` |
| `CataloniaTaxpayerAllowance` | scope | `Catalonia_minimum` | `src/ccaa/2026/cataluna/catalonia_minimum.catala_en.md` |
| `CataloniaTaxpayerAllowance2024` | scope | `Catalonia_minimum_2024` | `src/ccaa/2024/cataluna/catalonia_minimum_2024.catala_en.md` |
| `CataloniaTaxpayerAllowance2025` | scope | `Catalonia_minimum_2025` | `src/ccaa/2025/cataluna/catalonia_minimum_2025.catala_en.md` |
| `CataloniaThalidomideDeduction` | scope | `Catalonia_thalidomide_deduction` | `src/ccaa/2026/cataluna/catalonia_thalidomide_deduction.catala_en.md` |
| `CataloniaWidowhoodDeduction` | scope | `Catalonia_widowhood_and_celiac_deductions` | `src/ccaa/2026/cataluna/catalonia_widowhood_and_celiac_deductions.catala_en.md` |
| `CommonRegimeAutonomousCommunity` | enumeration | `Fiscal_types` | `src/core/fiscal_types.catala_en.md` |
| `CompletedAge` | scope | `Fiscal_types` | `src/core/fiscal_types.catala_en.md` |
| `DT9AssetType` | enumeration | `Capital_gains_exemptions` | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` |
| `DT9AssetType2025` | enumeration | `Capital_gains_exemptions_2025` | `src/lirpf/2025/capital_gains_exemptions_2025.catala_en.md` |
| `DeductibleEmploymentExpenses` | scope | `Employment_net` | `src/lirpf/2026/employment_net.catala_en.md` |
| `DeductibleEmploymentExpenses2022` | scope | `Employment_net_2022` | `src/lirpf/2022/employment_net_2022.catala_en.md` |
| `DeductibleEmploymentExpenses2023` | scope | `Employment_net_2023` | `src/lirpf/2023/employment_net_2023.catala_en.md` |
| `DeductibleEmploymentExpenses2024` | scope | `Employment_net_2024` | `src/lirpf/2024/employment_net_2024.catala_en.md` |
| `DeductibleEmploymentExpenses2025` | scope | `Employment_net_2025` | `src/lirpf/2025/employment_net_2025.catala_en.md` |
| `DependencySituation` | enumeration | `Capital_gains_rules` | `src/lirpf/2026/capital_gains_rules.catala_en.md` |
| `DependencySituation2025` | enumeration | `Capital_gains_rules_2025` | `src/lirpf/2025/capital_gains_rules_2025.catala_en.md` |
| `Descendant` | structure | `Minimo_personal` | `src/lirpf/2026/minimo_personal.catala_en.md` |
| `Descendant2022` | structure | `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` |
| `Descendant2023` | structure | `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` |
| `Descendant2024` | structure | `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` |
| `Descendant2025` | structure | `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` |
| `DescendantsAllowance` | scope | `Minimo_personal` | `src/lirpf/2026/minimo_personal.catala_en.md` |
| `DescendantsAllowance2022` | scope | `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` |
| `DescendantsAllowance2023` | scope | `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` |
| `DescendantsAllowance2024` | scope | `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` |
| `DescendantsAllowance2025` | scope | `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` |
| `DirectBusinessNetIncome` | scope | `Business_direct_estimation` | `src/lirpf/2026/business_direct_estimation.catala_en.md` |
| `DirectEstimationEligibility` | scope | `Business_direct_estimation` | `src/lirpf/2026/business_direct_estimation.catala_en.md` |
| `DirectEstimationModality` | enumeration | `Business_direct_estimation` | `src/lirpf/2026/business_direct_estimation.catala_en.md` |
| `DisabilityAllowance` | scope | `Minimo_personal` | `src/lirpf/2026/minimo_personal.catala_en.md` |
| `DisabilityAllowance2022` | scope | `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` |
| `DisabilityAllowance2023` | scope | `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` |
| `DisabilityAllowance2024` | scope | `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` |
| `DisabilityAllowance2025` | scope | `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` |
| `DisabilityLevel` | enumeration | `Fiscal_types` | `src/core/fiscal_types.catala_en.md` |
| `DisabledRelative` | structure | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `DisabledRelative2025` | structure | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `DisabledRelativeDeduction` | scope | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `DisabledRelativeDeduction2025` | scope | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `DisabledRelativeKind` | enumeration | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `DisabledRelativeKind2025` | enumeration | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `DisabledSpouse` | structure | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `DisabledSpouse2025` | structure | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `DisabledSpouseDeduction` | scope | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `DisabledSpouseDeduction2025` | scope | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `DonationsDeduction` | scope | `State_deductions` | `src/lirpf/2026/state_deductions.catala_en.md` |
| `DonationsDeduction2025` | scope | `State_deductions_2025` | `src/lirpf/2025/state_deductions_2025.catala_en.md` |
| `ElectricVehicleDeduction2025` | scope | `State_deductions_2025` | `src/lirpf/2025/state_deductions_2025.catala_en.md` |
| `EmploymentIncomeReduction` | scope | `Employment_net` | `src/lirpf/2026/employment_net.catala_en.md` |
| `EmploymentIncomeReduction2022` | scope | `Employment_net_2022` | `src/lirpf/2022/employment_net_2022.catala_en.md` |
| `EmploymentIncomeReduction2023` | scope | `Employment_net_2023` | `src/lirpf/2023/employment_net_2023.catala_en.md` |
| `EmploymentIncomeReduction2024` | scope | `Employment_net_2024` | `src/lirpf/2024/employment_net_2024.catala_en.md` |
| `EmploymentIncomeReduction2025` | scope | `Employment_net_2025` | `src/lirpf/2025/employment_net_2025.catala_en.md` |
| `EmploymentWithholdingRate` | scope | `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` |
| `EmploymentWithholdingRate2025` | scope | `Withholdings_2025` | `src/lirpf/2025/withholdings_2025.catala_en.md` |
| `EnergyEfficiencyDeduction2025` | scope | `State_deductions_2025` | `src/lirpf/2025/state_deductions_2025.catala_en.md` |
| `EstimationMethod` | enumeration | `Business_direct_estimation` | `src/lirpf/2026/business_direct_estimation.catala_en.md` |
| `ExtremaduraAlsPatientAndFamilyDeduction` | scope | `Extremadura_als_deductions` | `src/ccaa/2026/extremadura/extremadura_als_deductions.catala_en.md` |
| `ExtremaduraAlsSubsidyDeduction` | scope | `Extremadura_als_deductions` | `src/ccaa/2026/extremadura/extremadura_als_deductions.catala_en.md` |
| `ExtremaduraBirthOrAdoptionDeduction` | scope | `Extremadura_birth_and_foster_deductions` | `src/ccaa/2026/extremadura/extremadura_birth_and_foster_deductions.catala_en.md` |
| `ExtremaduraChildCareDeduction` | scope | `Extremadura_care_deductions` | `src/ccaa/2026/extremadura/extremadura_care_deductions.catala_en.md` |
| `ExtremaduraCompanyInvestmentDeduction` | scope | `Extremadura_business_investment_deduction` | `src/ccaa/2026/extremadura/extremadura_business_investment_deduction.catala_en.md` |
| `ExtremaduraCulturalAndSportsPatronageDeduction` | scope | `Extremadura_patronage_donations_deduction` | `src/ccaa/2026/extremadura/extremadura_patronage_donations_deduction.catala_en.md` |
| `ExtremaduraDeductionsIncomeLimit` | scope | `Extremadura_deduction_limits` | `src/ccaa/2026/extremadura/extremadura_deduction_limits.catala_en.md` |
| `ExtremaduraDisabledRelative` | structure | `Extremadura_care_deductions` | `src/ccaa/2026/extremadura/extremadura_care_deductions.catala_en.md` |
| `ExtremaduraDisabledRelativeCareDeduction` | scope | `Extremadura_care_deductions` | `src/ccaa/2026/extremadura/extremadura_care_deductions.catala_en.md` |
| `ExtremaduraEmploymentIncomeDeduction` | scope | `Extremadura_employment_and_widowhood_deductions` | `src/ccaa/2026/extremadura/extremadura_employment_and_widowhood_deductions.catala_en.md` |
| `ExtremaduraFosterCareDeduction` | scope | `Extremadura_birth_and_foster_deductions` | `src/ccaa/2026/extremadura/extremadura_birth_and_foster_deductions.catala_en.md` |
| `ExtremaduraGeneralScale` | scope | `Extremadura_scale` | `src/ccaa/2026/extremadura/extremadura_scale.catala_en.md` |
| `ExtremaduraGrossTax` | scope | `Extremadura_scale` | `src/ccaa/2026/extremadura/extremadura_scale.catala_en.md` |
| `ExtremaduraMinimumAllocation` | scope | `Extremadura_scale` | `src/ccaa/2026/extremadura/extremadura_scale.catala_en.md` |
| `ExtremaduraMultipleBirthDeduction` | scope | `Extremadura_birth_and_foster_deductions` | `src/ccaa/2026/extremadura/extremadura_birth_and_foster_deductions.catala_en.md` |
| `ExtremaduraPrimaryResidenceRentDeduction` | scope | `Extremadura_primary_housing_deductions` | `src/ccaa/2026/extremadura/extremadura_primary_housing_deductions.catala_en.md` |
| `ExtremaduraRelocationDeduction` | scope | `Extremadura_relocation_deduction` | `src/ccaa/2026/extremadura/extremadura_relocation_deduction.catala_en.md` |
| `ExtremaduraRuralPrimaryResidenceDeduction` | scope | `Extremadura_rural_housing_deductions` | `src/ccaa/2026/extremadura/extremadura_rural_housing_deductions.catala_en.md` |
| `ExtremaduraRuralRehabilitationForLeaseDeduction` | scope | `Extremadura_vacant_housing_and_rehabilitation_deductions` | `src/ccaa/2026/extremadura/extremadura_vacant_housing_and_rehabilitation_deductions.catala_en.md` |
| `ExtremaduraSavingsScale` | scope | `Extremadura_scale` | `src/ccaa/2026/extremadura/extremadura_scale.catala_en.md` |
| `ExtremaduraSchoolMaterialsDeduction` | scope | `Extremadura_school_materials_deduction` | `src/ccaa/2026/extremadura/extremadura_school_materials_deduction.catala_en.md` |
| `ExtremaduraSmallMunicipalityResidenceDeduction` | scope | `Extremadura_small_municipality_deduction` | `src/ccaa/2026/extremadura/extremadura_small_municipality_deduction.catala_en.md` |
| `ExtremaduraTaxLiability` | scope | `Extremadura_tax_liability` | `src/ccaa/2026/extremadura/extremadura_tax_liability.catala_en.md` |
| `ExtremaduraVacantHousingLeaseDeduction` | scope | `Extremadura_vacant_housing_and_rehabilitation_deductions` | `src/ccaa/2026/extremadura/extremadura_vacant_housing_and_rehabilitation_deductions.catala_en.md` |
| `ExtremaduraVeterinaryExpensesDeduction` | scope | `Extremadura_veterinary_expenses_deduction` | `src/ccaa/2026/extremadura/extremadura_veterinary_expenses_deduction.catala_en.md` |
| `ExtremaduraWidowhoodDeduction` | scope | `Extremadura_employment_and_widowhood_deductions` | `src/ccaa/2026/extremadura/extremadura_employment_and_widowhood_deductions.catala_en.md` |
| `ExtremaduraYoungMortgageInterestDeduction` | scope | `Extremadura_rural_housing_deductions` | `src/ccaa/2026/extremadura/extremadura_rural_housing_deductions.catala_en.md` |
| `ExtremaduraYoungOrTerrorismVictimHousingDeduction` | scope | `Extremadura_primary_housing_deductions` | `src/ccaa/2026/extremadura/extremadura_primary_housing_deductions.catala_en.md` |
| `FamilyUnitChild` | structure | `Joint_filing` | `src/lirpf/2026/joint_filing.catala_en.md` |
| `FamilyUnitChild2025` | structure | `Joint_filing_2025` | `src/lirpf/2025/joint_filing_2025.catala_en.md` |
| `FamilyUnitEligibility` | scope | `Joint_filing` | `src/lirpf/2026/joint_filing.catala_en.md` |
| `FamilyUnitEligibility2025` | scope | `Joint_filing_2025` | `src/lirpf/2025/joint_filing_2025.catala_en.md` |
| `FamilyUnitModality` | enumeration | `Joint_filing` | `src/lirpf/2026/joint_filing.catala_en.md` |
| `FamilyUnitModality2025` | enumeration | `Joint_filing_2025` | `src/lirpf/2025/joint_filing_2025.catala_en.md` |
| `FilingMode` | enumeration | `Fiscal_types` | `src/core/fiscal_types.catala_en.md` |
| `FilingObligation` | scope | `Filing_obligation_and_modelo100` | `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md` |
| `FilingObligation2025` | scope | `Filing_obligation_and_modelo100_2025` | `src/lirpf/2025/filing_obligation_and_modelo100_2025.catala_en.md` |
| `FixedWithholdings` | scope | `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` |
| `FixedWithholdings2025` | scope | `Withholdings_2025` | `src/lirpf/2025/withholdings_2025.catala_en.md` |
| `ForalTerritory` | enumeration | `Fiscal_types` | `src/core/fiscal_types.catala_en.md` |
| `ForeignWorkExemption` | scope | `Exemptions_and_accrual` | `src/lirpf/2026/exemptions_and_accrual.catala_en.md` |
| `ForeignWorkExemption2025` | scope | `Exemptions_and_accrual_2025` | `src/lirpf/2025/exemptions_and_accrual_2025.catala_en.md` |
| `GaliciaAgrarianCompanyInvestmentDeduction` | scope | `Galicia_donations_and_agrarian_deductions` | `src/ccaa/2026/galicia/galicia_donations_and_agrarian_deductions.catala_en.md` |
| `GaliciaAlsSubsidyDeduction` | scope | `Galicia_subsidy_deductions` | `src/ccaa/2026/galicia/galicia_subsidy_deductions.catala_en.md` |
| `GaliciaAscendantsAllowance` | scope | `Galicia_minimum` | `src/ccaa/2026/galicia/galicia_minimum.catala_en.md` |
| `GaliciaAscendantsAllowance2022` | scope | `Galicia_minimum_2022` | `src/ccaa/2022/galicia/galicia_minimum_2022.catala_en.md` |
| `GaliciaAscendantsAllowance2023` | scope | `Galicia_minimum_2023` | `src/ccaa/2023/galicia/galicia_minimum_2023.catala_en.md` |
| `GaliciaAscendantsAllowance2024` | scope | `Galicia_minimum_2024` | `src/ccaa/2024/galicia/galicia_minimum_2024.catala_en.md` |
| `GaliciaAscendantsAllowance2025` | scope | `Galicia_minimum_2025` | `src/ccaa/2025/galicia/galicia_minimum_2025.catala_en.md` |
| `GaliciaBirthOrAdoptionDeduction` | scope | `Galicia_birth_deduction` | `src/ccaa/2026/galicia/galicia_birth_deduction.catala_en.md` |
| `GaliciaChildcareDeduction` | scope | `Galicia_care_and_rent_deductions` | `src/ccaa/2026/galicia/galicia_care_and_rent_deductions.catala_en.md` |
| `GaliciaChildrenFamilyDeduction` | scope | `Galicia_family_deductions` | `src/ccaa/2026/galicia/galicia_family_deductions.catala_en.md` |
| `GaliciaDescendantsAllowance` | scope | `Galicia_minimum` | `src/ccaa/2026/galicia/galicia_minimum.catala_en.md` |
| `GaliciaDescendantsAllowance2022` | scope | `Galicia_minimum_2022` | `src/ccaa/2022/galicia/galicia_minimum_2022.catala_en.md` |
| `GaliciaDescendantsAllowance2023` | scope | `Galicia_minimum_2023` | `src/ccaa/2023/galicia/galicia_minimum_2023.catala_en.md` |
| `GaliciaDescendantsAllowance2024` | scope | `Galicia_minimum_2024` | `src/ccaa/2024/galicia/galicia_minimum_2024.catala_en.md` |
| `GaliciaDescendantsAllowance2025` | scope | `Galicia_minimum_2025` | `src/ccaa/2025/galicia/galicia_minimum_2025.catala_en.md` |
| `GaliciaDisabilityAllowance` | scope | `Galicia_minimum` | `src/ccaa/2026/galicia/galicia_minimum.catala_en.md` |
| `GaliciaDisabilityAllowance2022` | scope | `Galicia_minimum_2022` | `src/ccaa/2022/galicia/galicia_minimum_2022.catala_en.md` |
| `GaliciaDisabilityAllowance2023` | scope | `Galicia_minimum_2023` | `src/ccaa/2023/galicia/galicia_minimum_2023.catala_en.md` |
| `GaliciaDisabilityAllowance2024` | scope | `Galicia_minimum_2024` | `src/ccaa/2024/galicia/galicia_minimum_2024.catala_en.md` |
| `GaliciaDisabilityAllowance2025` | scope | `Galicia_minimum_2025` | `src/ccaa/2025/galicia/galicia_minimum_2025.catala_en.md` |
| `GaliciaDisabledSeniorAssistanceDeduction` | scope | `Galicia_assistance_and_internet_deductions` | `src/ccaa/2026/galicia/galicia_assistance_and_internet_deductions.catala_en.md` |
| `GaliciaEmptyDwellingLeaseDeduction` | scope | `Galicia_empty_dwelling_deductions` | `src/ccaa/2026/galicia/galicia_empty_dwelling_deductions.catala_en.md` |
| `GaliciaEmptyDwellingRefurbishmentDeduction` | scope | `Galicia_empty_dwelling_deductions` | `src/ccaa/2026/galicia/galicia_empty_dwelling_deductions.catala_en.md` |
| `GaliciaEnergyEfficiencyWorksDeduction` | scope | `Galicia_energy_deductions` | `src/ccaa/2026/galicia/galicia_energy_deductions.catala_en.md` |
| `GaliciaExpansionMarketInvestmentDeduction` | scope | `Galicia_market_and_project_deductions` | `src/ccaa/2026/galicia/galicia_market_and_project_deductions.catala_en.md` |
| `GaliciaForestFireSubsidyDeduction` | scope | `Galicia_subsidy_deductions` | `src/ccaa/2026/galicia/galicia_subsidy_deductions.catala_en.md` |
| `GaliciaFosterCareDeduction` | scope | `Galicia_family_deductions` | `src/ccaa/2026/galicia/galicia_family_deductions.catala_en.md` |
| `GaliciaGeneralScale` | scope | `Galicia_scale` | `src/ccaa/2026/galicia/galicia_scale.catala_en.md` |
| `GaliciaGeneralScale2022` | scope | `Galicia_scale_2022` | `src/ccaa/2022/galicia/galicia_scale_2022.catala_en.md` |
| `GaliciaGeneralScale2023` | scope | `Galicia_scale_2023` | `src/ccaa/2023/galicia/galicia_scale_2023.catala_en.md` |
| `GaliciaGeneralScale2024` | scope | `Galicia_scale_2024` | `src/ccaa/2024/galicia/galicia_scale_2024.catala_en.md` |
| `GaliciaGeneralScale2025` | scope | `Galicia_scale_2025` | `src/ccaa/2025/galicia/galicia_scale_2025.catala_en.md` |
| `GaliciaGrossTax` | scope | `Galicia_scale` | `src/ccaa/2026/galicia/galicia_scale.catala_en.md` |
| `GaliciaHighSpeedInternetDeduction` | scope | `Galicia_assistance_and_internet_deductions` | `src/ccaa/2026/galicia/galicia_assistance_and_internet_deductions.catala_en.md` |
| `GaliciaHistoricCentreRehabilitationDeduction` | scope | `Galicia_heritage_and_village_deductions` | `src/ccaa/2026/galicia/galicia_heritage_and_village_deductions.catala_en.md` |
| `GaliciaIsdAgrarianExploitationReduction` | scope | `Galicia_isd_agrarian_and_forest_reductions` | `src/ccaa/2026/galicia/galicia_isd_agrarian_and_forest_reductions.catala_en.md` |
| `GaliciaIsdDonationReductionRules` | scope | `Galicia_isd_donation_reduction_rules` | `src/ccaa/2026/galicia/galicia_isd_donation_reduction_rules.catala_en.md` |
| `GaliciaIsdDonationTaxLiability` | scope | `Galicia_isd_multiplier_coefficient` | `src/ccaa/2026/galicia/galicia_isd_multiplier_coefficient.catala_en.md` |
| `GaliciaIsdFamilyBusinessReduction` | scope | `Galicia_isd_home_and_family_business_reductions` | `src/ccaa/2026/galicia/galicia_isd_home_and_family_business_reductions.catala_en.md` |
| `GaliciaIsdFirstHomeDonationReduction` | scope | `Galicia_isd_home_and_family_business_reductions` | `src/ccaa/2026/galicia/galicia_isd_home_and_family_business_reductions.catala_en.md` |
| `GaliciaIsdForestLandReduction` | scope | `Galicia_isd_agrarian_and_forest_reductions` | `src/ccaa/2026/galicia/galicia_isd_agrarian_and_forest_reductions.catala_en.md` |
| `GaliciaIsdInheritanceLiquidation` | scope | `Galicia_isd_inheritance_liquidation` | `src/ccaa/2026/galicia/galicia_isd_inheritance_liquidation.catala_en.md` |
| `GaliciaIsdMultiplierCoefficient` | scope | `Galicia_isd_multiplier_coefficient` | `src/ccaa/2026/galicia/galicia_isd_multiplier_coefficient.catala_en.md` |
| `GaliciaIsdNewBusinessReduction` | scope | `Galicia_isd_new_business_and_fire_reductions` | `src/ccaa/2026/galicia/galicia_isd_new_business_and_fire_reductions.catala_en.md` |
| `GaliciaIsdOrdinaryLiquidation` | scope | `Galicia_isd_ordinary_liquidation` | `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md` |
| `GaliciaIsdRuralLandReduction` | scope | `Galicia_isd_agrarian_and_forest_reductions` | `src/ccaa/2026/galicia/galicia_isd_agrarian_and_forest_reductions.catala_en.md` |
| `GaliciaIsdTariff` | scope | `Galicia_isd_tariff` | `src/ccaa/2026/galicia/galicia_isd_tariff.catala_en.md` |
| `GaliciaIsdWildfireRepairReduction` | scope | `Galicia_isd_new_business_and_fire_reductions` | `src/ccaa/2026/galicia/galicia_isd_new_business_and_fire_reductions.catala_en.md` |
| `GaliciaMinimumAllocation` | scope | `Galicia_scale` | `src/ccaa/2026/galicia/galicia_scale.catala_en.md` |
| `GaliciaModelVillageHousingDeduction` | scope | `Galicia_heritage_and_village_deductions` | `src/ccaa/2026/galicia/galicia_heritage_and_village_deductions.catala_en.md` |
| `GaliciaNewCompanyFinancingDeduction` | scope | `Galicia_new_company_deductions` | `src/ccaa/2026/galicia/galicia_new_company_deductions.catala_en.md` |
| `GaliciaNewCompanyInvestmentDeduction` | scope | `Galicia_new_company_deductions` | `src/ccaa/2026/galicia/galicia_new_company_deductions.catala_en.md` |
| `GaliciaPersonalAndFamilyAllowance` | scope | `Galicia_minimum` | `src/ccaa/2026/galicia/galicia_minimum.catala_en.md` |
| `GaliciaPersonalAndFamilyAllowance2022` | scope | `Galicia_minimum_2022` | `src/ccaa/2022/galicia/galicia_minimum_2022.catala_en.md` |
| `GaliciaPersonalAndFamilyAllowance2023` | scope | `Galicia_minimum_2023` | `src/ccaa/2023/galicia/galicia_minimum_2023.catala_en.md` |
| `GaliciaPersonalAndFamilyAllowance2024` | scope | `Galicia_minimum_2024` | `src/ccaa/2024/galicia/galicia_minimum_2024.catala_en.md` |
| `GaliciaPersonalAndFamilyAllowance2025` | scope | `Galicia_minimum_2025` | `src/ccaa/2025/galicia/galicia_minimum_2025.catala_en.md` |
| `GaliciaPrimaryResidenceRentDeduction` | scope | `Galicia_care_and_rent_deductions` | `src/ccaa/2026/galicia/galicia_care_and_rent_deductions.catala_en.md` |
| `GaliciaRenewableClimatizationDeduction` | scope | `Galicia_energy_deductions` | `src/ccaa/2026/galicia/galicia_energy_deductions.catala_en.md` |
| `GaliciaResearchDonationsDeduction` | scope | `Galicia_donations_and_agrarian_deductions` | `src/ccaa/2026/galicia/galicia_donations_and_agrarian_deductions.catala_en.md` |
| `GaliciaSavingsScale` | scope | `Galicia_scale` | `src/ccaa/2026/galicia/galicia_scale.catala_en.md` |
| `GaliciaSchoolMaterialsDeduction` | scope | `Galicia_school_materials_deduction` | `src/ccaa/2026/galicia/galicia_school_materials_deduction.catala_en.md` |
| `GaliciaSchoolMaterialsExpense` | structure | `Galicia_school_materials_deduction` | `src/ccaa/2026/galicia/galicia_school_materials_deduction.catala_en.md` |
| `GaliciaSpecialInterestProjectInvestmentDeduction` | scope | `Galicia_market_and_project_deductions` | `src/ccaa/2026/galicia/galicia_market_and_project_deductions.catala_en.md` |
| `GaliciaSuccessionKind` | enumeration | `Galicia_isd_inheritance_liquidation` | `src/ccaa/2026/galicia/galicia_isd_inheritance_liquidation.catala_en.md` |
| `GaliciaSuccessionTitle` | scope | `Galicia_isd_inheritance_liquidation` | `src/ccaa/2026/galicia/galicia_isd_inheritance_liquidation.catala_en.md` |
| `GaliciaTaxLiability` | scope | `Galicia_tax_liability` | `src/ccaa/2026/galicia/galicia_tax_liability.catala_en.md` |
| `GaliciaTaxLiability2025` | scope | `Galicia_tax_liability_2025` | `src/ccaa/2025/galicia/galicia_tax_liability_2025.catala_en.md` |
| `GaliciaTaxpayerAllowance` | scope | `Galicia_minimum` | `src/ccaa/2026/galicia/galicia_minimum.catala_en.md` |
| `GaliciaTaxpayerAllowance2022` | scope | `Galicia_minimum_2022` | `src/ccaa/2022/galicia/galicia_minimum_2022.catala_en.md` |
| `GaliciaTaxpayerAllowance2023` | scope | `Galicia_minimum_2023` | `src/ccaa/2023/galicia/galicia_minimum_2023.catala_en.md` |
| `GaliciaTaxpayerAllowance2024` | scope | `Galicia_minimum_2024` | `src/ccaa/2024/galicia/galicia_minimum_2024.catala_en.md` |
| `GaliciaTaxpayerAllowance2025` | scope | `Galicia_minimum_2025` | `src/ccaa/2025/galicia/galicia_minimum_2025.catala_en.md` |
| `GaliciaThalidomideAidDeduction` | scope | `Galicia_subsidy_deductions` | `src/ccaa/2026/galicia/galicia_subsidy_deductions.catala_en.md` |
| `GeneralExemptions` | scope | `Exemptions_and_accrual` | `src/lirpf/2026/exemptions_and_accrual.catala_en.md` |
| `GeneralExemptions2025` | scope | `Exemptions_and_accrual_2025` | `src/lirpf/2025/exemptions_and_accrual_2025.catala_en.md` |
| `GeneralMovableCapital` | scope | `Movable_capital_income` | `src/lirpf/2026/movable_capital_income.catala_en.md` |
| `GeneralMovableCapital2025` | scope | `Movable_capital_income_2025` | `src/lirpf/2025/movable_capital_income_2025.catala_en.md` |
| `GeneralTaxBase` | scope | `Tax_bases_integration` | `src/lirpf/2026/tax_bases_integration.catala_en.md` |
| `GeneralTaxBase2025` | scope | `Tax_bases_integration_2025` | `src/lirpf/2025/tax_bases_integration_2025.catala_en.md` |
| `GrossEmploymentIncome` | scope | `Employment_gross` | `src/lirpf/2026/employment_gross.catala_en.md` |
| `GrossEmploymentIncome2025` | scope | `Employment_gross_2025` | `src/lirpf/2025/employment_gross_2025.catala_en.md` |
| `IivtnuObjectiveBaseAndTax` | scope | `Iivtnu_objective_base_and_tax` | `src/iivtnu/2026/iivtnu_objective_base_and_tax.catala_en.md` |
| `IivtnuRealIncrease` | scope | `Iivtnu_real_increase` | `src/iivtnu/2026/iivtnu_real_increase.catala_en.md` |
| `ImageRightsAndCFC` | scope | `Imputed_income` | `src/lirpf/2026/imputed_income.catala_en.md` |
| `ImageRightsAndCFC2025` | scope | `Imputed_income_2025` | `src/lirpf/2025/imputed_income_2025.catala_en.md` |
| `ImputedRealEstateIncome` | scope | `Imputed_income` | `src/lirpf/2026/imputed_income.catala_en.md` |
| `ImputedRealEstateIncome2025` | scope | `Imputed_income_2025` | `src/lirpf/2025/imputed_income_2025.catala_en.md` |
| `InKindEmploymentIncomeClass` | enumeration | `Employment_gross` | `src/lirpf/2026/employment_gross.catala_en.md` |
| `InKindEmploymentIncomeClass2025` | enumeration | `Employment_gross_2025` | `src/lirpf/2025/employment_gross_2025.catala_en.md` |
| `InKindValuation` | scope | `Employment_gross` | `src/lirpf/2026/employment_gross.catala_en.md` |
| `InKindValuation2025` | scope | `Employment_gross_2025` | `src/lirpf/2025/employment_gross_2025.catala_en.md` |
| `IncomeAttributionRegime` | scope | `Imputed_income` | `src/lirpf/2026/imputed_income.catala_en.md` |
| `IncomeAttributionRegime2025` | scope | `Imputed_income_2025` | `src/lirpf/2025/imputed_income_2025.catala_en.md` |
| `InternationalDoubleTaxation` | scope | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `InternationalDoubleTaxation2025` | scope | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `IpAccrual` | scope | `Ip_gross_tax` | `src/ip/2026/ip_gross_tax.catala_en.md` |
| `IpAcquiredIntangibleRightsValue` | scope | `Ip_concessions_and_intangible_rights` | `src/ip/2026/ip_concessions_and_intangible_rights.catala_en.md` |
| `IpAndaluciaParameters` | scope | `Ip_andalucia` | `src/ip/2026/ip_andalucia.catala_en.md` |
| `IpAndaluciaRelief` | scope | `Ip_andalucia` | `src/ip/2026/ip_andalucia.catala_en.md` |
| `IpAragonParameters` | scope | `Ip_aragon` | `src/ip/2026/ip_aragon.catala_en.md` |
| `IpAragonRelief` | scope | `Ip_aragon` | `src/ip/2026/ip_aragon.catala_en.md` |
| `IpArtAndAntiquesValue` | scope | `Ip_art_and_residual_assets` | `src/ip/2026/ip_art_and_residual_assets.catala_en.md` |
| `IpAssessmentRegime` | enumeration | `Ip_assessment_regime` | `src/ip/2026/ip_assessment_regime.catala_en.md` |
| `IpAssetAttribution` | scope | `Ip_asset_attribution` | `src/ip/2026/ip_asset_attribution.catala_en.md` |
| `IpAssetClass` | enumeration | `Ip_assessment_regime` | `src/ip/2026/ip_assessment_regime.catala_en.md` |
| `IpAsturiasParameters` | scope | `Ip_asturias` | `src/ip/2026/ip_asturias.catala_en.md` |
| `IpAsturiasRegionalGrossTax` | scope | `Ip_asturias` | `src/ip/2026/ip_asturias.catala_en.md` |
| `IpAsturiasRelief` | scope | `Ip_asturias` | `src/ip/2026/ip_asturias.catala_en.md` |
| `IpBaseAssessmentRegime` | scope | `Ip_assessment_regime` | `src/ip/2026/ip_assessment_regime.catala_en.md` |
| `IpBusinessAssetsExemption` | scope | `Ip_business_and_shareholding_exemption` | `src/ip/2026/ip_business_and_shareholding_exemption.catala_en.md` |
| `IpBusinessAssetsValue` | scope | `Ip_real_estate_and_business_valuation` | `src/ip/2026/ip_real_estate_and_business_valuation.catala_en.md` |
| `IpCanariasParameters` | scope | `Ip_canarias` | `src/ip/2026/ip_canarias.catala_en.md` |
| `IpCanariasProtectedAssets` | scope | `Ip_canarias` | `src/ip/2026/ip_canarias.catala_en.md` |
| `IpCantabriaParameters` | scope | `Ip_cantabria` | `src/ip/2026/ip_cantabria.catala_en.md` |
| `IpCantabriaRegionalGrossTax` | scope | `Ip_cantabria` | `src/ip/2026/ip_cantabria.catala_en.md` |
| `IpCantabriaRelief` | scope | `Ip_cantabria_bonuses` | `src/ip/2026/ip_cantabria_bonuses.catala_en.md` |
| `IpCastillaLaManchaParameters` | scope | `Ip_castilla_la_mancha` | `src/ip/2026/ip_castilla_la_mancha.catala_en.md` |
| `IpCastillaLaManchaStateRelief` | scope | `Ip_castilla_la_mancha` | `src/ip/2026/ip_castilla_la_mancha.catala_en.md` |
| `IpCastillaYLeonParameters` | scope | `Ip_castilla_y_leon` | `src/ip/2026/ip_castilla_y_leon.catala_en.md` |
| `IpCastillaYLeonProtectedAssets` | scope | `Ip_castilla_y_leon` | `src/ip/2026/ip_castilla_y_leon.catala_en.md` |
| `IpCatalunaParameters` | scope | `Ip_cataluna` | `src/ip/2026/ip_cataluna.catala_en.md` |
| `IpCatalunaRegionalGrossTax` | scope | `Ip_cataluna` | `src/ip/2026/ip_cataluna.catala_en.md` |
| `IpCatalunaRelief` | scope | `Ip_cataluna_bonuses` | `src/ip/2026/ip_cataluna_bonuses.catala_en.md` |
| `IpCeutaMelillaBonus` | scope | `Ip_foreign_tax_and_ceuta_bonus` | `src/ip/2026/ip_foreign_tax_and_ceuta_bonus.catala_en.md` |
| `IpComunitatValencianaParameters` | scope | `Ip_comunitat_valenciana` | `src/ip/2026/ip_comunitat_valenciana.catala_en.md` |
| `IpComunitatValencianaRegionalGrossTax` | scope | `Ip_comunitat_valenciana` | `src/ip/2026/ip_comunitat_valenciana.catala_en.md` |
| `IpComunitatValencianaRelief` | scope | `Ip_comunitat_valenciana` | `src/ip/2026/ip_comunitat_valenciana.catala_en.md` |
| `IpComunitatValencianaStartupInvestment` | scope | `Ip_comunitat_valenciana` | `src/ip/2026/ip_comunitat_valenciana.catala_en.md` |
| `IpConcessionsValue` | scope | `Ip_concessions_and_intangible_rights` | `src/ip/2026/ip_concessions_and_intangible_rights.catala_en.md` |
| `IpDeductibleDebts` | scope | `Ip_taxable_base` | `src/ip/2026/ip_taxable_base.catala_en.md` |
| `IpDeferredPriceAllocation` | scope | `Ip_asset_attribution` | `src/ip/2026/ip_asset_attribution.catala_en.md` |
| `IpDepositsValue` | scope | `Ip_deposits_and_fixed_income` | `src/ip/2026/ip_deposits_and_fixed_income.catala_en.md` |
| `IpExemptAssets` | scope | `Ip_exempt_assets` | `src/ip/2026/ip_exempt_assets.catala_en.md` |
| `IpExemptMinimum` | scope | `Ip_liquidable_base` | `src/ip/2026/ip_liquidable_base.catala_en.md` |
| `IpExtremaduraParameters` | scope | `Ip_extremadura` | `src/ip/2026/ip_extremadura.catala_en.md` |
| `IpExtremaduraRegionalGrossTax` | scope | `Ip_extremadura` | `src/ip/2026/ip_extremadura.catala_en.md` |
| `IpExtremaduraRelief` | scope | `Ip_extremadura` | `src/ip/2026/ip_extremadura.catala_en.md` |
| `IpFilingObligation` | scope | `Ip_filing_obligation` | `src/ip/2026/ip_filing_obligation.catala_en.md` |
| `IpFixedIncomeSecuritiesValue` | scope | `Ip_deposits_and_fixed_income` | `src/ip/2026/ip_deposits_and_fixed_income.catala_en.md` |
| `IpForeignTaxDeduction` | scope | `Ip_foreign_tax_and_ceuta_bonus` | `src/ip/2026/ip_foreign_tax_and_ceuta_bonus.catala_en.md` |
| `IpGaliciaCompanyExclusion` | scope | `Ip_galicia` | `src/ip/2026/ip_galicia.catala_en.md` |
| `IpGaliciaCompanyOverlap` | structure | `Ip_galicia` | `src/ip/2026/ip_galicia.catala_en.md` |
| `IpGaliciaParameters` | scope | `Ip_galicia` | `src/ip/2026/ip_galicia.catala_en.md` |
| `IpGaliciaRegionalGrossTax` | scope | `Ip_galicia` | `src/ip/2026/ip_galicia.catala_en.md` |
| `IpGaliciaRelief` | scope | `Ip_galicia` | `src/ip/2026/ip_galicia.catala_en.md` |
| `IpGrossTax` | scope | `Ip_gross_tax` | `src/ip/2026/ip_gross_tax.catala_en.md` |
| `IpIllesBalearsParameters` | scope | `Ip_illes_balears` | `src/ip/2026/ip_illes_balears.catala_en.md` |
| `IpIllesBalearsRegionalGrossTax` | scope | `Ip_illes_balears` | `src/ip/2026/ip_illes_balears.catala_en.md` |
| `IpIllesBalearsRelief` | scope | `Ip_illes_balears` | `src/ip/2026/ip_illes_balears.catala_en.md` |
| `IpInsuranceAndAnnuitiesValue` | scope | `Ip_insurance_and_market_assets` | `src/ip/2026/ip_insurance_and_market_assets.catala_en.md` |
| `IpIrpfJointLimit` | scope | `Ip_irpf_joint_limit` | `src/ip/2026/ip_irpf_joint_limit.catala_en.md` |
| `IpLaRiojaParameters` | scope | `Ip_la_rioja` | `src/ip/2026/ip_la_rioja.catala_en.md` |
| `IpLaRiojaRelief` | scope | `Ip_la_rioja` | `src/ip/2026/ip_la_rioja.catala_en.md` |
| `IpLiquidableBase` | scope | `Ip_liquidable_base` | `src/ip/2026/ip_liquidable_base.catala_en.md` |
| `IpListedSharesValue` | scope | `Ip_shares_valuation` | `src/ip/2026/ip_shares_valuation.catala_en.md` |
| `IpMadridParameters` | scope | `Ip_madrid` | `src/ip/2026/ip_madrid.catala_en.md` |
| `IpMadridRelief` | scope | `Ip_madrid` | `src/ip/2026/ip_madrid.catala_en.md` |
| `IpMarketValuedMovables` | scope | `Ip_insurance_and_market_assets` | `src/ip/2026/ip_insurance_and_market_assets.catala_en.md` |
| `IpMurciaParameters` | scope | `Ip_murcia` | `src/ip/2026/ip_murcia.catala_en.md` |
| `IpMurciaProjectContribution` | scope | `Ip_murcia` | `src/ip/2026/ip_murcia.catala_en.md` |
| `IpMurciaRegionalGrossTax` | scope | `Ip_murcia` | `src/ip/2026/ip_murcia.catala_en.md` |
| `IpMurciaRelief` | scope | `Ip_murcia` | `src/ip/2026/ip_murcia.catala_en.md` |
| `IpNetTaxableBase` | scope | `Ip_taxable_base` | `src/ip/2026/ip_taxable_base.catala_en.md` |
| `IpObligationType` | enumeration | `Ip_taxpayer` | `src/ip/2026/ip_taxpayer.catala_en.md` |
| `IpPrimaryResidenceExemption` | scope | `Ip_primary_residence_exemption` | `src/ip/2026/ip_primary_residence_exemption.catala_en.md` |
| `IpRealEstateValue` | scope | `Ip_real_estate_and_business_valuation` | `src/ip/2026/ip_real_estate_and_business_valuation.catala_en.md` |
| `IpResidualAssetsValue` | scope | `Ip_art_and_residual_assets` | `src/ip/2026/ip_art_and_residual_assets.catala_en.md` |
| `IpRightsAndOptionsValue` | scope | `Ip_rights_and_options` | `src/ip/2026/ip_rights_and_options.catala_en.md` |
| `IpShareholdingExemption` | scope | `Ip_business_and_shareholding_exemption` | `src/ip/2026/ip_business_and_shareholding_exemption.catala_en.md` |
| `IpStateScale` | scope | `Ip_gross_tax` | `src/ip/2026/ip_gross_tax.catala_en.md` |
| `IpTaxableEvent` | scope | `Ip_taxable_event` | `src/ip/2026/ip_taxable_event.catala_en.md` |
| `IpTaxpayerObligation` | scope | `Ip_taxpayer` | `src/ip/2026/ip_taxpayer.catala_en.md` |
| `IpUnlistedSharesValue` | scope | `Ip_shares_valuation` | `src/ip/2026/ip_shares_valuation.catala_en.md` |
| `IrregularWorkReduction` | scope | `Employment_gross` | `src/lirpf/2026/employment_gross.catala_en.md` |
| `IrregularWorkReduction2025` | scope | `Employment_gross_2025` | `src/lirpf/2025/employment_gross_2025.catala_en.md` |
| `IsdDonationAssetValue` | scope | `Isd_donation_taxable_base` | `src/isd/2026/isd_donation_taxable_base.catala_en.md` |
| `IsdDonationDeductibleAmounts` | scope | `Isd_donation_taxable_base` | `src/isd/2026/isd_donation_taxable_base.catala_en.md` |
| `IsdDonationReduction` | structure | `Isd_donation_reductions` | `src/isd/2026/isd_donation_reductions.catala_en.md` |
| `IsdDonationTaxableBase` | scope | `Isd_donation_taxable_base` | `src/isd/2026/isd_donation_taxable_base.catala_en.md` |
| `IsdDonationTaxableBaseReductions` | scope | `Isd_donation_reductions` | `src/isd/2026/isd_donation_reductions.catala_en.md` |
| `IsdDonationTaxableEvent` | scope | `Isd_transfer_and_taxable_event` | `src/isd/2026/isd_transfer_and_taxable_event.catala_en.md` |
| `IsdDonationTaxpayer` | scope | `Isd_donation_taxpayer` | `src/isd/2026/isd_donation_taxpayer.catala_en.md` |
| `IsdDonationTaxpayerKind` | enumeration | `Isd_donation_taxpayer` | `src/isd/2026/isd_donation_taxpayer.catala_en.md` |
| `IsdFamilyBusinessDonationReduction` | scope | `Isd_donation_reductions` | `src/isd/2026/isd_donation_reductions.catala_en.md` |
| `IsdHistoricalHeritageDonationReduction` | scope | `Isd_donation_reductions` | `src/isd/2026/isd_donation_reductions.catala_en.md` |
| `IsdInheritanceReductions` | scope | `Isd_inheritance_reductions` | `src/isd/2026/isd_inheritance_reductions.catala_en.md` |
| `IsdInheritanceTaxableBase` | scope | `Isd_inheritance_taxable_base` | `src/isd/2026/isd_inheritance_taxable_base.catala_en.md` |
| `IsdMadridCashDonationReduction` | scope | `Isd_madrid_cash_donation_reduction` | `src/ccaa/2026/madrid/isd_madrid_cash_donation_reduction.catala_en.md` |
| `IsdMadridDonationTaxLiability` | scope | `Isd_madrid_donation_bonification_and_liability` | `src/ccaa/2026/madrid/isd_madrid_donation_bonification_and_liability.catala_en.md` |
| `IsdMadridInterVivosBonification` | scope | `Isd_madrid_donation_bonification_and_liability` | `src/ccaa/2026/madrid/isd_madrid_donation_bonification_and_liability.catala_en.md` |
| `IsdMadridInterVivosBusinessReduction` | scope | `Isd_madrid_inter_vivos_business_reductions` | `src/ccaa/2026/madrid/isd_madrid_inter_vivos_business_reductions.catala_en.md` |
| `IsdMadridInterVivosShareholdingReduction` | scope | `Isd_madrid_inter_vivos_business_reductions` | `src/ccaa/2026/madrid/isd_madrid_inter_vivos_business_reductions.catala_en.md` |
| `IsdMadridMultiplierCoefficient` | scope | `Isd_madrid_tariff_and_coefficient` | `src/ccaa/2026/madrid/isd_madrid_tariff_and_coefficient.catala_en.md` |
| `IsdMadridRelationshipAssimilation` | scope | `Isd_madrid_relationship_assimilation` | `src/ccaa/2026/madrid/isd_madrid_relationship_assimilation.catala_en.md` |
| `IsdMadridTariff` | scope | `Isd_madrid_tariff_and_coefficient` | `src/ccaa/2026/madrid/isd_madrid_tariff_and_coefficient.catala_en.md` |
| `IsdMultiplierCoefficient` | scope | `Isd_state_tariff_and_tax` | `src/isd/2026/isd_state_tariff_and_tax.catala_en.md` |
| `IsdOrdinaryLiquidationStatus` | enumeration | `Galicia_isd_ordinary_liquidation` | `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md` |
| `IsdOrdinaryTariffOrigin` | enumeration | `Galicia_isd_ordinary_liquidation` | `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md` |
| `IsdReductionOrigin` | enumeration | `Isd_donation_reductions` | `src/isd/2026/isd_donation_reductions.catala_en.md` |
| `IsdRelationshipGroup` | enumeration | `Isd_state_tariff_and_tax` | `src/isd/2026/isd_state_tariff_and_tax.catala_en.md` |
| `IsdStateTariff` | scope | `Isd_state_tariff_and_tax` | `src/isd/2026/isd_state_tariff_and_tax.catala_en.md` |
| `IsdTransferClassification` | scope | `Isd_transfer_and_taxable_event` | `src/isd/2026/isd_transfer_and_taxable_event.catala_en.md` |
| `IsdTransferNature` | enumeration | `Isd_transfer_and_taxable_event` | `src/isd/2026/isd_transfer_and_taxable_event.catala_en.md` |
| `ItpajdCorporateDuty` | scope | `Itpajd_notarial_and_corporate_duties` | `src/itpajd/2026/itpajd_notarial_and_corporate_duties.catala_en.md` |
| `ItpajdCorporateTransaction` | enumeration | `Itpajd_notarial_and_corporate_duties` | `src/itpajd/2026/itpajd_notarial_and_corporate_duties.catala_en.md` |
| `ItpajdNotarialDocument` | enumeration | `Itpajd_notarial_and_corporate_duties` | `src/itpajd/2026/itpajd_notarial_and_corporate_duties.catala_en.md` |
| `ItpajdNotarialDuty` | scope | `Itpajd_notarial_and_corporate_duties` | `src/itpajd/2026/itpajd_notarial_and_corporate_duties.catala_en.md` |
| `ItpajdOnerousTransfer` | scope | `Itpajd_onerous_transfer` | `src/itpajd/2026/itpajd_onerous_transfer.catala_en.md` |
| `ItsgfAccrual` | scope | `Itsgf_gross_tax` | `src/ip/2026/itsgf_gross_tax.catala_en.md` |
| `ItsgfCeutaMelillaBonus` | scope | `Itsgf_joint_limit` | `src/ip/2026/itsgf_joint_limit.catala_en.md` |
| `ItsgfExemptAssets` | scope | `Itsgf_taxable_event` | `src/ip/2026/itsgf_taxable_event.catala_en.md` |
| `ItsgfFilingObligation` | scope | `Itsgf_tax_due` | `src/ip/2026/itsgf_tax_due.catala_en.md` |
| `ItsgfForeignTaxDeduction` | scope | `Itsgf_joint_limit` | `src/ip/2026/itsgf_joint_limit.catala_en.md` |
| `ItsgfGrossTax` | scope | `Itsgf_gross_tax` | `src/ip/2026/itsgf_gross_tax.catala_en.md` |
| `ItsgfJointLimit` | scope | `Itsgf_joint_limit` | `src/ip/2026/itsgf_joint_limit.catala_en.md` |
| `ItsgfLiquidableBase` | scope | `Itsgf_gross_tax` | `src/ip/2026/itsgf_gross_tax.catala_en.md` |
| `ItsgfNetTaxableBase` | scope | `Itsgf_taxable_base` | `src/ip/2026/itsgf_taxable_base.catala_en.md` |
| `ItsgfStateScale` | scope | `Itsgf_gross_tax` | `src/ip/2026/itsgf_gross_tax.catala_en.md` |
| `ItsgfTaxDue` | scope | `Itsgf_tax_due` | `src/ip/2026/itsgf_tax_due.catala_en.md` |
| `ItsgfTaxableEvent` | scope | `Itsgf_taxable_event` | `src/ip/2026/itsgf_taxable_event.catala_en.md` |
| `IvaActivityAllocationDeduction` | scope | `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` |
| `IvaAffectationDeduction` | scope | `Iva_deduction_limits` | `src/iva/2026/iva_deduction_limits.catala_en.md` |
| `IvaAgricultureApplicability` | scope | `Iva_agriculture_scope` | `src/iva/2026/iva_agriculture_scope.catala_en.md` |
| `IvaAgricultureCompensation` | scope | `Iva_agriculture_compensation` | `src/iva/2026/iva_agriculture_compensation.catala_en.md` |
| `IvaAgricultureCompensationClass` | enumeration | `Iva_agriculture_compensation` | `src/iva/2026/iva_agriculture_compensation.catala_en.md` |
| `IvaAgricultureCompensationRefund` | scope | `Iva_agriculture_compensation` | `src/iva/2026/iva_agriculture_compensation.catala_en.md` |
| `IvaAgricultureCompensationRefundObligor` | enumeration | `Iva_agriculture_compensation` | `src/iva/2026/iva_agriculture_compensation.catala_en.md` |
| `IvaAgricultureExclusionCause` | enumeration | `Iva_agriculture_scope` | `src/iva/2026/iva_agriculture_scope.catala_en.md` |
| `IvaAgricultureNonEligibleActivity` | enumeration | `Iva_agriculture_scope` | `src/iva/2026/iva_agriculture_scope.catala_en.md` |
| `IvaAgricultureObjectiveScope` | scope | `Iva_agriculture_scope` | `src/iva/2026/iva_agriculture_scope.catala_en.md` |
| `IvaBaseModificationExclusion` | scope | `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` |
| `IvaBaseReduction` | scope | `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` |
| `IvaCashBasisAccrual` | scope | `Iva_cash_basis_accrual` | `src/iva/2026/iva_cash_basis_accrual.catala_en.md` |
| `IvaCashBasisApplicability` | scope | `Iva_cash_basis_scope` | `src/iva/2026/iva_cash_basis_scope.catala_en.md` |
| `IvaCashBasisDeduction` | scope | `Iva_cash_basis_accrual` | `src/iva/2026/iva_cash_basis_accrual.catala_en.md` |
| `IvaCashBasisExclusionCause` | enumeration | `Iva_cash_basis_scope` | `src/iva/2026/iva_cash_basis_scope.catala_en.md` |
| `IvaCashBasisInsolvency` | scope | `Iva_cash_basis_accrual` | `src/iva/2026/iva_cash_basis_accrual.catala_en.md` |
| `IvaCashBasisObjectiveScope` | scope | `Iva_cash_basis_scope` | `src/iva/2026/iva_cash_basis_scope.catala_en.md` |
| `IvaCashBasisOperationExclusion` | enumeration | `Iva_cash_basis_scope` | `src/iva/2026/iva_cash_basis_scope.catala_en.md` |
| `IvaCashBasisRecipientDeduction` | scope | `Iva_cash_basis_accrual` | `src/iva/2026/iva_cash_basis_accrual.catala_en.md` |
| `IvaCommissionBase` | scope | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` |
| `IvaCommissionOperationClass` | enumeration | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` |
| `IvaDeductibleQuotaOrigin` | enumeration | `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` |
| `IvaDeductionAccrual` | scope | `Iva_deduction_requirements` | `src/iva/2026/iva_deduction_requirements.catala_en.md` |
| `IvaDeductionAccrualRule` | enumeration | `Iva_deduction_requirements` | `src/iva/2026/iva_deduction_requirements.catala_en.md` |
| `IvaDeductionCap` | scope | `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` |
| `IvaDeductionExerciseDeadline` | scope | `Iva_deduction_exercise` | `src/iva/2026/iva_deduction_exercise.catala_en.md` |
| `IvaDeductionFormalRequirements` | scope | `Iva_deduction_requirements` | `src/iva/2026/iva_deduction_requirements.catala_en.md` |
| `IvaDeductionRight` | scope | `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` |
| `IvaDeductionSupportingDocumentClass` | enumeration | `Iva_deduction_requirements` | `src/iva/2026/iva_deduction_requirements.catala_en.md` |
| `IvaDeductionTaxpayerRequirement` | scope | `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` |
| `IvaDefinitiveProrrataAndRegularisation` | scope | `Iva_prorrata_special` | `src/iva/2026/iva_prorrata_special.catala_en.md` |
| `IvaDestinationOperationClass` | enumeration | `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` |
| `IvaDestinationOperationDeduction` | scope | `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` |
| `IvaDestinationRectification` | scope | `Iva_deduction_exercise` | `src/iva/2026/iva_deduction_exercise.catala_en.md` |
| `IvaExcessCompensation` | scope | `Iva_deduction_exercise` | `src/iva/2026/iva_deduction_exercise.catala_en.md` |
| `IvaForeignCurrencyBase` | scope | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` |
| `IvaGeneralProrrataPercentage` | scope | `Iva_prorrata_general` | `src/iva/2026/iva_prorrata_general.catala_en.md` |
| `IvaInsolvencyBaseReduction` | scope | `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` |
| `IvaInsolvencyConclusionGround` | enumeration | `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` |
| `IvaInsolvencyPeriodSettlement` | scope | `Iva_period_settlement` | `src/iva/2026/iva_period_settlement.catala_en.md` |
| `IvaInterruptedActivityProrrata` | scope | `Iva_prorrata_special` | `src/iva/2026/iva_prorrata_special.catala_en.md` |
| `IvaInvestmentGoldSuppliedBase` | scope | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` |
| `IvaInvestmentGoodConcept` | scope | `Iva_investment_goods_regularisation` | `src/iva/2026/iva_investment_goods_regularisation.catala_en.md` |
| `IvaInvestmentGoodsAffectationDeduction` | scope | `Iva_deduction_limits` | `src/iva/2026/iva_deduction_limits.catala_en.md` |
| `IvaInvestmentGoodsDeliveryExclusion` | scope | `Iva_investment_goods_delivery` | `src/iva/2026/iva_investment_goods_delivery.catala_en.md` |
| `IvaInvestmentGoodsDeliveryRegularisation` | scope | `Iva_investment_goods_delivery` | `src/iva/2026/iva_investment_goods_delivery.catala_en.md` |
| `IvaInvestmentGoodsRegularisationAmount` | scope | `Iva_investment_goods_regularisation` | `src/iva/2026/iva_investment_goods_regularisation.catala_en.md` |
| `IvaInvestmentGoodsRegularisationExclusion` | scope | `Iva_investment_goods_regularisation` | `src/iva/2026/iva_investment_goods_regularisation.catala_en.md` |
| `IvaInvestmentGoodsRegularisationTrigger` | scope | `Iva_investment_goods_regularisation` | `src/iva/2026/iva_investment_goods_regularisation.catala_en.md` |
| `IvaInvestmentGoodsRegularisationYears` | scope | `Iva_investment_goods_regularisation` | `src/iva/2026/iva_investment_goods_regularisation.catala_en.md` |
| `IvaLinkedPartyBase` | scope | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` |
| `IvaMixedOperationSplit` | scope | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` |
| `IvaNonAffectationClass` | enumeration | `Iva_deduction_limits` | `src/iva/2026/iva_deduction_limits.catala_en.md` |
| `IvaNonDeductibleExpenseClass` | enumeration | `Iva_deduction_limits` | `src/iva/2026/iva_deduction_limits.catala_en.md` |
| `IvaNonDeductibleExpenses` | scope | `Iva_deduction_limits` | `src/iva/2026/iva_deduction_limits.catala_en.md` |
| `IvaNonInvestmentGoodClass` | enumeration | `Iva_investment_goods_regularisation` | `src/iva/2026/iva_investment_goods_regularisation.catala_en.md` |
| `IvaNonMonetaryConsideration` | scope | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` |
| `IvaOccasionalTransportDeduction` | scope | `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` |
| `IvaOperationQualification` | enumeration | `Iva_tax_rate` | `src/iva/2026/iva_tax_rate.catala_en.md` |
| `IvaPeriodSettlement` | scope | `Iva_period_settlement` | `src/iva/2026/iva_period_settlement.catala_en.md` |
| `IvaProrrataApplicability` | scope | `Iva_prorrata_general` | `src/iva/2026/iva_prorrata_general.catala_en.md` |
| `IvaProrrataClass` | scope | `Iva_prorrata_general` | `src/iva/2026/iva_prorrata_general.catala_en.md` |
| `IvaProrrataDeductionAmount` | scope | `Iva_prorrata_general` | `src/iva/2026/iva_prorrata_general.catala_en.md` |
| `IvaProvisionalProrrataPercentage` | scope | `Iva_prorrata_special` | `src/iva/2026/iva_prorrata_special.catala_en.md` |
| `IvaProvisionalTaxableBase` | scope | `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` |
| `IvaRefundAdministrationDeadline` | scope | `Iva_refund` | `src/iva/2026/iva_refund.catala_en.md` |
| `IvaRefundOfCreditBalance` | scope | `Iva_refund` | `src/iva/2026/iva_refund.catala_en.md` |
| `IvaRegularisationLiquidationPeriod` | enumeration | `Iva_investment_goods_regularisation` | `src/iva/2026/iva_investment_goods_regularisation.catala_en.md` |
| `IvaRetailSurchargeAmount` | scope | `Iva_retail_surcharge_rate` | `src/iva/2026/iva_retail_surcharge_rate.catala_en.md` |
| `IvaRetailSurchargeExcludedProductClass` | enumeration | `Iva_retail_surcharge_subjection` | `src/iva/2026/iva_retail_surcharge_subjection.catala_en.md` |
| `IvaRetailSurchargeOperationClass` | enumeration | `Iva_retail_surcharge_subjection` | `src/iva/2026/iva_retail_surcharge_subjection.catala_en.md` |
| `IvaRetailSurchargeRate` | scope | `Iva_retail_surcharge_rate` | `src/iva/2026/iva_retail_surcharge_rate.catala_en.md` |
| `IvaRetailSurchargeRateClass` | enumeration | `Iva_retail_surcharge_rate` | `src/iva/2026/iva_retail_surcharge_rate.catala_en.md` |
| `IvaRetailSurchargeSubjection` | scope | `Iva_retail_surcharge_subjection` | `src/iva/2026/iva_retail_surcharge_subjection.catala_en.md` |
| `IvaRetailTraderCondition` | scope | `Iva_retail_trader` | `src/iva/2026/iva_retail_trader.catala_en.md` |
| `IvaRetailTraderExclusionCause` | enumeration | `Iva_retail_trader` | `src/iva/2026/iva_retail_trader.catala_en.md` |
| `IvaSelfConsumptionBase` | scope | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` |
| `IvaSelfConsumptionClass` | enumeration | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` |
| `IvaSettlementFilingDeadline` | scope | `Iva_period_settlement` | `src/iva/2026/iva_period_settlement.catala_en.md` |
| `IvaSettlementObligations` | scope | `Iva_period_settlement` | `src/iva/2026/iva_period_settlement.catala_en.md` |
| `IvaSettlementPeriod` | scope | `Iva_period_settlement` | `src/iva/2026/iva_period_settlement.catala_en.md` |
| `IvaSettlementPeriodClass` | enumeration | `Iva_period_settlement` | `src/iva/2026/iva_period_settlement.catala_en.md` |
| `IvaSimplifiedAnnualSettlement` | scope | `Iva_simplified_settlement` | `src/iva/2026/iva_simplified_settlement.catala_en.md` |
| `IvaSimplifiedApplicability` | scope | `Iva_simplified_scope` | `src/iva/2026/iva_simplified_scope.catala_en.md` |
| `IvaSimplifiedExclusionCause` | enumeration | `Iva_simplified_scope` | `src/iva/2026/iva_simplified_scope.catala_en.md` |
| `IvaSimplifiedInstalmentPayments` | scope | `Iva_simplified_settlement` | `src/iva/2026/iva_simplified_settlement.catala_en.md` |
| `IvaSpecialProrrataDeduction` | scope | `Iva_prorrata_special` | `src/iva/2026/iva_prorrata_special.catala_en.md` |
| `IvaSupportedQuotaTiming` | scope | `Iva_deduction_exercise` | `src/iva/2026/iva_deduction_exercise.catala_en.md` |
| `IvaTaxAmount` | scope | `Iva_tax_rate` | `src/iva/2026/iva_tax_rate.catala_en.md` |
| `IvaTaxRate` | scope | `Iva_tax_rate` | `src/iva/2026/iva_tax_rate.catala_en.md` |
| `IvaTaxRateClass` | enumeration | `Iva_tax_rate` | `src/iva/2026/iva_tax_rate.catala_en.md` |
| `IvaTaxableBase` | scope | `Iva_taxable_base` | `src/iva/2026/iva_taxable_base.catala_en.md` |
| `IvaTaxableEvent` | scope | `Iva_tax_rate` | `src/iva/2026/iva_tax_rate.catala_en.md` |
| `IvaTreasuryCreditOnModification` | scope | `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` |
| `IvaUncollectibleCreditReduction` | scope | `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` |
| `IvaUncollectibleCreditTerm` | enumeration | `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` |
| `IvaVehicleClass` | enumeration | `Iva_deduction_limits` | `src/iva/2026/iva_deduction_limits.catala_en.md` |
| `JointFilingReduction` | scope | `Joint_filing` | `src/lirpf/2026/joint_filing.catala_en.md` |
| `JointFilingReduction2025` | scope | `Joint_filing_2025` | `src/lirpf/2025/joint_filing_2025.catala_en.md` |
| `LaRiojaAgrarianFeesDeduction` | scope | `LaRioja_agrarian_and_celiac_deductions` | `src/ccaa/2026/la_rioja/larioja_agrarian_and_celiac_deductions.catala_en.md` |
| `LaRiojaAuthorsCulturalGoodsDonationDeduction` | scope | `LaRioja_patronage_and_heritage_deductions` | `src/ccaa/2026/la_rioja/larioja_patronage_and_heritage_deductions.catala_en.md` |
| `LaRiojaBicycleDeduction` | scope | `LaRioja_vehicle_deductions` | `src/ccaa/2026/la_rioja/larioja_vehicle_deductions.catala_en.md` |
| `LaRiojaBicyclePurchase` | structure | `LaRioja_vehicle_deductions` | `src/ccaa/2026/la_rioja/larioja_vehicle_deductions.catala_en.md` |
| `LaRiojaBirthOrAdoptionDeduction` | scope | `LaRioja_birth_and_adoption_deduction` | `src/ccaa/2026/la_rioja/larioja_birth_and_adoption_deduction.catala_en.md` |
| `LaRiojaBornOrAdoptedChild` | structure | `LaRioja_birth_and_adoption_deduction` | `src/ccaa/2026/la_rioja/larioja_birth_and_adoption_deduction.catala_en.md` |
| `LaRiojaCeliacDeduction` | scope | `LaRioja_agrarian_and_celiac_deductions` | `src/ccaa/2026/la_rioja/larioja_agrarian_and_celiac_deductions.catala_en.md` |
| `LaRiojaCeliacFamilyMember` | structure | `LaRioja_agrarian_and_celiac_deductions` | `src/ccaa/2026/la_rioja/larioja_agrarian_and_celiac_deductions.catala_en.md` |
| `LaRiojaChildcareDeduction` | scope | `LaRioja_childcare_deductions` | `src/ccaa/2026/la_rioja/larioja_childcare_deductions.catala_en.md` |
| `LaRiojaChildcareExpense` | structure | `LaRioja_childcare_deductions` | `src/ccaa/2026/la_rioja/larioja_childcare_deductions.catala_en.md` |
| `LaRiojaCulturalCompaniesDonationsDeduction` | scope | `LaRioja_patronage_and_heritage_deductions` | `src/ccaa/2026/la_rioja/larioja_patronage_and_heritage_deductions.catala_en.md` |
| `LaRiojaDeductionsIncomeLimits` | scope | `LaRioja_deduction_limits` | `src/ccaa/2026/la_rioja/larioja_deduction_limits.catala_en.md` |
| `LaRiojaDescendantsDisabilityAllowance` | scope | `LaRioja_minimum` | `src/ccaa/2026/la_rioja/larioja_minimum.catala_en.md` |
| `LaRiojaDisabilityHomeWorksDeduction` | scope | `LaRioja_rural_and_disability_works_deductions` | `src/ccaa/2026/la_rioja/larioja_rural_and_disability_works_deductions.catala_en.md` |
| `LaRiojaElaDeduction` | scope | `LaRioja_sport_and_ela_deductions` | `src/ccaa/2026/la_rioja/larioja_sport_and_ela_deductions.catala_en.md` |
| `LaRiojaElectricVehicleCategory` | enumeration | `LaRioja_vehicle_deductions` | `src/ccaa/2026/la_rioja/larioja_vehicle_deductions.catala_en.md` |
| `LaRiojaElectricVehicleDeduction` | scope | `LaRioja_vehicle_deductions` | `src/ccaa/2026/la_rioja/larioja_vehicle_deductions.catala_en.md` |
| `LaRiojaElectricVehiclePurchase` | structure | `LaRioja_vehicle_deductions` | `src/ccaa/2026/la_rioja/larioja_vehicle_deductions.catala_en.md` |
| `LaRiojaFosterCareDeduction` | scope | `LaRioja_foster_care_deduction` | `src/ccaa/2026/la_rioja/larioja_foster_care_deduction.catala_en.md` |
| `LaRiojaFosterPlacement` | structure | `LaRioja_foster_care_deduction` | `src/ccaa/2026/la_rioja/larioja_foster_care_deduction.catala_en.md` |
| `LaRiojaGeneralScale` | scope | `LaRioja_scale` | `src/ccaa/2026/la_rioja/larioja_scale.catala_en.md` |
| `LaRiojaGrossTax` | scope | `LaRioja_scale` | `src/ccaa/2026/la_rioja/larioja_scale.catala_en.md` |
| `LaRiojaHeritageConservationDeduction` | scope | `LaRioja_patronage_and_heritage_deductions` | `src/ccaa/2026/la_rioja/larioja_patronage_and_heritage_deductions.catala_en.md` |
| `LaRiojaInternetAccessDeduction` | scope | `LaRioja_emancipated_young_deductions` | `src/ccaa/2026/la_rioja/larioja_emancipated_young_deductions.catala_en.md` |
| `LaRiojaMinimumAllocation` | scope | `LaRioja_scale` | `src/ccaa/2026/la_rioja/larioja_scale.catala_en.md` |
| `LaRiojaPatronageDeductionsLimit` | scope | `LaRioja_patronage_and_heritage_deductions` | `src/ccaa/2026/la_rioja/larioja_patronage_and_heritage_deductions.catala_en.md` |
| `LaRiojaPatronageDonationsDeduction` | scope | `LaRioja_patronage_and_heritage_deductions` | `src/ccaa/2026/la_rioja/larioja_patronage_and_heritage_deductions.catala_en.md` |
| `LaRiojaPersonalAndFamilyAllowance` | scope | `LaRioja_minimum` | `src/ccaa/2026/la_rioja/larioja_minimum.catala_en.md` |
| `LaRiojaRentalContract` | structure | `LaRioja_young_home_deductions` | `src/ccaa/2026/la_rioja/larioja_young_home_deductions.catala_en.md` |
| `LaRiojaRuralSecondHomeDeduction` | scope | `LaRioja_rural_and_disability_works_deductions` | `src/ccaa/2026/la_rioja/larioja_rural_and_disability_works_deductions.catala_en.md` |
| `LaRiojaSavingsScale` | scope | `LaRioja_scale` | `src/ccaa/2026/la_rioja/larioja_scale.catala_en.md` |
| `LaRiojaSmallMunicipalityChildcareDeduction` | scope | `LaRioja_childcare_deductions` | `src/ccaa/2026/la_rioja/larioja_childcare_deductions.catala_en.md` |
| `LaRiojaSmallMunicipalityHomeDeduction` | scope | `LaRioja_small_municipality_home_deduction` | `src/ccaa/2026/la_rioja/larioja_small_municipality_home_deduction.catala_en.md` |
| `LaRiojaSportDeduction` | scope | `LaRioja_sport_and_ela_deductions` | `src/ccaa/2026/la_rioja/larioja_sport_and_ela_deductions.catala_en.md` |
| `LaRiojaSportExpense` | structure | `LaRioja_sport_and_ela_deductions` | `src/ccaa/2026/la_rioja/larioja_sport_and_ela_deductions.catala_en.md` |
| `LaRiojaTaxLiability` | scope | `LaRioja_tax_liability` | `src/ccaa/2026/la_rioja/larioja_tax_liability.catala_en.md` |
| `LaRiojaTransitionalAcquisitionDeduction` | scope | `LaRioja_transitional_home_deductions` | `src/ccaa/2026/la_rioja/larioja_transitional_home_deductions.catala_en.md` |
| `LaRiojaTransitionalRehabilitationDeduction` | scope | `LaRioja_transitional_home_deductions` | `src/ccaa/2026/la_rioja/larioja_transitional_home_deductions.catala_en.md` |
| `LaRiojaUnderThreeChildMonths` | structure | `LaRioja_childcare_deductions` | `src/ccaa/2026/la_rioja/larioja_childcare_deductions.catala_en.md` |
| `LaRiojaUnderThreeMonthlyDeduction` | scope | `LaRioja_childcare_deductions` | `src/ccaa/2026/la_rioja/larioja_childcare_deductions.catala_en.md` |
| `LaRiojaUtilitiesDeduction` | scope | `LaRioja_emancipated_young_deductions` | `src/ccaa/2026/la_rioja/larioja_emancipated_young_deductions.catala_en.md` |
| `LaRiojaYoungHomeInvestmentDeduction` | scope | `LaRioja_young_home_deductions` | `src/ccaa/2026/la_rioja/larioja_young_home_deductions.catala_en.md` |
| `LaRiojaYoungHomeRentDeduction` | scope | `LaRioja_young_home_deductions` | `src/ccaa/2026/la_rioja/larioja_young_home_deductions.catala_en.md` |
| `LargeFamilyAndDisabilityDeduction` | scope | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `LargeFamilyAndDisabilityDeduction2025` | scope | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `LargeFamilyDeduction` | scope | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `LargeFamilyDeduction2025` | scope | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `LargeFamilySituation` | structure | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `LargeFamilySituation2025` | structure | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `LgtAdministrationDelay` | structure | `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` |
| `LgtAdministrationDelayKind` | enumeration | `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` |
| `LgtAssessmentLiquidationDeadline` | scope | `Lgt_voluntary_period_deadlines` | `src/lgt/2026/lgt_voluntary_period_deadlines.catala_en.md` |
| `LgtCompensationCheckPeriod` | scope | `Lgt_prescription_periods` | `src/lgt/2026/lgt_prescription_periods.catala_en.md` |
| `LgtConflictPenaltySituation` | enumeration | `Lgt_penalty_norm_conflict` | `src/lgt/2026/lgt_penalty_norm_conflict.catala_en.md` |
| `LgtDefaultInterestAccrual` | scope | `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` |
| `LgtDefaultInterestAmount` | scope | `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` |
| `LgtDefaultInterestNewLiquidation` | scope | `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` |
| `LgtDefaultInterestPeriod` | scope | `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` |
| `LgtDefaultInterestRate` | scope | `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` |
| `LgtDefaultInterestTrigger` | enumeration | `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` |
| `LgtEnforcementInterestCompatibility` | scope | `Lgt_enforcement_surcharges` | `src/lgt/2026/lgt_enforcement_surcharges.catala_en.md` |
| `LgtEnforcementSurcharge` | scope | `Lgt_enforcement_surcharges` | `src/lgt/2026/lgt_enforcement_surcharges.catala_en.md` |
| `LgtEnforcementSurchargeType` | enumeration | `Lgt_enforcement_surcharges` | `src/lgt/2026/lgt_enforcement_surcharges.catala_en.md` |
| `LgtFraudulentMeans` | scope | `Lgt_penalty_common_rules` | `src/lgt/2026/lgt_penalty_common_rules.catala_en.md` |
| `LgtImproperItemKind` | enumeration | `Lgt_penalty_improper_requests_and_offsets` | `src/lgt/2026/lgt_penalty_improper_requests_and_offsets.catala_en.md` |
| `LgtInfringementClass` | enumeration | `Lgt_penalty_common_rules` | `src/lgt/2026/lgt_penalty_common_rules.catala_en.md` |
| `LgtInterestRateSegment` | structure | `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` |
| `LgtInterruptionExtension` | enumeration | `Lgt_prescription_interruption` | `src/lgt/2026/lgt_prescription_interruption.catala_en.md` |
| `LgtInterruptiveAct` | structure | `Lgt_prescription_interruption` | `src/lgt/2026/lgt_prescription_interruption.catala_en.md` |
| `LgtInterruptiveActKind` | enumeration | `Lgt_prescription_interruption` | `src/lgt/2026/lgt_prescription_interruption.catala_en.md` |
| `LgtLateFilingSurcharge` | scope | `Lgt_late_filing_surcharge` | `src/lgt/2026/lgt_late_filing_surcharge.catala_en.md` |
| `LgtLateFilingSurchargeApplicability` | scope | `Lgt_late_filing_surcharge` | `src/lgt/2026/lgt_late_filing_surcharge.catala_en.md` |
| `LgtLateFilingSurchargeInterest` | scope | `Lgt_late_filing_surcharge` | `src/lgt/2026/lgt_late_filing_surcharge.catala_en.md` |
| `LgtLateFilingSurchargeReduction` | scope | `Lgt_late_filing_surcharge` | `src/lgt/2026/lgt_late_filing_surcharge.catala_en.md` |
| `LgtLateFilingSurchargeWaiver` | scope | `Lgt_late_filing_surcharge` | `src/lgt/2026/lgt_late_filing_surcharge.catala_en.md` |
| `LgtNormConflictApplication` | scope | `Lgt_qualification_abuse_and_simulation` | `src/lgt/2026/lgt_qualification_abuse_and_simulation.catala_en.md` |
| `LgtOcultation` | scope | `Lgt_penalty_common_rules` | `src/lgt/2026/lgt_penalty_common_rules.catala_en.md` |
| `LgtPenaltyBaseApplication` | scope | `Lgt_penalty_common_rules` | `src/lgt/2026/lgt_penalty_common_rules.catala_en.md` |
| `LgtPenaltyFailureToPay` | scope | `Lgt_penalty_failure_to_pay` | `src/lgt/2026/lgt_penalty_failure_to_pay.catala_en.md` |
| `LgtPenaltyGradation` | scope | `Lgt_penalty_gradation_and_reductions` | `src/lgt/2026/lgt_penalty_gradation_and_reductions.catala_en.md` |
| `LgtPenaltyImproperBenefitRequest` | scope | `Lgt_penalty_improper_requests_and_offsets` | `src/lgt/2026/lgt_penalty_improper_requests_and_offsets.catala_en.md` |
| `LgtPenaltyImproperItems` | scope | `Lgt_penalty_improper_requests_and_offsets` | `src/lgt/2026/lgt_penalty_improper_requests_and_offsets.catala_en.md` |
| `LgtPenaltyImproperRefundRequest` | scope | `Lgt_penalty_improper_requests_and_offsets` | `src/lgt/2026/lgt_penalty_improper_requests_and_offsets.catala_en.md` |
| `LgtPenaltyImproperRefunds` | scope | `Lgt_penalty_assessment_and_refunds` | `src/lgt/2026/lgt_penalty_assessment_and_refunds.catala_en.md` |
| `LgtPenaltyIncompleteDeclaration` | scope | `Lgt_penalty_assessment_and_refunds` | `src/lgt/2026/lgt_penalty_assessment_and_refunds.catala_en.md` |
| `LgtPenaltyNormConflict` | scope | `Lgt_penalty_norm_conflict` | `src/lgt/2026/lgt_penalty_norm_conflict.catala_en.md` |
| `LgtPenaltyReduction` | scope | `Lgt_penalty_gradation_and_reductions` | `src/lgt/2026/lgt_penalty_gradation_and_reductions.catala_en.md` |
| `LgtPrescribedRight` | enumeration | `Lgt_prescription_periods` | `src/lgt/2026/lgt_prescription_periods.catala_en.md` |
| `LgtPrescriptionInterruption` | scope | `Lgt_prescription_interruption` | `src/lgt/2026/lgt_prescription_interruption.catala_en.md` |
| `LgtPrescriptionPeriod` | scope | `Lgt_prescription_periods` | `src/lgt/2026/lgt_prescription_periods.catala_en.md` |
| `LgtPrescriptionRestartState` | enumeration | `Lgt_prescription_interruption` | `src/lgt/2026/lgt_prescription_interruption.catala_en.md` |
| `LgtPrescriptionStartDate` | scope | `Lgt_prescription_computation` | `src/lgt/2026/lgt_prescription_computation.catala_en.md` |
| `LgtPrescriptionStartRule` | enumeration | `Lgt_prescription_computation` | `src/lgt/2026/lgt_prescription_computation.catala_en.md` |
| `LgtQualification` | scope | `Lgt_qualification_abuse_and_simulation` | `src/lgt/2026/lgt_qualification_abuse_and_simulation.catala_en.md` |
| `LgtSelfAssessmentDeadline` | scope | `Lgt_voluntary_period_deadlines` | `src/lgt/2026/lgt_voluntary_period_deadlines.catala_en.md` |
| `LgtSimulation` | scope | `Lgt_qualification_abuse_and_simulation` | `src/lgt/2026/lgt_qualification_abuse_and_simulation.catala_en.md` |
| `LgtTaxationRegime` | enumeration | `Lgt_qualification_abuse_and_simulation` | `src/lgt/2026/lgt_qualification_abuse_and_simulation.catala_en.md` |
| `LibertyAndDependencyExemptions2025` | scope | `Exemptions_and_accrual_2025` | `src/lirpf/2025/exemptions_and_accrual_2025.catala_en.md` |
| `LisAccountingImputation` | scope | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisAccountingImputationDetermination` | structure | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisAccountingImputationOutcome` | structure | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisAccountingImputationStatus` | enumeration | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisAccountingPolicyChange` | scope | `Lis_accounting_policy_change` | `src/lis/2026/lis_accounting_policy_change.catala_en.md` |
| `LisAccountingRecord` | enumeration | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisAccountingRecordExceptionStatus` | enumeration | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisAdjustmentsCertification` | enumeration | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisAssetImpairmentDeduction` | scope | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` |
| `LisCapitalReductionIncome` | scope | `Lis_related_party_transactions` | `src/lis/2026/lis_related_party_transactions.catala_en.md` |
| `LisConstantPercentageDepreciation` | scope | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` |
| `LisCreditImpairmentDeduction` | scope | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` |
| `LisDeferredCreditImpairmentOutcome` | structure | `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` |
| `LisDeferredCreditImpairmentStatus` | enumeration | `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` |
| `LisDeferredInstalment` | structure | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisDeferredInstalmentCreditImpairment` | scope | `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` |
| `LisDeferredPriceAccrualElection` | scope | `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` |
| `LisDeferredPriceFinancialComponent` | scope | `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` |
| `LisDeferredPriceFinancialOutcome` | structure | `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` |
| `LisDeferredPriceFinancialStatus` | enumeration | `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` |
| `LisDeferredPriceOperation` | scope | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisDeferredPricePartialEarlyRealisation` | scope | `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` |
| `LisDeferredRentAmounts` | structure | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisDeferredRentOutcome` | structure | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisDeferredRentStatus` | enumeration | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisDepreciationAssetClass` | enumeration | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` |
| `LisExpenseItem` | structure | `Lis_non_deductible_expenses` | `src/lis/2026/lis_non_deductible_expenses.catala_en.md` |
| `LisExpenseReversal` | structure | `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` |
| `LisFreeDepreciation` | scope | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` |
| `LisGrossTax` | scope | `Lis_gross_tax` | `src/lis/2026/lis_gross_tax.catala_en.md` |
| `LisGrossTaxOutcome` | structure | `Lis_gross_tax` | `src/lis/2026/lis_gross_tax.catala_en.md` |
| `LisGrossTaxStatus` | enumeration | `Lis_gross_tax` | `src/lis/2026/lis_gross_tax.catala_en.md` |
| `LisImputationCriterion` | enumeration | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisImputationOutcome` | enumeration | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisInstalmentPaymentObligation` | scope | `Lis_instalment_payment` | `src/lis/2026/lis_instalment_payment.catala_en.md` |
| `LisIntangibleDepreciationLimit` | scope | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` |
| `LisLossOffset` | scope | `Lis_loss_offset` | `src/lis/2026/lis_loss_offset.catala_en.md` |
| `LisLossOffsetLimitCertification` | enumeration | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisLowerTaxationComparison` | structure | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisLowerTaxationProof` | enumeration | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisMarketValueIncome` | scope | `Lis_related_party_transactions` | `src/lis/2026/lis_related_party_transactions.catala_en.md` |
| `LisNegativeBaseCarryforward` | structure | `Lis_loss_offset` | `src/lis/2026/lis_loss_offset.catala_en.md` |
| `LisNetFinancialExpensesDeduction` | scope | `Lis_related_party_transactions` | `src/lis/2026/lis_related_party_transactions.catala_en.md` |
| `LisNetTax` | scope | `Lis_net_tax` | `src/lis/2026/lis_net_tax.catala_en.md` |
| `LisNetTaxAdjustmentsCertification` | enumeration | `Lis_net_tax` | `src/lis/2026/lis_net_tax.catala_en.md` |
| `LisNetTaxOutcome` | structure | `Lis_net_tax` | `src/lis/2026/lis_net_tax.catala_en.md` |
| `LisNetTaxStatus` | enumeration | `Lis_net_tax` | `src/lis/2026/lis_net_tax.catala_en.md` |
| `LisNonDeductibleExpenseClass` | enumeration | `Lis_non_deductible_expenses` | `src/lis/2026/lis_non_deductible_expenses.catala_en.md` |
| `LisNonDeductibleExpenseReversal` | scope | `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` |
| `LisNonDeductibleExpenses` | scope | `Lis_non_deductible_expenses` | `src/lis/2026/lis_non_deductible_expenses.catala_en.md` |
| `LisPeriodInstalmentPayment` | scope | `Lis_instalment_payment` | `src/lis/2026/lis_instalment_payment.catala_en.md` |
| `LisPriorPeriodInstalmentPayment` | scope | `Lis_instalment_payment` | `src/lis/2026/lis_instalment_payment.catala_en.md` |
| `LisProvisionClass` | enumeration | `Lis_provisions` | `src/lis/2026/lis_provisions.catala_en.md` |
| `LisProvisionDeduction` | scope | `Lis_provisions` | `src/lis/2026/lis_provisions.catala_en.md` |
| `LisRelatedPartyDifferenceAllocation` | scope | `Lis_related_party_transactions` | `src/lis/2026/lis_related_party_transactions.catala_en.md` |
| `LisRelatedPartyDocumentation` | scope | `Lis_related_party_transactions` | `src/lis/2026/lis_related_party_transactions.catala_en.md` |
| `LisRelatedPartyProfessionalServices` | scope | `Lis_related_party_transactions` | `src/lis/2026/lis_related_party_transactions.catala_en.md` |
| `LisReversalAmounts` | structure | `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` |
| `LisReversalAttribution` | enumeration | `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` |
| `LisReversalDeterminationStatus` | enumeration | `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` |
| `LisReversalOrigin` | structure | `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` |
| `LisReversalOriginEvidence` | enumeration | `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` |
| `LisReversalOutcome` | structure | `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` |
| `LisSeverancePaymentDeduction` | scope | `Lis_non_deductible_expenses` | `src/lis/2026/lis_non_deductible_expenses.catala_en.md` |
| `LisStraightLineDepreciation` | scope | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` |
| `LisSumOfDigitsDepreciation` | scope | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` |
| `LisTaxAdjustment` | structure | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisTaxRate` | scope | `Lis_tax_rate` | `src/lis/2026/lis_tax_rate.catala_en.md` |
| `LisTaxableBase` | scope | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisTaxableBaseAmounts` | structure | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisTaxableBaseOutcome` | structure | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisTaxableBaseStatus` | enumeration | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` |
| `LisWarrantyProvisionLimit` | scope | `Lis_provisions` | `src/lis/2026/lis_provisions.catala_en.md` |
| `LscCapitalBelowLegalMinimum` | scope | `Lsc_minimum_capital` | `src/lsc/2026/lsc_minimum_capital.catala_en.md` |
| `LscDirectorProfitSharingAmount` | scope | `Lsc_profit_sharing_remuneration` | `src/lsc/2026/lsc_profit_sharing_remuneration.catala_en.md` |
| `LscDirectorProfitSharingPercentage` | scope | `Lsc_profit_sharing_remuneration` | `src/lsc/2026/lsc_profit_sharing_remuneration.catala_en.md` |
| `LscDirectorRemunerationConcept` | enumeration | `Lsc_director_remuneration` | `src/lsc/2026/lsc_director_remuneration.catala_en.md` |
| `LscDirectorRemunerationItem` | structure | `Lsc_director_remuneration` | `src/lsc/2026/lsc_director_remuneration.catala_en.md` |
| `LscDirectorRemunerationMaximum` | scope | `Lsc_director_remuneration` | `src/lsc/2026/lsc_director_remuneration.catala_en.md` |
| `LscDirectorRemunerationRegime` | scope | `Lsc_director_remuneration` | `src/lsc/2026/lsc_director_remuneration.catala_en.md` |
| `LscDissolutionByCapitalBelowLegalMinimum` | scope | `Lsc_losses_and_dissolution` | `src/lsc/2026/lsc_losses_and_dissolution.catala_en.md` |
| `LscDissolutionByLosses` | scope | `Lsc_losses_and_dissolution` | `src/lsc/2026/lsc_losses_and_dissolution.catala_en.md` |
| `LscDividendDistribution` | scope | `Lsc_dividend_distribution` | `src/lsc/2026/lsc_dividend_distribution.catala_en.md` |
| `LscDividendDistributionLimit` | scope | `Lsc_dividend_distribution` | `src/lsc/2026/lsc_dividend_distribution.catala_en.md` |
| `LscExecutiveDirectorContract` | scope | `Lsc_director_remuneration` | `src/lsc/2026/lsc_director_remuneration.catala_en.md` |
| `LscExecutiveRemunerationStatus` | enumeration | `Lsc_director_remuneration` | `src/lsc/2026/lsc_director_remuneration.catala_en.md` |
| `LscInterimDividendMaximum` | scope | `Lsc_interim_dividend` | `src/lsc/2026/lsc_interim_dividend.catala_en.md` |
| `LscInterimDividendRequirement` | scope | `Lsc_interim_dividend` | `src/lsc/2026/lsc_interim_dividend.catala_en.md` |
| `LscLegalReserveAfterCapitalReduction` | scope | `Lsc_legal_reserve` | `src/lsc/2026/lsc_legal_reserve.catala_en.md` |
| `LscLegalReserveAvailability` | scope | `Lsc_legal_reserve` | `src/lsc/2026/lsc_legal_reserve.catala_en.md` |
| `LscLegalReserveEndowment` | scope | `Lsc_legal_reserve` | `src/lsc/2026/lsc_legal_reserve.catala_en.md` |
| `LscLimitedLiabilityOwnSharesAcquisition` | scope | `Lsc_own_shares` | `src/lsc/2026/lsc_own_shares.catala_en.md` |
| `LscMandatoryCapitalReduction` | scope | `Lsc_losses_and_dissolution` | `src/lsc/2026/lsc_losses_and_dissolution.catala_en.md` |
| `LscMinimumShareCapital` | scope | `Lsc_minimum_capital` | `src/lsc/2026/lsc_minimum_capital.catala_en.md` |
| `LscOwnSharesAcquisitionCase` | enumeration | `Lsc_own_shares` | `src/lsc/2026/lsc_own_shares.catala_en.md` |
| `LscOwnSharesAuthorisationDuration` | scope | `Lsc_own_shares` | `src/lsc/2026/lsc_own_shares.catala_en.md` |
| `LscOwnSharesIndisposableReserve` | scope | `Lsc_own_shares` | `src/lsc/2026/lsc_own_shares.catala_en.md` |
| `LscPublicLimitedOwnSharesLimit` | scope | `Lsc_own_shares` | `src/lsc/2026/lsc_own_shares.catala_en.md` |
| `LscResearchAndDevelopmentDistributionLimit` | scope | `Lsc_dividend_distribution` | `src/lsc/2026/lsc_dividend_distribution.catala_en.md` |
| `LscShareBasedDirectorRemuneration` | scope | `Lsc_profit_sharing_remuneration` | `src/lsc/2026/lsc_profit_sharing_remuneration.catala_en.md` |
| `LscSubMinimumCapitalRules` | scope | `Lsc_minimum_capital` | `src/lsc/2026/lsc_minimum_capital.catala_en.md` |
| `MadridAscendantsAllowance` | scope | `Madrid_taxpayer_and_ascendants_minimum` | `src/ccaa/2026/madrid/madrid_taxpayer_and_ascendants_minimum.catala_en.md` |
| `MadridAscendantsAllowance2022` | scope | `Madrid_minimum_2022` | `src/ccaa/2022/madrid/madrid_minimum_2022.catala_en.md` |
| `MadridAscendantsAllowance2023` | scope | `Madrid_minimum_2023` | `src/ccaa/2023/madrid/madrid_minimum_2023.catala_en.md` |
| `MadridAscendantsAllowance2024` | scope | `Madrid_minimum_2024` | `src/ccaa/2024/madrid/madrid_minimum_2024.catala_en.md` |
| `MadridAscendantsAllowance2025` | scope | `Madrid_minimum_2025` | `src/ccaa/2025/madrid/madrid_minimum_2025.catala_en.md` |
| `MadridAscendantsCareDeduction` | scope | `Madrid_ascendants_and_selfemployment_deductions` | `src/ccaa/2026/madrid/madrid_ascendants_and_selfemployment_deductions.catala_en.md` |
| `MadridBirthOrAdoptionDeduction` | scope | `Madrid_birth_and_adoption_deductions` | `src/ccaa/2026/madrid/madrid_birth_and_adoption_deductions.catala_en.md` |
| `MadridBirthOrAdoptionHousingDeduction` | scope | `Madrid_deferred_housing_deductions` | `src/ccaa/2026/madrid/madrid_deferred_housing_deductions.catala_en.md` |
| `MadridDeductionsIncomeLimits` | scope | `Madrid_deduction_limits` | `src/ccaa/2026/madrid/madrid_deduction_limits.catala_en.md` |
| `MadridDepopulationHousingAcquisitionDeduction` | scope | `Madrid_deferred_housing_deductions` | `src/ccaa/2026/madrid/madrid_deferred_housing_deductions.catala_en.md` |
| `MadridDepopulationResidenceChangeDeduction` | scope | `Madrid_vacant_and_depopulation_housing_deductions` | `src/ccaa/2026/madrid/madrid_vacant_and_depopulation_housing_deductions.catala_en.md` |
| `MadridDescendantsAllowance` | scope | `Madrid_descendants_minimum` | `src/ccaa/2026/madrid/madrid_descendants_minimum.catala_en.md` |
| `MadridDescendantsAllowance2022` | scope | `Madrid_minimum_2022` | `src/ccaa/2022/madrid/madrid_minimum_2022.catala_en.md` |
| `MadridDescendantsAllowance2023` | scope | `Madrid_minimum_2023` | `src/ccaa/2023/madrid/madrid_minimum_2023.catala_en.md` |
| `MadridDescendantsAllowance2024` | scope | `Madrid_minimum_2024` | `src/ccaa/2024/madrid/madrid_minimum_2024.catala_en.md` |
| `MadridDescendantsAllowance2025` | scope | `Madrid_minimum_2025` | `src/ccaa/2025/madrid/madrid_minimum_2025.catala_en.md` |
| `MadridDisabilityAllowance` | scope | `Madrid_disability_minimum` | `src/ccaa/2026/madrid/madrid_disability_minimum.catala_en.md` |
| `MadridDisabilityAllowance2022` | scope | `Madrid_minimum_2022` | `src/ccaa/2022/madrid/madrid_minimum_2022.catala_en.md` |
| `MadridDisabilityAllowance2023` | scope | `Madrid_minimum_2023` | `src/ccaa/2023/madrid/madrid_minimum_2023.catala_en.md` |
| `MadridDisabilityAllowance2024` | scope | `Madrid_minimum_2024` | `src/ccaa/2024/madrid/madrid_minimum_2024.catala_en.md` |
| `MadridDisabilityAllowance2025` | scope | `Madrid_minimum_2025` | `src/ccaa/2025/madrid/madrid_minimum_2025.catala_en.md` |
| `MadridDonationsDeduction` | scope | `Madrid_donations_deduction` | `src/ccaa/2026/madrid/madrid_donations_deduction.catala_en.md` |
| `MadridEducationExpensesDeduction` | scope | `Madrid_education_deductions` | `src/ccaa/2026/madrid/madrid_education_deductions.catala_en.md` |
| `MadridEntityInvestment` | structure | `Madrid_investment_deductions` | `src/ccaa/2026/madrid/madrid_investment_deductions.catala_en.md` |
| `MadridFamilyFosterCareDeduction` | scope | `Madrid_foster_care_deductions` | `src/ccaa/2026/madrid/madrid_foster_care_deductions.catala_en.md` |
| `MadridFosteredMinor` | structure | `Madrid_foster_care_deductions` | `src/ccaa/2026/madrid/madrid_foster_care_deductions.catala_en.md` |
| `MadridFosteredPerson` | structure | `Madrid_foster_care_deductions` | `src/ccaa/2026/madrid/madrid_foster_care_deductions.catala_en.md` |
| `MadridGeneralScale` | scope | `Madrid_regional_gross_tax` | `src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md` |
| `MadridGeneralScale2022` | scope | `Madrid_scale_2022` | `src/ccaa/2022/madrid/madrid_scale_2022.catala_en.md` |
| `MadridGeneralScale2023` | scope | `Madrid_scale_2023` | `src/ccaa/2023/madrid/madrid_scale_2023.catala_en.md` |
| `MadridGeneralScale2024` | scope | `Madrid_scale_2024` | `src/ccaa/2024/madrid/madrid_scale_2024.catala_en.md` |
| `MadridGeneralScale2025` | scope | `Madrid_scale_2025` | `src/ccaa/2025/madrid/madrid_scale_2025.catala_en.md` |
| `MadridGrossTax` | scope | `Madrid_regional_gross_tax` | `src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md` |
| `MadridHouseholdEmployeeContributionsDeduction` | scope | `Madrid_education_deductions` | `src/ccaa/2026/madrid/madrid_education_deductions.catala_en.md` |
| `MadridInternationalAdoptionDeduction` | scope | `Madrid_birth_and_adoption_deductions` | `src/ccaa/2026/madrid/madrid_birth_and_adoption_deductions.catala_en.md` |
| `MadridLargeFamilyCategory` | enumeration | `Madrid_large_family_deductions` | `src/ccaa/2026/madrid/madrid_large_family_deductions.catala_en.md` |
| `MadridLargeFamilyDeduction` | scope | `Madrid_large_family_deductions` | `src/ccaa/2026/madrid/madrid_large_family_deductions.catala_en.md` |
| `MadridLeaseExpensesDeduction` | scope | `Madrid_housing_lease_deductions` | `src/ccaa/2026/madrid/madrid_housing_lease_deductions.catala_en.md` |
| `MadridLowIncomeLargeFamilyDeduction` | scope | `Madrid_large_family_deductions` | `src/ccaa/2026/madrid/madrid_large_family_deductions.catala_en.md` |
| `MadridMabInvestmentDeduction` | scope | `Madrid_investment_deductions` | `src/ccaa/2026/madrid/madrid_investment_deductions.catala_en.md` |
| `MadridMortgageCostIncreaseDeduction` | scope | `Madrid_mortgage_interest_deductions` | `src/ccaa/2026/madrid/madrid_mortgage_interest_deductions.catala_en.md` |
| `MadridNewEntityInvestmentDeduction` | scope | `Madrid_investment_deductions` | `src/ccaa/2026/madrid/madrid_investment_deductions.catala_en.md` |
| `MadridNewResidentInvestmentDeduction` | scope | `Madrid_investment_deductions` | `src/ccaa/2026/madrid/madrid_investment_deductions.catala_en.md` |
| `MadridPrimaryResidenceLeaseDeduction` | scope | `Madrid_housing_lease_deductions` | `src/ccaa/2026/madrid/madrid_housing_lease_deductions.catala_en.md` |
| `MadridRegionalSettlement` | scope | `Madrid_regional_settlement` | `src/ccaa/2026/madrid/madrid_regional_settlement.catala_en.md` |
| `MadridRegionalSettlement2025` | scope | `Madrid_regional_settlement_2025` | `src/ccaa/2025/madrid/madrid_regional_settlement_2025.catala_en.md` |
| `MadridSavingsScale` | scope | `Madrid_regional_gross_tax` | `src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md` |
| `MadridStudentEducationExpenses` | structure | `Madrid_education_deductions` | `src/ccaa/2026/madrid/madrid_education_deductions.catala_en.md` |
| `MadridStudiesLoanInterestDeduction` | scope | `Madrid_studies_deductions` | `src/ccaa/2026/madrid/madrid_studies_deductions.catala_en.md` |
| `MadridStudyLoan` | structure | `Madrid_studies_deductions` | `src/ccaa/2026/madrid/madrid_studies_deductions.catala_en.md` |
| `MadridTaxpayerPersonalAllowance` | scope | `Madrid_taxpayer_and_ascendants_minimum` | `src/ccaa/2026/madrid/madrid_taxpayer_and_ascendants_minimum.catala_en.md` |
| `MadridTaxpayerPersonalAllowance2022` | scope | `Madrid_minimum_2022` | `src/ccaa/2022/madrid/madrid_minimum_2022.catala_en.md` |
| `MadridTaxpayerPersonalAllowance2023` | scope | `Madrid_minimum_2023` | `src/ccaa/2023/madrid/madrid_minimum_2023.catala_en.md` |
| `MadridTaxpayerPersonalAllowance2024` | scope | `Madrid_minimum_2024` | `src/ccaa/2024/madrid/madrid_minimum_2024.catala_en.md` |
| `MadridTaxpayerPersonalAllowance2025` | scope | `Madrid_minimum_2025` | `src/ccaa/2025/madrid/madrid_minimum_2025.catala_en.md` |
| `MadridUnpaidElderlyFosterCareDeduction` | scope | `Madrid_foster_care_deductions` | `src/ccaa/2026/madrid/madrid_foster_care_deductions.catala_en.md` |
| `MadridVacantHousingLeaseDeduction` | scope | `Madrid_vacant_and_depopulation_housing_deductions` | `src/ccaa/2026/madrid/madrid_vacant_and_depopulation_housing_deductions.catala_en.md` |
| `MadridYoungMortgageInterestDeduction` | scope | `Madrid_mortgage_interest_deductions` | `src/ccaa/2026/madrid/madrid_mortgage_interest_deductions.catala_en.md` |
| `MadridYoungSelfEmploymentDeduction` | scope | `Madrid_ascendants_and_selfemployment_deductions` | `src/ccaa/2026/madrid/madrid_ascendants_and_selfemployment_deductions.catala_en.md` |
| `MadridYoungStudiesDeduction` | scope | `Madrid_studies_deductions` | `src/ccaa/2026/madrid/madrid_studies_deductions.catala_en.md` |
| `MaternityChild` | structure | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `MaternityChild2025` | structure | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `MaternityDeduction` | scope | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` |
| `MaternityDeduction2025` | scope | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` |
| `MinimumWithholdingRateCase` | enumeration | `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` |
| `MinimumWithholdingRateCase2025` | enumeration | `Withholdings_2025` | `src/lirpf/2025/withholdings_2025.catala_en.md` |
| `Modelo100StateReturn` | scope | `Filing_obligation_and_modelo100` | `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md` |
| `Modelo100StateReturn2025` | scope | `Filing_obligation_and_modelo100_2025` | `src/lirpf/2025/filing_obligation_and_modelo100_2025.catala_en.md` |
| `MurciaAscendantCareReconciliationDeduction` | scope | `Murcia_household_care_deductions` | `src/ccaa/2026/murcia/murcia_household_care_deductions.catala_en.md` |
| `MurciaBiosanitaryResearchDonationDeduction` | scope | `Murcia_donations_deductions` | `src/ccaa/2026/murcia/murcia_donations_deductions.catala_en.md` |
| `MurciaBirthOrAdoptionDeduction` | scope | `Murcia_birth_and_disability_deductions` | `src/ccaa/2026/murcia/murcia_birth_and_disability_deductions.catala_en.md` |
| `MurciaChildcareDeduction` | scope | `Murcia_childcare_deduction` | `src/ccaa/2026/murcia/murcia_childcare_deduction.catala_en.md` |
| `MurciaChildcareExpense` | structure | `Murcia_childcare_deduction` | `src/ccaa/2026/murcia/murcia_childcare_deduction.catala_en.md` |
| `MurciaChildcareReconciliationDeduction` | scope | `Murcia_household_care_deductions` | `src/ccaa/2026/murcia/murcia_household_care_deductions.catala_en.md` |
| `MurciaCulturalHeritageAssetDonationDeduction` | scope | `Murcia_donations_deductions` | `src/ccaa/2026/murcia/murcia_donations_deductions.catala_en.md` |
| `MurciaCulturalPatronageDonationDeduction` | scope | `Murcia_donations_deductions` | `src/ccaa/2026/murcia/murcia_donations_deductions.catala_en.md` |
| `MurciaElectricVehicleCategory` | enumeration | `Murcia_energy_and_electric_vehicle_deductions` | `src/ccaa/2026/murcia/murcia_energy_and_electric_vehicle_deductions.catala_en.md` |
| `MurciaElectricVehicleChargingPointDeduction` | scope | `Murcia_water_and_charging_deductions` | `src/ccaa/2026/murcia/murcia_water_and_charging_deductions.catala_en.md` |
| `MurciaElectricVehicleKind` | structure | `Murcia_energy_and_electric_vehicle_deductions` | `src/ccaa/2026/murcia/murcia_energy_and_electric_vehicle_deductions.catala_en.md` |
| `MurciaElectricVehiclePurchaseDeduction` | scope | `Murcia_energy_and_electric_vehicle_deductions` | `src/ccaa/2026/murcia/murcia_energy_and_electric_vehicle_deductions.catala_en.md` |
| `MurciaFosterCarePerson` | structure | `Murcia_foster_care_deduction` | `src/ccaa/2026/murcia/murcia_foster_care_deduction.catala_en.md` |
| `MurciaGeneralScale` | scope | `Murcia_scale` | `src/ccaa/2026/murcia/murcia_scale.catala_en.md` |
| `MurciaGrossTax` | scope | `Murcia_scale` | `src/ccaa/2026/murcia/murcia_scale.catala_en.md` |
| `MurciaHouseholdCareDeductionLimit` | scope | `Murcia_household_care_deductions` | `src/ccaa/2026/murcia/murcia_household_care_deductions.catala_en.md` |
| `MurciaHousingInvestmentDeduction` | scope | `Murcia_housing_deductions` | `src/ccaa/2026/murcia/murcia_housing_deductions.catala_en.md` |
| `MurciaInternetAccessDeduction` | scope | `Murcia_sport_veterinary_and_internet_deductions` | `src/ccaa/2026/murcia/murcia_sport_veterinary_and_internet_deductions.catala_en.md` |
| `MurciaLanguageCourseExpense` | structure | `Murcia_education_and_health_expense_deductions` | `src/ccaa/2026/murcia/murcia_education_and_health_expense_deductions.catala_en.md` |
| `MurciaLanguageLearningDeduction` | scope | `Murcia_education_and_health_expense_deductions` | `src/ccaa/2026/murcia/murcia_education_and_health_expense_deductions.catala_en.md` |
| `MurciaLargeFamilyCategory` | enumeration | `Murcia_housing_deductions` | `src/ccaa/2026/murcia/murcia_housing_deductions.catala_en.md` |
| `MurciaLargeFamilyHousingDeduction` | scope | `Murcia_housing_deductions` | `src/ccaa/2026/murcia/murcia_housing_deductions.catala_en.md` |
| `MurciaMabInvestmentDeduction` | scope | `Murcia_business_investment_deductions` | `src/ccaa/2026/murcia/murcia_business_investment_deductions.catala_en.md` |
| `MurciaMinimumAllocation` | scope | `Murcia_scale` | `src/ccaa/2026/murcia/murcia_scale.catala_en.md` |
| `MurciaNewEntityInvestmentDeduction` | scope | `Murcia_business_investment_deductions` | `src/ccaa/2026/murcia/murcia_business_investment_deductions.catala_en.md` |
| `MurciaOpticalAidDeduction` | scope | `Murcia_education_and_health_expense_deductions` | `src/ccaa/2026/murcia/murcia_education_and_health_expense_deductions.catala_en.md` |
| `MurciaPre2013HousingDeduction` | scope | `Murcia_transitional_housing_deductions` | `src/ccaa/2026/murcia/murcia_transitional_housing_deductions.catala_en.md` |
| `MurciaPrimaryResidenceRentDeduction` | scope | `Murcia_rent_deduction` | `src/ccaa/2026/murcia/murcia_rent_deduction.catala_en.md` |
| `MurciaRareDiseaseDeduction` | scope | `Murcia_education_and_health_expense_deductions` | `src/ccaa/2026/murcia/murcia_education_and_health_expense_deductions.catala_en.md` |
| `MurciaRenewableEnergyInstallationDeduction` | scope | `Murcia_energy_and_electric_vehicle_deductions` | `src/ccaa/2026/murcia/murcia_energy_and_electric_vehicle_deductions.catala_en.md` |
| `MurciaSavingsScale` | scope | `Murcia_scale` | `src/ccaa/2026/murcia/murcia_scale.catala_en.md` |
| `MurciaSchoolMaterialsDeduction` | scope | `Murcia_school_materials_deduction` | `src/ccaa/2026/murcia/murcia_school_materials_deduction.catala_en.md` |
| `MurciaSchoolMaterialsDescendant` | structure | `Murcia_school_materials_deduction` | `src/ccaa/2026/murcia/murcia_school_materials_deduction.catala_en.md` |
| `MurciaSingleParentFamilyDeduction` | scope | `Murcia_single_parent_family_deduction` | `src/ccaa/2026/murcia/murcia_single_parent_family_deduction.catala_en.md` |
| `MurciaSocialEconomyInvestmentDeduction` | scope | `Murcia_business_investment_deductions` | `src/ccaa/2026/murcia/murcia_business_investment_deductions.catala_en.md` |
| `MurciaSportAndHealthyActivitiesDeduction` | scope | `Murcia_sport_veterinary_and_internet_deductions` | `src/ccaa/2026/murcia/murcia_sport_veterinary_and_internet_deductions.catala_en.md` |
| `MurciaTaxLiability` | scope | `Murcia_tax_liability` | `src/ccaa/2026/murcia/murcia_tax_liability.catala_en.md` |
| `MurciaTaxpayerDisabilityDeduction` | scope | `Murcia_birth_and_disability_deductions` | `src/ccaa/2026/murcia/murcia_birth_and_disability_deductions.catala_en.md` |
| `MurciaTransitionalHousingDeduction` | scope | `Murcia_transitional_housing_deductions` | `src/ccaa/2026/murcia/murcia_transitional_housing_deductions.catala_en.md` |
| `MurciaUnpaidFosterCareDeduction` | scope | `Murcia_foster_care_deduction` | `src/ccaa/2026/murcia/murcia_foster_care_deduction.catala_en.md` |
| `MurciaVeterinaryExpensesDeduction` | scope | `Murcia_sport_veterinary_and_internet_deductions` | `src/ccaa/2026/murcia/murcia_sport_veterinary_and_internet_deductions.catala_en.md` |
| `MurciaWaterSavingDeviceDeduction` | scope | `Murcia_water_and_charging_deductions` | `src/ccaa/2026/murcia/murcia_water_and_charging_deductions.catala_en.md` |
| `MurciaWorkingWomanChild` | structure | `Murcia_working_women_deduction` | `src/ccaa/2026/murcia/murcia_working_women_deduction.catala_en.md` |
| `MurciaWorkingWomenDeduction` | scope | `Murcia_working_women_deduction` | `src/ccaa/2026/murcia/murcia_working_women_deduction.catala_en.md` |
| `NavarreAffectedAssets` | scope | `Navarre_business_assets` | `src/ccaa/2026/navarra/navarre_business_assets.catala_en.md` |
| `NavarreAssistedRelativeDeduction` | scope | `Navarre_assisted_relative_deduction` | `src/ccaa/2026/navarra/navarre_assisted_relative_deduction.catala_en.md` |
| `NavarreAttributionRegime` | scope | `Navarre_attribution_regime` | `src/ccaa/2026/navarra/navarre_attribution_regime.catala_en.md` |
| `NavarreBirthAndCareBenefitDeduction` | scope | `Navarre_energy_and_birth_deductions` | `src/ccaa/2026/navarra/navarre_energy_and_birth_deductions.catala_en.md` |
| `NavarreBusinessActivityDeduction` | scope | `Navarre_work_and_activity_deduction` | `src/ccaa/2026/navarra/navarre_work_and_activity_deduction.catala_en.md` |
| `NavarreBusinessIncome` | scope | `Navarre_business_income` | `src/ccaa/2026/navarra/navarre_business_income.catala_en.md` |
| `NavarreBusinessIndividualization` | scope | `Navarre_business_assets` | `src/ccaa/2026/navarra/navarre_business_assets.catala_en.md` |
| `NavarreBusinessNetIncome` | scope | `Navarre_business_estimation` | `src/ccaa/2026/navarra/navarre_business_estimation.catala_en.md` |
| `NavarreCapitalGainValuationCase` | enumeration | `Navarre_capital_gains_specifics` | `src/ccaa/2026/navarra/navarre_capital_gains_specifics.catala_en.md` |
| `NavarreCapitalGains` | scope | `Navarre_capital_gains` | `src/ccaa/2026/navarra/navarre_capital_gains.catala_en.md` |
| `NavarreCapitalGainsSpecificRules` | scope | `Navarre_capital_gains_specifics` | `src/ccaa/2026/navarra/navarre_capital_gains_specifics.catala_en.md` |
| `NavarreCapitalGainsValuation` | scope | `Navarre_capital_gains_valuation` | `src/ccaa/2026/navarra/navarre_capital_gains_valuation.catala_en.md` |
| `NavarreCapitalIncomeGross` | scope | `Navarre_capital_income` | `src/ccaa/2026/navarra/navarre_capital_income.catala_en.md` |
| `NavarreCapitalIncomeNet` | scope | `Navarre_capital_income` | `src/ccaa/2026/navarra/navarre_capital_income.catala_en.md` |
| `NavarreCapitalIndividualization` | scope | `Navarre_income_individualization` | `src/ccaa/2026/navarra/navarre_income_individualization.catala_en.md` |
| `NavarreCappedExemptions` | scope | `Navarre_exempt_income` | `src/ccaa/2026/navarra/navarre_exempt_income.catala_en.md` |
| `NavarreCareContributionsDeduction` | scope | `Navarre_care_deduction` | `src/ccaa/2026/navarra/navarre_care_deduction.catala_en.md` |
| `NavarreChargingPointDeduction` | scope | `Navarre_energy_investment_deductions` | `src/ccaa/2026/navarra/navarre_energy_investment_deductions.catala_en.md` |
| `NavarreCollectiveInvestmentTaxation` | scope | `Navarre_collective_investment_and_image_rights` | `src/ccaa/2026/navarra/navarre_collective_investment_and_image_rights.catala_en.md` |
| `NavarreDeductionBasesCap` | scope | `Navarre_deductions_limits` | `src/ccaa/2026/navarra/navarre_deductions_limits.catala_en.md` |
| `NavarreDeductionsAgainstGrossTax` | scope | `Navarre_deductions_limits` | `src/ccaa/2026/navarra/navarre_deductions_limits.catala_en.md` |
| `NavarreDeemedIncome` | scope | `Navarre_income_estimation` | `src/ccaa/2026/navarra/navarre_income_estimation.catala_en.md` |
| `NavarreDisplacedWorkersRegime` | scope | `Navarre_displaced_workers` | `src/ccaa/2026/navarra/navarre_displaced_workers.catala_en.md` |
| `NavarreDoubleTaxationDeduction` | scope | `Navarre_double_taxation_deduction` | `src/ccaa/2026/navarra/navarre_double_taxation_deduction.catala_en.md` |
| `NavarreElectricVehicleDeduction` | scope | `Navarre_energy_investment_deductions` | `src/ccaa/2026/navarra/navarre_energy_investment_deductions.catala_en.md` |
| `NavarreEmployeeShareholdingDeduction` | scope | `Navarre_employee_shareholding_deduction` | `src/ccaa/2026/navarra/navarre_employee_shareholding_deduction.catala_en.md` |
| `NavarreEmploymentGrossIncome` | scope | `Navarre_employment_gross` | `src/ccaa/2026/navarra/navarre_employment_gross.catala_en.md` |
| `NavarreEmploymentIndividualization` | scope | `Navarre_income_individualization` | `src/ccaa/2026/navarra/navarre_income_individualization.catala_en.md` |
| `NavarreEmploymentNet` | scope | `Navarre_employment_net` | `src/ccaa/2026/navarra/navarre_employment_net.catala_en.md` |
| `NavarreEnergyEfficiencyDeduction` | scope | `Navarre_energy_efficiency_deduction` | `src/ccaa/2026/navarra/navarre_energy_efficiency_deduction.catala_en.md` |
| `NavarreEnergyEfficiencyWorkRelationship` | enumeration | `Navarre_energy_efficiency_deduction` | `src/ccaa/2026/navarra/navarre_energy_efficiency_deduction.catala_en.md` |
| `NavarreExemptIncome` | scope | `Navarre_exempt_income` | `src/ccaa/2026/navarra/navarre_exempt_income.catala_en.md` |
| `NavarreFamilyMinimumDeduction` | scope | `Navarre_personal_and_family_minimum_deduction` | `src/ccaa/2026/navarra/navarre_personal_and_family_minimum_deduction.catala_en.md` |
| `NavarreFamilyUnit` | scope | `Navarre_family_unit` | `src/ccaa/2026/navarra/navarre_family_unit.catala_en.md` |
| `NavarreFamilyUnitType` | enumeration | `Navarre_family_unit` | `src/ccaa/2026/navarra/navarre_family_unit.catala_en.md` |
| `NavarreGeneralScale` | scope | `Navarre_scale` | `src/ccaa/2026/navarra/navarre_scale.catala_en.md` |
| `NavarreGeneralTaxBase` | scope | `Navarre_tax_bases` | `src/ccaa/2026/navarra/navarre_tax_bases.catala_en.md` |
| `NavarreGrossTax` | scope | `Navarre_scale` | `src/ccaa/2026/navarra/navarre_scale.catala_en.md` |
| `NavarreHousingAccessCategory` | enumeration | `Navarre_housing_access_deductions` | `src/ccaa/2026/navarra/navarre_housing_access_deductions.catala_en.md` |
| `NavarreHousingAccessDeductions` | scope | `Navarre_housing_access_deductions` | `src/ccaa/2026/navarra/navarre_housing_access_deductions.catala_en.md` |
| `NavarreHousingLeaseDeduction` | scope | `Navarre_housing_lease_deduction` | `src/ccaa/2026/navarra/navarre_housing_lease_deduction.catala_en.md` |
| `NavarreImageRightsImputation` | scope | `Navarre_collective_investment_and_image_rights` | `src/ccaa/2026/navarra/navarre_collective_investment_and_image_rights.catala_en.md` |
| `NavarreInKindExemptions` | scope | `Navarre_in_kind_employment` | `src/ccaa/2026/navarra/navarre_in_kind_employment.catala_en.md` |
| `NavarreInKindValuation` | scope | `Navarre_in_kind_employment` | `src/ccaa/2026/navarra/navarre_in_kind_employment.catala_en.md` |
| `NavarreIncomeAttribution` | scope | `Navarre_personal_scope` | `src/ccaa/2026/navarra/navarre_personal_scope.catala_en.md` |
| `NavarreIncomeClass` | enumeration | `Navarre_taxable_event` | `src/ccaa/2026/navarra/navarre_taxable_event.catala_en.md` |
| `NavarreIvpeeDeduction` | scope | `Navarre_energy_and_birth_deductions` | `src/ccaa/2026/navarra/navarre_energy_and_birth_deductions.catala_en.md` |
| `NavarreJointFiling` | scope | `Navarre_joint_filing` | `src/ccaa/2026/navarra/navarre_joint_filing.catala_en.md` |
| `NavarreMaritalStatus` | enumeration | `Navarre_family_unit` | `src/ccaa/2026/navarra/navarre_family_unit.catala_en.md` |
| `NavarreMovableCapitalGross` | scope | `Navarre_movable_capital_gross` | `src/ccaa/2026/navarra/navarre_movable_capital_gross.catala_en.md` |
| `NavarreMovableCapitalIncome` | scope | `Navarre_movable_capital_net` | `src/ccaa/2026/navarra/navarre_movable_capital_net.catala_en.md` |
| `NavarrePatrimonialIndividualization` | scope | `Navarre_income_individualization` | `src/ccaa/2026/navarra/navarre_income_individualization.catala_en.md` |
| `NavarrePensionDeductions` | scope | `Navarre_pension_deductions` | `src/ccaa/2026/navarra/navarre_pension_deductions.catala_en.md` |
| `NavarrePersonalMinimumDeduction` | scope | `Navarre_personal_and_family_minimum_deduction` | `src/ccaa/2026/navarra/navarre_personal_and_family_minimum_deduction.catala_en.md` |
| `NavarrePrimaryResidenceInvestmentDeduction` | scope | `Navarre_primary_residence_investment_deduction` | `src/ccaa/2026/navarra/navarre_primary_residence_investment_deduction.catala_en.md` |
| `NavarreRealEstateIncome` | scope | `Navarre_real_estate_income` | `src/ccaa/2026/navarra/navarre_real_estate_income.catala_en.md` |
| `NavarreReinvestmentExemption` | scope | `Navarre_capital_gains_exemptions` | `src/ccaa/2026/navarra/navarre_capital_gains_exemptions.catala_en.md` |
| `NavarreRenewableEnergyDeduction` | scope | `Navarre_energy_investment_deductions` | `src/ccaa/2026/navarra/navarre_energy_investment_deductions.catala_en.md` |
| `NavarreResidenceCheck` | scope | `Navarre_personal_scope` | `src/ccaa/2026/navarra/navarre_personal_scope.catala_en.md` |
| `NavarreResidenceInvestmentCategory` | enumeration | `Navarre_primary_residence_investment_deduction` | `src/ccaa/2026/navarra/navarre_primary_residence_investment_deduction.catala_en.md` |
| `NavarreSavingsScale` | scope | `Navarre_scale` | `src/ccaa/2026/navarra/navarre_scale.catala_en.md` |
| `NavarreSavingsTaxBase` | scope | `Navarre_tax_bases` | `src/ccaa/2026/navarra/navarre_tax_bases.catala_en.md` |
| `NavarreTaxBaseReductions` | scope | `Navarre_taxable_base_reductions` | `src/ccaa/2026/navarra/navarre_taxable_base_reductions.catala_en.md` |
| `NavarreTaxLiability` | scope | `Navarre_tax_liability` | `src/ccaa/2026/navarra/navarre_tax_liability.catala_en.md` |
| `NavarreTaxPeriodAndImputation` | scope | `Navarre_tax_period_and_imputation` | `src/ccaa/2026/navarra/navarre_tax_period_and_imputation.catala_en.md` |
| `NavarreTaxableBases` | scope | `Navarre_taxable_base_reductions` | `src/ccaa/2026/navarra/navarre_taxable_base_reductions.catala_en.md` |
| `NavarreTaxableEvent` | scope | `Navarre_taxable_event` | `src/ccaa/2026/navarra/navarre_taxable_event.catala_en.md` |
| `NavarreTaxpayerStatus` | scope | `Navarre_personal_scope` | `src/ccaa/2026/navarra/navarre_personal_scope.catala_en.md` |
| `NavarreTransparencyImputation` | scope | `Navarre_transparency` | `src/ccaa/2026/navarra/navarre_transparency.catala_en.md` |
| `NavarreUnionAndPartyDeduction` | scope | `Navarre_unions_and_parties_deduction` | `src/ccaa/2026/navarra/navarre_unions_and_parties_deduction.catala_en.md` |
| `NavarreUnjustifiedIncreases` | scope | `Navarre_capital_gains_exemptions` | `src/ccaa/2026/navarra/navarre_capital_gains_exemptions.catala_en.md` |
| `NavarreVehicleCategory` | enumeration | `Navarre_energy_investment_deductions` | `src/ccaa/2026/navarra/navarre_energy_investment_deductions.catala_en.md` |
| `NavarreWorkDeduction` | scope | `Navarre_work_and_activity_deduction` | `src/ccaa/2026/navarra/navarre_work_and_activity_deduction.catala_en.md` |
| `NetCapitalGainsAndLosses` | scope | `Capital_gains_exemptions` | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` |
| `NetCapitalGainsAndLosses2025` | scope | `Capital_gains_exemptions_2025` | `src/lirpf/2025/capital_gains_exemptions_2025.catala_en.md` |
| `NetEmploymentIncome` | scope | `Employment_net` | `src/lirpf/2026/employment_net.catala_en.md` |
| `NetEmploymentIncome2022` | scope | `Employment_net_2022` | `src/lirpf/2022/employment_net_2022.catala_en.md` |
| `NetEmploymentIncome2023` | scope | `Employment_net_2023` | `src/lirpf/2023/employment_net_2023.catala_en.md` |
| `NetEmploymentIncome2024` | scope | `Employment_net_2024` | `src/lirpf/2024/employment_net_2024.catala_en.md` |
| `NetEmploymentIncome2025` | scope | `Employment_net_2025` | `src/lirpf/2025/employment_net_2025.catala_en.md` |
| `NetMovableCapitalIncome` | scope | `Movable_capital_income` | `src/lirpf/2026/movable_capital_income.catala_en.md` |
| `NetMovableCapitalIncome2025` | scope | `Movable_capital_income_2025` | `src/lirpf/2025/movable_capital_income_2025.catala_en.md` |
| `NetRealEstateIncome` | scope | `Real_estate_income` | `src/lirpf/2026/real_estate_income.catala_en.md` |
| `NetRealEstateIncome_2025` | scope | `Real_estate_income_2025` | `src/lirpf/2025/real_estate_income_2025.catala_en.md` |
| `ObjectiveEstimationLimits` | scope | `Business_objective_and_reductions` | `src/lirpf/2026/business_objective_and_reductions.catala_en.md` |
| `Over65AnnuityReinvestment` | scope | `Capital_gains_exemptions` | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` |
| `Over65AnnuityReinvestment2025` | scope | `Capital_gains_exemptions_2025` | `src/lirpf/2025/capital_gains_exemptions_2025.catala_en.md` |
| `Over65PrimaryResidenceExemption` | scope | `Capital_gains_rules` | `src/lirpf/2026/capital_gains_rules.catala_en.md` |
| `Over65PrimaryResidenceExemption2025` | scope | `Capital_gains_rules_2025` | `src/lirpf/2025/capital_gains_rules_2025.catala_en.md` |
| `PensionPlanReductionLimit` | scope | `Tax_base_reductions` | `src/lirpf/2026/tax_base_reductions.catala_en.md` |
| `PensionPlanReductionLimit2025` | scope | `Tax_base_reductions_2025` | `src/lirpf/2025/tax_base_reductions_2025.catala_en.md` |
| `PfEconomicActivityClass` | enumeration | `Pf_farming_forestry_and_objective_withholding` | `src/lirpf/2026/pf_farming_forestry_and_objective_withholding.catala_en.md` |
| `PfEmploymentPaymentInKindOnAccount` | scope | `Pf_payments_in_kind_on_account` | `src/lirpf/2026/pf_payments_in_kind_on_account.catala_en.md` |
| `PfFarmingForestryAndObjectiveWithholding` | scope | `Pf_farming_forestry_and_objective_withholding` | `src/lirpf/2026/pf_farming_forestry_and_objective_withholding.catala_en.md` |
| `PfImageRightsAndOtherIncomeWithholding` | scope | `Pf_other_income_withholding` | `src/lirpf/2026/pf_other_income_withholding.catala_en.md` |
| `PfMovableCapitalPaymentInKindOnAccount` | scope | `Pf_payments_in_kind_on_account` | `src/lirpf/2026/pf_payments_in_kind_on_account.catala_en.md` |
| `PfObjectiveEstimationInstallment` | scope | `Pf_objective_estimation_installment` | `src/lirpf/2026/pf_objective_estimation_installment.catala_en.md` |
| `PfPrizesWithholding` | scope | `Pf_other_income_withholding` | `src/lirpf/2026/pf_other_income_withholding.catala_en.md` |
| `PfProfessionalActivityWithholding` | scope | `Pf_professional_activity_withholding` | `src/lirpf/2026/pf_professional_activity_withholding.catala_en.md` |
| `PfSubscriptionRightsWithholding` | scope | `Pf_other_income_withholding` | `src/lirpf/2026/pf_other_income_withholding.catala_en.md` |
| `PfUrbanLeaseWithholding` | scope | `Pf_urban_lease_withholding` | `src/lirpf/2026/pf_urban_lease_withholding.catala_en.md` |
| `PrimaryResidenceReinvestment` | scope | `Capital_gains_exemptions` | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` |
| `PrimaryResidenceReinvestment2025` | scope | `Capital_gains_exemptions_2025` | `src/lirpf/2025/capital_gains_exemptions_2025.catala_en.md` |
| `PrimaryResidenceTransitionalDeduction` | scope | `State_deductions` | `src/lirpf/2026/state_deductions.catala_en.md` |
| `PrimaryResidenceTransitionalDeduction2025` | scope | `State_deductions_2025` | `src/lirpf/2025/state_deductions_2025.catala_en.md` |
| `ProgressiveScale` | scope | `Fiscal_math` | `src/core/fiscal_math.catala_en.md` |
| `QuarterlyInstallmentsMod130` | scope | `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` |
| `QuarterlyInstallmentsMod1302025` | scope | `Withholdings_2025` | `src/lirpf/2025/withholdings_2025.catala_en.md` |
| `RealEstateDeductibleExpenses` | scope | `Real_estate_income` | `src/lirpf/2026/real_estate_income.catala_en.md` |
| `RealEstateDeductibleExpenses_2025` | scope | `Real_estate_income_2025` | `src/lirpf/2025/real_estate_income_2025.catala_en.md` |
| `RealEstateIncomeAsset` | enumeration | `Real_estate_income` | `src/lirpf/2026/real_estate_income.catala_en.md` |
| `RelatedEntityCapitalIncomeSplit` | scope | `Tax_bases_integration` | `src/lirpf/2026/tax_bases_integration.catala_en.md` |
| `RelatedEntityCapitalIncomeSplit2025` | scope | `Tax_bases_integration_2025` | `src/lirpf/2025/tax_bases_integration_2025.catala_en.md` |
| `ResidenceTerritory` | enumeration | `Fiscal_types` | `src/core/fiscal_types.catala_en.md` |
| `ResidentialLeaseReduction` | scope | `Real_estate_income` | `src/lirpf/2026/real_estate_income.catala_en.md` |
| `ResidentialLeaseReduction_2025` | scope | `Real_estate_income_2025` | `src/lirpf/2025/real_estate_income_2025.catala_en.md` |
| `SavingsMovableCapital` | scope | `Movable_capital_income` | `src/lirpf/2026/movable_capital_income.catala_en.md` |
| `SavingsMovableCapital2025` | scope | `Movable_capital_income_2025` | `src/lirpf/2025/movable_capital_income_2025.catala_en.md` |
| `SavingsTaxBase` | scope | `Tax_bases_integration` | `src/lirpf/2026/tax_bases_integration.catala_en.md` |
| `SavingsTaxBase2025` | scope | `Tax_bases_integration_2025` | `src/lirpf/2025/tax_bases_integration_2025.catala_en.md` |
| `ScaleBracket` | structure | `Fiscal_math` | `src/core/fiscal_math.catala_en.md` |
| `SeveranceExemption` | scope | `Exemptions_and_accrual` | `src/lirpf/2026/exemptions_and_accrual.catala_en.md` |
| `SeveranceExemption2025` | scope | `Exemptions_and_accrual_2025` | `src/lirpf/2025/exemptions_and_accrual_2025.catala_en.md` |
| `SimplifiedDirectExpenses` | scope | `Business_direct_estimation` | `src/lirpf/2026/business_direct_estimation.catala_en.md` |
| `SsContingencyRate` | structure | `Ss_contribution_quota` | `src/lgss/2026/ss_contribution_quota.catala_en.md` |
| `SsContributionBaseExclusion` | enumeration | `Ss_general_regime_contribution_base` | `src/lgss/2026/ss_general_regime_contribution_base.catala_en.md` |
| `SsCorporateAutonomoComputableIncome` | scope | `Ss_autonomo_societario` | `src/lgss/2026/ss_autonomo_societario.catala_en.md` |
| `SsCorporateAutonomoContributionFloor` | scope | `Ss_autonomo_societario` | `src/lgss/2026/ss_autonomo_societario.catala_en.md` |
| `SsCorporateAutonomoControlTest` | scope | `Ss_autonomo_societario` | `src/lgss/2026/ss_autonomo_societario.catala_en.md` |
| `SsDefinitiveBaseStatus` | enumeration | `Ss_autonomo_societario` | `src/lgss/2026/ss_autonomo_societario.catala_en.md` |
| `SsExcludedRemuneration` | structure | `Ss_general_regime_contribution_base` | `src/lgss/2026/ss_general_regime_contribution_base.catala_en.md` |
| `SsGeneralRegimeComputableRemuneration` | scope | `Ss_general_regime_contribution_base` | `src/lgss/2026/ss_general_regime_contribution_base.catala_en.md` |
| `SsGeneralRegimeContributionBase` | scope | `Ss_general_regime_contribution_base` | `src/lgss/2026/ss_general_regime_contribution_base.catala_en.md` |
| `SsGeneralRegimeContributionQuota` | scope | `Ss_contribution_quota` | `src/lgss/2026/ss_contribution_quota.catala_en.md` |
| `SsGeneralRegimeMinimumContributionBase` | scope | `Ss_general_regime_contribution_base` | `src/lgss/2026/ss_general_regime_contribution_base.catala_en.md` |
| `SsGeneralRegimeVacationSettlement` | scope | `Ss_general_regime_contribution_base` | `src/lgss/2026/ss_general_regime_contribution_base.catala_en.md` |
| `SsIncomeEstimationMethod` | enumeration | `Ss_reta_computable_income` | `src/lgss/2026/ss_reta_computable_income.catala_en.md` |
| `SsProfessionalContingenciesRateAdjustment` | scope | `Ss_contribution_quota` | `src/lgss/2026/ss_contribution_quota.catala_en.md` |
| `SsReducedQuotaPeriod` | enumeration | `Ss_reta_reduced_quota` | `src/lgss/2026/ss_reta_reduced_quota.catala_en.md` |
| `SsRetaAnnualRegularisation` | scope | `Ss_reta_annual_regularisation` | `src/lgss/2026/ss_reta_annual_regularisation.catala_en.md` |
| `SsRetaBracket` | structure | `Ss_reta_contribution` | `src/lgss/2026/ss_reta_contribution.catala_en.md` |
| `SsRetaComputableIncome` | scope | `Ss_reta_computable_income` | `src/lgss/2026/ss_reta_computable_income.catala_en.md` |
| `SsRetaContributionBase` | scope | `Ss_reta_contribution` | `src/lgss/2026/ss_reta_contribution.catala_en.md` |
| `SsRetaContributionBracket` | scope | `Ss_reta_contribution` | `src/lgss/2026/ss_reta_contribution.catala_en.md` |
| `SsRetaDefinitiveContributionBase` | scope | `Ss_reta_annual_regularisation` | `src/lgss/2026/ss_reta_annual_regularisation.catala_en.md` |
| `SsRetaGenericExpenseDeduction` | scope | `Ss_reta_computable_income` | `src/lgss/2026/ss_reta_computable_income.catala_en.md` |
| `SsRetaMonthlyAverageIncome` | scope | `Ss_reta_computable_income` | `src/lgss/2026/ss_reta_computable_income.catala_en.md` |
| `SsRetaMonthlyQuota` | scope | `Ss_reta_contribution` | `src/lgss/2026/ss_reta_contribution.catala_en.md` |
| `SsRetaReducedQuota` | scope | `Ss_reta_reduced_quota` | `src/lgss/2026/ss_reta_reduced_quota.catala_en.md` |
| `SsRetaReducedQuotaEligibility` | scope | `Ss_reta_reduced_quota` | `src/lgss/2026/ss_reta_reduced_quota.catala_en.md` |
| `SsSocialSecurityContingency` | enumeration | `Ss_contribution_quota` | `src/lgss/2026/ss_contribution_quota.catala_en.md` |
| `StartupInvestmentDeduction` | scope | `State_deductions` | `src/lirpf/2026/state_deductions.catala_en.md` |
| `StartupInvestmentDeduction2025` | scope | `State_deductions_2025` | `src/lirpf/2025/state_deductions_2025.catala_en.md` |
| `StartupInvestmentWithReinvestmentDeduction2025` | scope | `State_deductions_2025` | `src/lirpf/2025/state_deductions_2025.catala_en.md` |
| `StartupReinvestmentAdjustment2025` | scope | `State_deductions_2025` | `src/lirpf/2025/state_deductions_2025.catala_en.md` |
| `StartupReinvestmentExemption` | scope | `Capital_gains_exemptions` | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` |
| `StartupReinvestmentExemption2025` | scope | `Capital_gains_exemptions_2025` | `src/lirpf/2025/capital_gains_exemptions_2025.catala_en.md` |
| `StateGeneralScale` | scope | `State_gross_tax` | `src/lirpf/2026/state_gross_tax.catala_en.md` |
| `StateGeneralScale2022` | scope | `State_gross_tax_2022` | `src/lirpf/2022/state_gross_tax_2022.catala_en.md` |
| `StateGeneralScale2023` | scope | `State_gross_tax_2023` | `src/lirpf/2023/state_gross_tax_2023.catala_en.md` |
| `StateGeneralScale2024` | scope | `State_gross_tax_2024` | `src/lirpf/2024/state_gross_tax_2024.catala_en.md` |
| `StateGeneralScale2025` | scope | `State_gross_tax_2025` | `src/lirpf/2025/state_gross_tax_2025.catala_en.md` |
| `StateGrossTax` | scope | `State_gross_tax` | `src/lirpf/2026/state_gross_tax.catala_en.md` |
| `StateGrossTax2022` | scope | `State_gross_tax_2022` | `src/lirpf/2022/state_gross_tax_2022.catala_en.md` |
| `StateGrossTax2023` | scope | `State_gross_tax_2023` | `src/lirpf/2023/state_gross_tax_2023.catala_en.md` |
| `StateGrossTax2024` | scope | `State_gross_tax_2024` | `src/lirpf/2024/state_gross_tax_2024.catala_en.md` |
| `StateGrossTax2025` | scope | `State_gross_tax_2025` | `src/lirpf/2025/state_gross_tax_2025.catala_en.md` |
| `StateNetTaxLiability` | scope | `State_deductions` | `src/lirpf/2026/state_deductions.catala_en.md` |
| `StateNetTaxLiability2025` | scope | `State_deductions_2025` | `src/lirpf/2025/state_deductions_2025.catala_en.md` |
| `StateSavingsScale` | scope | `State_gross_tax` | `src/lirpf/2026/state_gross_tax.catala_en.md` |
| `StateSavingsScale2022` | scope | `State_gross_tax_2022` | `src/lirpf/2022/state_gross_tax_2022.catala_en.md` |
| `StateSavingsScale2023` | scope | `State_gross_tax_2023` | `src/lirpf/2023/state_gross_tax_2023.catala_en.md` |
| `StateSavingsScale2024` | scope | `State_gross_tax_2024` | `src/lirpf/2024/state_gross_tax_2024.catala_en.md` |
| `StateSavingsScale2025` | scope | `State_gross_tax_2025` | `src/lirpf/2025/state_gross_tax_2025.catala_en.md` |
| `TaxPeriod` | scope | `Fiscal_types` | `src/core/fiscal_types.catala_en.md` |
| `TaxPeriodPrecondition` | scope | `Fiscal_types` | `src/core/fiscal_types.catala_en.md` |
| `TaxableBases` | scope | `Tax_base_reductions` | `src/lirpf/2026/tax_base_reductions.catala_en.md` |
| `TaxableBases2025` | scope | `Tax_base_reductions_2025` | `src/lirpf/2025/tax_base_reductions_2025.catala_en.md` |
| `TaxpayerPersonalAllowance` | scope | `Minimo_personal` | `src/lirpf/2026/minimo_personal.catala_en.md` |
| `TaxpayerPersonalAllowance2022` | scope | `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` |
| `TaxpayerPersonalAllowance2023` | scope | `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` |
| `TaxpayerPersonalAllowance2024` | scope | `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` |
| `TaxpayerPersonalAllowance2025` | scope | `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` |
| `TemporalImputation` | scope | `Exemptions_and_accrual` | `src/lirpf/2026/exemptions_and_accrual.catala_en.md` |
| `TemporalImputation2025` | scope | `Exemptions_and_accrual_2025` | `src/lirpf/2025/exemptions_and_accrual_2025.catala_en.md` |
| `TotalPersonalAndFamilyAllowance` | scope | `Minimo_personal` | `src/lirpf/2026/minimo_personal.catala_en.md` |
| `TotalPersonalAndFamilyAllowance2022` | scope | `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` |
| `TotalPersonalAndFamilyAllowance2023` | scope | `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` |
| `TotalPersonalAndFamilyAllowance2024` | scope | `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` |
| `TotalPersonalAndFamilyAllowance2025` | scope | `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` |
| `TransferTitle` | enumeration | `Capital_gains_rules` | `src/lirpf/2026/capital_gains_rules.catala_en.md` |
| `TransferTitle2025` | enumeration | `Capital_gains_rules_2025` | `src/lirpf/2025/capital_gains_rules_2025.catala_en.md` |
| `UnjustifiedCapitalGain` | scope | `Capital_gains_exemptions` | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` |
| `UnjustifiedCapitalGain2025` | scope | `Capital_gains_exemptions_2025` | `src/lirpf/2025/capital_gains_exemptions_2025.catala_en.md` |
| `ValenciaAscendantWithDeduction` | structure | `Valencia_disabled_and_ascendants_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_disabled_and_ascendants_deductions.catala_en.md` |
| `ValenciaAscendantsAllowance` | scope | `Valencia_minimum` | `src/ccaa/2026/comunitat_valenciana/valencia_minimum.catala_en.md` |
| `ValenciaAscendantsAllowance2024` | scope | `Valencia_minimum_2024` | `src/ccaa/2024/comunitat_valenciana/valencia_minimum_2024.catala_en.md` |
| `ValenciaAscendantsAllowance2025` | scope | `Valencia_minimum_2025` | `src/ccaa/2025/comunitat_valenciana/valencia_minimum_2025.catala_en.md` |
| `ValenciaAscendantsDeduction` | scope | `Valencia_disabled_and_ascendants_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_disabled_and_ascendants_deductions.catala_en.md` |
| `ValenciaBirthOrAdoptionDeduction` | scope | `Valencia_birth_and_foster_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_birth_and_foster_deductions.catala_en.md` |
| `ValenciaBusinessInvestmentDeduction` | scope | `Valencia_business_investment_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_business_investment_deduction.catala_en.md` |
| `ValenciaChildcareDeduction` | scope | `Valencia_childcare_and_reconciliation_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_childcare_and_reconciliation_deductions.catala_en.md` |
| `ValenciaChildcareExpense` | structure | `Valencia_childcare_and_reconciliation_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_childcare_and_reconciliation_deductions.catala_en.md` |
| `ValenciaCulturalPatronageDonationsDeduction` | scope | `Valencia_cultural_patronage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_patronage_donations.catala_en.md` |
| `ValenciaCulturalVoucherDeduction` | scope | `Valencia_cultural_and_music_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_and_music_deductions.catala_en.md` |
| `ValenciaDeductionsIncomeLimits` | scope | `Valencia_deduction_limits` | `src/ccaa/2026/comunitat_valenciana/valencia_deduction_limits.catala_en.md` |
| `ValenciaDepopulationDescendant` | structure | `Valencia_depopulation_residence_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_depopulation_residence_deduction.catala_en.md` |
| `ValenciaDepopulationResidenceDeduction` | scope | `Valencia_depopulation_residence_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_depopulation_residence_deduction.catala_en.md` |
| `ValenciaDescendantsAllowance` | scope | `Valencia_minimum` | `src/ccaa/2026/comunitat_valenciana/valencia_minimum.catala_en.md` |
| `ValenciaDescendantsAllowance2024` | scope | `Valencia_minimum_2024` | `src/ccaa/2024/comunitat_valenciana/valencia_minimum_2024.catala_en.md` |
| `ValenciaDescendantsAllowance2025` | scope | `Valencia_minimum_2025` | `src/ccaa/2025/comunitat_valenciana/valencia_minimum_2025.catala_en.md` |
| `ValenciaDisabilityAllowance` | scope | `Valencia_minimum` | `src/ccaa/2026/comunitat_valenciana/valencia_minimum.catala_en.md` |
| `ValenciaDisabilityAllowance2024` | scope | `Valencia_minimum_2024` | `src/ccaa/2024/comunitat_valenciana/valencia_minimum_2024.catala_en.md` |
| `ValenciaDisabilityAllowance2025` | scope | `Valencia_minimum_2025` | `src/ccaa/2025/comunitat_valenciana/valencia_minimum_2025.catala_en.md` |
| `ValenciaDisabledChildBirthDeduction` | scope | `Valencia_family_structure_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_family_structure_deductions.catala_en.md` |
| `ValenciaDisabledHomeAcquisitionDeduction` | scope | `Valencia_home_acquisition_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_acquisition_deductions.catala_en.md` |
| `ValenciaDisabledTaxpayerDeduction` | scope | `Valencia_disabled_and_ascendants_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_disabled_and_ascendants_deductions.catala_en.md` |
| `ValenciaDonationsBaseLimit` | scope | `Valencia_cultural_patronage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_patronage_donations.catala_en.md` |
| `ValenciaEcologicalDonationsDeduction` | scope | `Valencia_ecological_and_heritage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_ecological_and_heritage_donations.catala_en.md` |
| `ValenciaElectricVehicleDeduction` | scope | `Valencia_electric_vehicle_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_electric_vehicle_deduction.catala_en.md` |
| `ValenciaEnergyInstallationDeduction` | scope | `Valencia_energy_installation_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_energy_installation_deduction.catala_en.md` |
| `ValenciaFertilityTreatmentDeduction` | scope | `Valencia_fertility_treatment_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_fertility_treatment_deduction.catala_en.md` |
| `ValenciaFosterCareDeduction` | scope | `Valencia_birth_and_foster_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_birth_and_foster_deductions.catala_en.md` |
| `ValenciaFosteredMinor` | structure | `Valencia_birth_and_foster_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_birth_and_foster_deductions.catala_en.md` |
| `ValenciaGeneralScale` | scope | `Valencia_scale` | `src/ccaa/2026/comunitat_valenciana/valencia_scale.catala_en.md` |
| `ValenciaGeneralScale2023` | scope | `Valencia_scale_2023` | `src/ccaa/2023/comunitat_valenciana/valencia_scale_2023.catala_en.md` |
| `ValenciaGeneralScale2024` | scope | `Valencia_scale_2024` | `src/ccaa/2024/comunitat_valenciana/valencia_scale_2024.catala_en.md` |
| `ValenciaGeneralScale2025` | scope | `Valencia_scale_2025` | `src/ccaa/2025/comunitat_valenciana/valencia_scale_2025.catala_en.md` |
| `ValenciaGrossTax` | scope | `Valencia_scale` | `src/ccaa/2026/comunitat_valenciana/valencia_scale.catala_en.md` |
| `ValenciaHealthExpensesDeduction` | scope | `Valencia_health_and_sport_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_health_and_sport_deductions.catala_en.md` |
| `ValenciaHeritageConservationDeduction` | scope | `Valencia_ecological_and_heritage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_ecological_and_heritage_donations.catala_en.md` |
| `ValenciaHeritageDonationsDeduction` | scope | `Valencia_ecological_and_heritage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_ecological_and_heritage_donations.catala_en.md` |
| `ValenciaHomeWorksDeduction` | scope | `Valencia_home_works_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_home_works_deduction.catala_en.md` |
| `ValenciaHouseholdEmployeeDeduction` | scope | `Valencia_household_employee_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_household_employee_deduction.catala_en.md` |
| `ValenciaHousingLoanCostDeduction` | scope | `Valencia_housing_loan_cost_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_housing_loan_cost_deduction.catala_en.md` |
| `ValenciaLargeOrSingleParentFamilyDeduction` | scope | `Valencia_family_structure_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_family_structure_deductions.catala_en.md` |
| `ValenciaMinimumAllocation` | scope | `Valencia_scale` | `src/ccaa/2026/comunitat_valenciana/valencia_scale.catala_en.md` |
| `ValenciaMultipleBirthDeduction` | scope | `Valencia_family_structure_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_family_structure_deductions.catala_en.md` |
| `ValenciaMusicalEducationDeduction` | scope | `Valencia_cultural_and_music_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_and_music_deductions.catala_en.md` |
| `ValenciaPersonalAndFamilyAllowance` | scope | `Valencia_minimum` | `src/ccaa/2026/comunitat_valenciana/valencia_minimum.catala_en.md` |
| `ValenciaPersonalAndFamilyAllowance2024` | scope | `Valencia_minimum_2024` | `src/ccaa/2024/comunitat_valenciana/valencia_minimum_2024.catala_en.md` |
| `ValenciaPersonalAndFamilyAllowance2025` | scope | `Valencia_minimum_2025` | `src/ccaa/2025/comunitat_valenciana/valencia_minimum_2025.catala_en.md` |
| `ValenciaPrimaryResidenceLeaseDeduction` | scope | `Valencia_home_lease_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_lease_deductions.catala_en.md` |
| `ValenciaPublicAidHomeDeduction` | scope | `Valencia_home_acquisition_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_acquisition_deductions.catala_en.md` |
| `ValenciaRentalIncomeDeduction` | scope | `Valencia_rental_income_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_rental_income_deduction.catala_en.md` |
| `ValenciaSavingsScale` | scope | `Valencia_scale` | `src/ccaa/2026/comunitat_valenciana/valencia_scale.catala_en.md` |
| `ValenciaSchoolMaterialsDeduction` | scope | `Valencia_school_materials_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_school_materials_deduction.catala_en.md` |
| `ValenciaSportDeduction` | scope | `Valencia_health_and_sport_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_health_and_sport_deductions.catala_en.md` |
| `ValenciaTaxLiability` | scope | `Valencia_tax_liability` | `src/ccaa/2026/comunitat_valenciana/valencia_tax_liability.catala_en.md` |
| `ValenciaTaxpayerAllowance` | scope | `Valencia_minimum` | `src/ccaa/2026/comunitat_valenciana/valencia_minimum.catala_en.md` |
| `ValenciaTaxpayerAllowance2024` | scope | `Valencia_minimum_2024` | `src/ccaa/2024/comunitat_valenciana/valencia_minimum_2024.catala_en.md` |
| `ValenciaTaxpayerAllowance2025` | scope | `Valencia_minimum_2025` | `src/ccaa/2025/comunitat_valenciana/valencia_minimum_2025.catala_en.md` |
| `ValenciaTaxpayerMinimum2023` | scope | `Valencia_minimum_2023` | `src/ccaa/2023/comunitat_valenciana/valencia_minimum_2023.catala_en.md` |
| `ValenciaValencianLanguageDonationsDeduction` | scope | `Valencia_cultural_patronage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_patronage_donations.catala_en.md` |
| `ValenciaWorkFamilyReconciliationDeduction` | scope | `Valencia_childcare_and_reconciliation_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_childcare_and_reconciliation_deductions.catala_en.md` |
| `ValenciaWorkRelocationLeaseDeduction` | scope | `Valencia_home_lease_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_lease_deductions.catala_en.md` |
| `ValenciaYoungFirstHomeDeduction` | scope | `Valencia_home_acquisition_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_acquisition_deductions.catala_en.md` |
| `WashSaleLossBlock` | scope | `Capital_gains_rules` | `src/lirpf/2026/capital_gains_rules.catala_en.md` |
| `WashSaleLossBlock2025` | scope | `Capital_gains_rules_2025` | `src/lirpf/2025/capital_gains_rules_2025.catala_en.md` |
| `WithholdingExclusionLimit` | scope | `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` |
| `WithholdingExclusionLimit2025` | scope | `Withholdings_2025` | `src/lirpf/2025/withholdings_2025.catala_en.md` |
| `WithholdingExclusionSituation` | enumeration | `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` |
| `WithholdingExclusionSituation2025` | enumeration | `Withholdings_2025` | `src/lirpf/2025/withholdings_2025.catala_en.md` |
| `WithholdingIncomeClass` | enumeration | `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` |
| `WithholdingIncomeClass2025` | enumeration | `Withholdings_2025` | `src/lirpf/2025/withholdings_2025.catala_en.md` |
