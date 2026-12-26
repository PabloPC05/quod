> Using Navarre_displaced_workers

# Tests de frontera — W2-NA-24

Las fronteras se contrastan en los propios umbrales porcentuales declarados en la ley. Se incluyen entradas monetarias negativas y los campos divisor declarados en la spec a cero.

```catala
#[test]
declaration scope Test_W2NA24_Coder_01_Limite_15_por_ciento:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime
scope Test_W2NA24_Coder_01_Limite_15_por_ciento:
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.spouse_displacement_timing_qualifies equals true
  definition result.years_since_residence_change equals 5
  definition result.years_of_prior_residence_in_spain equals 4
  definition result.works_effectively_in_spain equals true
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals true
  definition result.foreign_work_compensation equals $15.00
  definition result.total_employment_compensation equals $100.00
  definition result.assumes_functions_in_group_entity_abroad equals false
  definition result.spouse_years_of_prior_residence_in_spain equals 4
  definition result.spouse_total_regime_taxable_bases equals $90.00
  definition result.taxpayer_total_regime_taxable_bases equals $100.00
  assertion result.displaced_worker_regime_applies = true
  assertion result.spouse_regime_applies = true
```

```catala
#[test]
declaration scope Test_W2NA24_Coder_02_Limite_30_por_ciento:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime
scope Test_W2NA24_Coder_02_Limite_30_por_ciento:
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.spouse_displacement_timing_qualifies equals true
  definition result.years_since_residence_change equals 5
  definition result.years_of_prior_residence_in_spain equals 4
  definition result.works_effectively_in_spain equals true
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals true
  definition result.foreign_work_compensation equals $30.00
  definition result.total_employment_compensation equals $100.00
  definition result.assumes_functions_in_group_entity_abroad equals true
  definition result.spouse_years_of_prior_residence_in_spain equals 6
  definition result.spouse_total_regime_taxable_bases equals -$1.00
  definition result.taxpayer_total_regime_taxable_bases equals $100.00
  assertion result.displaced_worker_regime_applies = true
  assertion result.spouse_regime_applies = false
```

```catala
#[test]
declaration scope Test_W2NA24_Coder_03_Zero_divisor_y_dinero_negativo:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime
scope Test_W2NA24_Coder_03_Zero_divisor_y_dinero_negativo:
  definition result.taxpayer_total_regime_taxable_bases equals $0.00
  definition result.spouse_years_of_prior_residence_in_spain equals 0
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.spouse_displacement_timing_qualifies equals true
  definition result.years_since_residence_change equals 6
  definition result.years_of_prior_residence_in_spain equals 0
  definition result.works_effectively_in_spain equals true
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals true
  definition result.foreign_work_compensation equals -$1.00
  definition result.total_employment_compensation equals $0.00
  definition result.assumes_functions_in_group_entity_abroad equals false
  definition result.spouse_total_regime_taxable_bases equals -$1.00
  assertion result.displaced_worker_regime_applies = false
  assertion result.spouse_regime_applies = false
```

```catala
#[test]
declaration scope Test_W2NA24_Establishment_Permanent_Residence_Navarra:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime
scope Test_W2NA24_Establishment_Permanent_Residence_Navarra:
  definition result.spouse_displacement_timing_qualifies equals false
  definition result.spouse_years_of_prior_residence_in_spain equals 0
  definition result.spouse_total_regime_taxable_bases equals $0.00
  definition result.taxpayer_total_regime_taxable_bases equals $0.00
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.years_since_residence_change equals 1
  definition result.years_of_prior_residence_in_spain equals 0
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.works_effectively_in_spain equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals true
  definition result.foreign_work_compensation equals $0.00
  definition result.total_employment_compensation equals $100.00
  definition result.assumes_functions_in_group_entity_abroad equals false
  assertion result.displaced_worker_regime_applies = true
```
