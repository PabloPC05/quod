> Using Alava_employment_net

# W2-VI-03 · Gastos, movilidad, bonificación y rendimiento neto · Coder

```catala
#[test]
declaration scope Test_VI03_difference__0_01:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_difference__0_01:
  definition result.gross_employment_income equals (-$0.01)
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $0.00
  assertion result.net_employment_income = (-$0.01)
```

```catala
#[test]
declaration scope Test_VI03_difference_0:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_difference_0:
  definition result.gross_employment_income equals $0.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $0.00
  assertion result.net_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI03_difference_0_01:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_difference_0_01:
  definition result.gross_employment_income equals $0.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $0.01
  assertion result.net_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI03_difference_14799_99:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_difference_14799_99:
  definition result.gross_employment_income equals $14,799.99
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $8,000.00
  assertion result.net_employment_income = $6,799.99
```

```catala
#[test]
declaration scope Test_VI03_difference_14800:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_difference_14800:
  definition result.gross_employment_income equals $14,800.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $8,000.00
  assertion result.net_employment_income = $6,800.00
```

```catala
#[test]
declaration scope Test_VI03_difference_14800_01:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_difference_14800_01:
  definition result.gross_employment_income equals $14,800.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $7,999.99
  assertion result.net_employment_income = $6,800.02
```

```catala
#[test]
declaration scope Test_VI03_difference_22999_99:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_difference_22999_99:
  definition result.gross_employment_income equals $22,999.99
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $2,999.65
  assertion result.net_employment_income = $20,000.34
```

```catala
#[test]
declaration scope Test_VI03_difference_23000:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_difference_23000:
  definition result.gross_employment_income equals $23,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $2,999.64
  assertion result.net_employment_income = $20,000.36
```

```catala
#[test]
declaration scope Test_VI03_difference_23000_01:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_difference_23000_01:
  definition result.gross_employment_income equals $23,000.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $20,000.01
```

```catala
#[test]
declaration scope Test_VI03_other_0:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_other_0:
  definition result.gross_employment_income equals $12,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $8,000.00
  assertion result.net_employment_income = $4,000.00
```

```catala
#[test]
declaration scope Test_VI03_other_7499_99:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_other_7499_99:
  definition result.gross_employment_income equals $12,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $7,499.99
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $8,000.00
  assertion result.net_employment_income = $4,000.00
```

```catala
#[test]
declaration scope Test_VI03_other_7500:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_other_7500:
  definition result.gross_employment_income equals $12,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $7,500.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $8,000.00
  assertion result.net_employment_income = $4,000.00
```

```catala
#[test]
declaration scope Test_VI03_other_7500_01:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_other_7500_01:
  definition result.gross_employment_income equals $12,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $7,500.01
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $9,000.00
```

```catala
#[test]
declaration scope Test_VI03_age_0:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_age_0:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $3,000.00
  assertion result.deductible_employment_expenses = $3,000.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_age_35:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_age_35:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $3,000.00
  assertion result.deductible_employment_expenses = $3,000.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_age_36:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_age_36:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 36
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $2,000.00
  assertion result.deductible_employment_expenses = $2,000.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $25,000.00
```

```catala
#[test]
declaration scope Test_VI03_age_37:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_age_37:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 37
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $2,000.00
  assertion result.deductible_employment_expenses = $2,000.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $25,000.00
```

```catala
#[test]
declaration scope Test_VI03_level_0:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_level_0:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```

```catala
#[test]
declaration scope Test_VI03_level_1:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_level_1:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $3,000.00
  assertion result.deductible_employment_expenses = $3,000.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_level_2:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_level_2:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 2
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $3,000.00
  assertion result.deductible_employment_expenses = $3,000.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_2022_12_31:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_2022_12_31:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2022-12-31|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```

```catala
#[test]
declaration scope Test_VI03_2023_01_01:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_2023_01_01:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2023-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $3,000.00
  assertion result.deductible_employment_expenses = $3,000.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_2023_01_02:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_2023_01_02:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2023-01-02|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $3,000.00
  assertion result.deductible_employment_expenses = $3,000.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_2026_12_30:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_2026_12_30:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-12-30|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $3,000.00
  assertion result.deductible_employment_expenses = $3,000.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_2026_12_31:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_2026_12_31:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-12-31|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $3,000.00
  assertion result.deductible_employment_expenses = $3,000.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_2027_01_01:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_2027_01_01:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2027-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```

```catala
#[test]
declaration scope Test_VI03_absent:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_absent:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```

```catala
#[test]
declaration scope Test_VI03_incompatible:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_incompatible:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals true
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```

```catala
#[test]
declaration scope Test_VI03_missing_three_years_outside_basque_country:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_missing_three_years_outside_basque_country:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```

```catala
#[test]
declaration scope Test_VI03_missing_three_year_residence_requirement_met:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_missing_three_year_residence_requirement_met:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```

```catala
#[test]
declaration scope Test_VI03_missing_qualifying_job_change_in_time:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_missing_qualifying_job_change_in_time:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals true
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```

