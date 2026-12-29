> Using Isd_cataluna_inheritance_farm

# W8-CT-14 · activos agrarios

Desde el 23 de mayo de 2026 los arts. 631-22 a 631-24 exigen mayoría profesional estricta en la sociedad. Los mínimos de renta, trabajo, formación y participación admiten igualdad. Los plazos de dos y cinco años y la composición familiar se reciben acreditados.

```catala
#[test]
declaration scope Test_W8CT14_PreviousVersion_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_PreviousVersion_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-22|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.version_applicable = false)
```

```catala
#[test]
declaration scope Test_W8CT14_FirstDay_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_FirstDay_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_DayAfter_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_DayAfter_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-24|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_Negative_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Negative_Oracle:
  definition result.farm_value equals -$0.01
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_Zero_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Zero_Oracle:
  definition result.farm_value equals $0.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_Cent_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Cent_Oracle:
  definition result.farm_value equals $0.01
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.01)
  assertion (result.farm_reduction_exact = 0.0099)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_InfantWithoutQualification_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_InfantWithoutQualification_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 0
  definition result.farm_manager equals false
  definition result.training_hours equals 0
  definition result.training_in_time equals true
  definition result.farmer_in_time equals false
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals false
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_Age39_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Age39_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 39
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_Age40_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Age40_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_Age41_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Age41_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 41
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $95.00)
  assertion (result.farm_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_Hours0_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Hours0_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 0
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $95.00)
  assertion (result.farm_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_Hours149_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Hours149_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 149
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $95.00)
  assertion (result.farm_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_Hours150_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Hours150_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_Hours151_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Hours151_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 151
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_NoManagement_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_NoManagement_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals false
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $95.00)
  assertion (result.farm_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_LateTraining_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_LateTraining_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals false
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $95.00)
  assertion (result.farm_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_LateQualification_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_LateQualification_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals false
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_NoHolder_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_NoHolder_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals false
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_LostProfessionalStatus_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_LostProfessionalStatus_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals false
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_NoReplacement_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_NoReplacement_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_RetentionBreach_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_RetentionBreach_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals false
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_BusinessElection_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_BusinessElection_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals true
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_ZeroIncome_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_ZeroIncome_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.0
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_BelowIncome_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_BelowIncome_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.4999
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AtIncome_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AtIncome_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AboveIncome_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AboveIncome_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5001
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_ZeroDirect_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_ZeroDirect_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.0
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_BelowDirect_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_BelowDirect_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.2499
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AtDirect_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AtDirect_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AboveDirect_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AboveDirect_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.2501
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_ZeroWork_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_ZeroWork_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.0
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_BelowWork_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_BelowWork_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.49
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AtWork_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AtWork_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AboveWork_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AboveWork_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.51
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_ZeroProfessionalCapital_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_ZeroProfessionalCapital_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.0
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_BelowProfessionalCapital_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_BelowProfessionalCapital_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.4999
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AtProfessionalCapital_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AtProfessionalCapital_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AboveProfessionalCapital_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AboveProfessionalCapital_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_MixedPurpose_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_MixedPurpose_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals false
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AcquirerOutsideGroup_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AcquirerOutsideGroup_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals false
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_ZeroIndividual_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_ZeroIndividual_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_BelowIndividual_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_BelowIndividual_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AtIndividual_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AtIndividual_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $59.40)
  assertion (result.farm_reduction_exact = 59.4)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AboveIndividual_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AboveIndividual_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $59.40)
  assertion (result.farm_reduction_exact = 59.4)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_ZeroFamily_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_ZeroFamily_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_BelowFamily_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_BelowFamily_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.1999
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AtFamily_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AtFamily_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $59.40)
  assertion (result.farm_reduction_exact = 59.4)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_AboveFamily_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_AboveFamily_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2001
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $59.40)
  assertion (result.farm_reduction_exact = 59.4)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_OrdinaryShares_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_OrdinaryShares_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 41
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $57.00)
  assertion (result.farm_reduction_exact = 57.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_ZeroEquity_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_ZeroEquity_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $0.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_NegativeEquity_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_NegativeEquity_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals -$0.01
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_CentEquity_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_CentEquity_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $0.01
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $99.00)
  assertion (result.farm_reduction_exact = 99.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_NoNetAssets_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_NoNetAssets_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $80.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_SingleRounding_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_SingleRounding_Oracle:
  definition result.farm_value equals $0.01
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $70.50
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0049995)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_SharesBreach_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_SharesBreach_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals false
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT14_SharesElection_Oracle:
  result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_SharesElection_Oracle:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals true
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```
