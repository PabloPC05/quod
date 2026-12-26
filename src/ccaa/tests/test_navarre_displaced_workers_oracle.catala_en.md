> Using Navarre_displaced_workers

## `NavarreDisplacedWorkersRegime` — artículo 52 ter

```catala
#[test]
declaration scope Test_W2NA24_Navarre_Displaced_Worker_Eligible:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime

scope Test_W2NA24_Navarre_Displaced_Worker_Eligible:
  definition result.spouse_years_of_prior_residence_in_spain equals 0
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.spouse_displacement_timing_qualifies equals true
  definition result.years_since_residence_change equals 0
  definition result.years_of_prior_residence_in_spain equals 0
  definition result.works_effectively_in_spain equals true
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals true
  definition result.foreign_work_compensation equals $15.00
  definition result.total_employment_compensation equals $100.00
  definition result.assumes_functions_in_group_entity_abroad equals false
  definition result.spouse_total_regime_taxable_bases equals $10.00
  definition result.taxpayer_total_regime_taxable_bases equals $20.00
  assertion result.displaced_worker_regime_applies = true
  assertion result.spouse_regime_applies = true

#[test]
declaration scope Test_W2NA24_Navarre_Displaced_Worker_Foreign_Work_At_Fifteen_Percent:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime

scope Test_W2NA24_Navarre_Displaced_Worker_Foreign_Work_At_Fifteen_Percent:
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
  definition result.spouse_total_regime_taxable_bases equals $9.00
  definition result.taxpayer_total_regime_taxable_bases equals $10.00
  assertion result.displaced_worker_regime_applies = true
  assertion result.spouse_regime_applies = true

#[test]
declaration scope Test_W2NA24_Navarre_Five_Years_Prior_Residence:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime

scope Test_W2NA24_Navarre_Five_Years_Prior_Residence:
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.spouse_displacement_timing_qualifies equals true
  definition result.years_since_residence_change equals 1
  definition result.years_of_prior_residence_in_spain equals 5
  definition result.works_effectively_in_spain equals true
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals true
  definition result.foreign_work_compensation equals $0.00
  definition result.total_employment_compensation equals $100.00
  definition result.assumes_functions_in_group_entity_abroad equals false
  definition result.spouse_years_of_prior_residence_in_spain equals 5
  definition result.spouse_total_regime_taxable_bases equals $1.00
  definition result.taxpayer_total_regime_taxable_bases equals $2.00
  assertion result.displaced_worker_regime_applies = false
  assertion result.spouse_regime_applies = false

#[test]
declaration scope Test_W2NA24_Navarre_Displacement_Within_Ten_Years:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime

scope Test_W2NA24_Navarre_Displacement_Within_Ten_Years:
  definition result.spouse_years_of_prior_residence_in_spain equals 0
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.spouse_displacement_timing_qualifies equals true
  definition result.years_since_residence_change equals 2
  definition result.years_of_prior_residence_in_spain equals 0
  definition result.works_effectively_in_spain equals true
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals false
  definition result.foreign_work_compensation equals $0.00
  definition result.total_employment_compensation equals $100.00
  definition result.assumes_functions_in_group_entity_abroad equals false
  definition result.spouse_total_regime_taxable_bases equals $1.00
  definition result.taxpayer_total_regime_taxable_bases equals $2.00
  assertion result.displaced_worker_regime_applies = false
  assertion result.spouse_regime_applies = false

#[test]
declaration scope Test_W2NA24_Navarre_Displaced_Worker_Group_At_Thirty_Percent:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime

scope Test_W2NA24_Navarre_Displaced_Worker_Group_At_Thirty_Percent:
  definition result.spouse_total_regime_taxable_bases equals $0.00
  definition result.spouse_years_of_prior_residence_in_spain equals 0
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.spouse_displacement_timing_qualifies equals true
  definition result.years_since_residence_change equals 2
  definition result.years_of_prior_residence_in_spain equals 0
  definition result.works_effectively_in_spain equals true
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals true
  definition result.foreign_work_compensation equals $30.00
  definition result.total_employment_compensation equals $100.00
  definition result.assumes_functions_in_group_entity_abroad equals true
  definition result.taxpayer_total_regime_taxable_bases equals $1.00
  assertion result.displaced_worker_regime_applies = true
  assertion result.spouse_regime_applies = true

#[test]
declaration scope Test_W2NA24_Navarre_Displaced_Worker_Zero_Compensation:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime

scope Test_W2NA24_Navarre_Displaced_Worker_Zero_Compensation:
  definition result.spouse_total_regime_taxable_bases equals $0.00
  definition result.taxpayer_total_regime_taxable_bases equals $0.00
  definition result.spouse_years_of_prior_residence_in_spain equals 0
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.spouse_displacement_timing_qualifies equals true
  definition result.years_since_residence_change equals 1
  definition result.years_of_prior_residence_in_spain equals 0
  definition result.works_effectively_in_spain equals true
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals true
  definition result.foreign_work_compensation equals $0.00
  definition result.total_employment_compensation equals $0.00
  definition result.assumes_functions_in_group_entity_abroad equals false
  assertion result.displaced_worker_regime_applies = true
  assertion result.spouse_regime_applies = false

#[test]
declaration scope Test_W2NA24_Navarre_Displaced_Worker_Negative_Foreign_Compensation:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime

scope Test_W2NA24_Navarre_Displaced_Worker_Negative_Foreign_Compensation:
  definition result.taxpayer_total_regime_taxable_bases equals $0.00
  definition result.spouse_years_of_prior_residence_in_spain equals 0
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.spouse_displacement_timing_qualifies equals true
  definition result.years_since_residence_change equals 3
  definition result.years_of_prior_residence_in_spain equals 0
  definition result.works_effectively_in_spain equals true
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals true
  definition result.foreign_work_compensation equals -$1.00
  definition result.total_employment_compensation equals $100.00
  definition result.assumes_functions_in_group_entity_abroad equals false
  definition result.spouse_total_regime_taxable_bases equals -$1.00
  assertion result.displaced_worker_regime_applies = true
  assertion result.spouse_regime_applies = true

#[test]
declaration scope Test_W2NA24_Navarre_Displaced_Worker_Exceeds_Foreign_Limit:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime

scope Test_W2NA24_Navarre_Displaced_Worker_Exceeds_Foreign_Limit:
  definition result.spouse_years_of_prior_residence_in_spain equals 0
  definition result.work_is_specially_qualified equals true
  definition result.qualifying_employment_contract_or_displacement_letter equals true
  definition result.work_benefits_spanish_employer_or_permanent_establishment equals true
  definition result.employment_income_is_taxable_under_nonresident_income_tax equals true
  definition result.spouse_displacement_timing_qualifies equals true
  definition result.years_since_residence_change equals 1
  definition result.years_of_prior_residence_in_spain equals 0
  definition result.works_effectively_in_spain equals true
  definition result.taxpayer_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.spouse_acquires_navarra_tax_residence_due_to_displacement equals true
  definition result.prior_employer_displacement_condition_is_satisfied equals true
  definition result.foreign_work_compensation equals $15.01
  definition result.total_employment_compensation equals $100.00
  definition result.assumes_functions_in_group_entity_abroad equals false
  definition result.spouse_total_regime_taxable_bases equals $1.00
  definition result.taxpayer_total_regime_taxable_bases equals $1.00
  assertion result.displaced_worker_regime_applies = false
  assertion result.spouse_regime_applies = false
```

```catala
#[test]
declaration scope Test_W2NA24_Establishment_Permanent_Residence_Navarra_Oracle:
  output result scope Navarre_displaced_workers.NavarreDisplacedWorkersRegime
scope Test_W2NA24_Establishment_Permanent_Residence_Navarra_Oracle:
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