```catala
#[test]
declaration scope Test_VI03_missing_work_related_to_qualification:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_missing_work_related_to_qualification:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Present content |2026-01-01|
  definition result.taxpayer_age equals 35
  definition result.three_years_outside_basque_country equals true
  definition result.three_year_residence_requirement_met equals true
  definition result.qualifying_job_change_in_time equals true
  definition result.qualification_level equals 1
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```

```catala
#[test]
declaration scope Test_VI03_active_0_0:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_active_0_0:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_active_0_3299_0_25:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_active_0_3299_0_25:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.3299
  definition result.mobility_limitation_percentage equals 0.2500
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_active_0_33_0:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_active_0_33_0:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.3300
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $6,000.00
  assertion result.net_employment_income = $21,000.00
```

```catala
#[test]
declaration scope Test_VI03_active_0_3301_0:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_active_0_3301_0:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.3301
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $6,000.00
  assertion result.net_employment_income = $21,000.00
```

```catala
#[test]
declaration scope Test_VI03_active_0_6499_0:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_active_0_6499_0:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.6499
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $6,000.00
  assertion result.net_employment_income = $21,000.00
```

```catala
#[test]
declaration scope Test_VI03_active_0_65_0:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_active_0_65_0:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.6500
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $10,500.00
  assertion result.net_employment_income = $16,500.00
```

```catala
#[test]
declaration scope Test_VI03_active_0_6501_0:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_active_0_6501_0:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.6501
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $10,500.00
  assertion result.net_employment_income = $16,500.00
```

```catala
#[test]
declaration scope Test_VI03_active_0_33_0_2499:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_active_0_33_0_2499:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.3300
  definition result.mobility_limitation_percentage equals 0.2499
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $6,000.00
  assertion result.net_employment_income = $21,000.00
```

```catala
#[test]
declaration scope Test_VI03_active_0_33_0_25:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_active_0_33_0_25:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.3300
  definition result.mobility_limitation_percentage equals 0.2500
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $10,500.00
  assertion result.net_employment_income = $16,500.00
```

```catala
#[test]
declaration scope Test_VI03_active_0_33_0_2501:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_active_0_33_0_2501:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.3300
  definition result.mobility_limitation_percentage equals 0.2501
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $10,500.00
  assertion result.net_employment_income = $16,500.00
```

```catala
#[test]
declaration scope Test_VI03_inactive:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_inactive:
  definition result.gross_employment_income equals $27,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.8000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,000.00
```

```catala
#[test]
declaration scope Test_VI03_single_rounding:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_single_rounding:
  definition result.gross_employment_income equals $16,800.01
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.4000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $13,560.79
  assertion result.net_employment_income = $3,239.22
```

```catala
#[test]
declaration scope Test_VI03_limited_bonus:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_limited_bonus:
  definition result.gross_employment_income equals $12,000.00
  definition result.social_security_contributions equals $0.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals true
  definition result.disability_percentage equals 0.6500
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $12,000.00
  assertion result.net_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI03_deficit:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_deficit:
  definition result.gross_employment_income equals $400.00
  definition result.social_security_contributions equals $500.00
  definition result.mandatory_political_organization_contributions equals $0.00
  definition result.public_office_income equals $0.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $500.00
  assertion result.employment_bonus = $0.00
  assertion result.net_employment_income = (-$100.00)
```

```catala
#[test]
declaration scope Test_VI03_office_True_True:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_office_True_True:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals (-$10.00)
  definition result.mandatory_political_organization_contributions equals $3,000.00
  definition result.public_office_income equals $10,000.00
  definition result.public_office_is_main_income_source equals true
  definition result.included_in_information_return equals true
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $2,500.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $24,500.00
```

```catala
#[test]
declaration scope Test_VI03_office_False_True:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_office_False_True:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals (-$10.00)
  definition result.mandatory_political_organization_contributions equals $3,000.00
  definition result.public_office_income equals $10,000.00
  definition result.public_office_is_main_income_source equals false
  definition result.included_in_information_return equals true
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```

```catala
#[test]
declaration scope Test_VI03_office_True_False:
  output result scope Alava_employment_net.AlavaEmploymentNetIncome

scope Test_VI03_office_True_False:
  definition result.gross_employment_income equals $30,000.00
  definition result.social_security_contributions equals (-$10.00)
  definition result.mandatory_political_organization_contributions equals $3,000.00
  definition result.public_office_income equals $10,000.00
  definition result.public_office_is_main_income_source equals true
  definition result.included_in_information_return equals false
  definition result.relocation_date equals Absent
  definition result.taxpayer_age equals 0
  definition result.three_years_outside_basque_country equals false
  definition result.three_year_residence_requirement_met equals false
  definition result.qualifying_job_change_in_time equals false
  definition result.qualification_level equals 0
  definition result.work_related_to_qualification equals false
  definition result.displaced_worker_regime equals false
  definition result.non_employment_income_in_tax_base equals $0.00
  definition result.active_worker equals false
  definition result.disability_percentage equals 0.0000
  definition result.mobility_limitation_percentage equals 0.0000
  assertion result.mobility_expense = $0.00
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_bonus = $3,000.00
  assertion result.net_employment_income = $27,000.00
```
