> Using Isd_cataluna_inheritance_farm

# W8-CT-14 · Pruebas de CataloniaIsdInheritanceFarm

```catala
#[test]
declaration scope Test_W8CT14_Coder_AmountZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_AmountZero:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_AmountBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_AmountBelow:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_AmountAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_AmountAt:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_AmountAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_AmountAbove:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.01
  assertion result.farm_reduction_exact = 0.0099
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_VersionZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_VersionZero:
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
  definition result.accrual_date equals |2026-01-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = false

#[test]
declaration scope Test_W8CT14_Coder_VersionBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_VersionBelow:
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
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = false

#[test]
declaration scope Test_W8CT14_Coder_VersionAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_VersionAt:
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
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_VersionAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_VersionAbove:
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
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_AgeZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_AgeZero:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_AgeBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_AgeBelow:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_AgeAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_AgeAt:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_AgeAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_AgeAbove:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $95.00
  assertion result.farm_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_TrainingZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_TrainingZero:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $95.00
  assertion result.farm_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_TrainingBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_TrainingBelow:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $95.00
  assertion result.farm_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_TrainingAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_TrainingAt:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_TrainingAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_TrainingAbove:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_FarmIncomeShareZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_FarmIncomeShareZero:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_FarmIncomeShareBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_FarmIncomeShareBelow:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_FarmIncomeShareAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_FarmIncomeShareAt:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_FarmIncomeShareAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_FarmIncomeShareAbove:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WorkUnitsZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WorkUnitsZero:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WorkUnitsBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WorkUnitsBelow:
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
  definition result.work_units equals 0.4999
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WorkUnitsAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WorkUnitsAt:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WorkUnitsAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WorkUnitsAbove:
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
  definition result.work_units equals 0.5001
  definition result.status_preserved equals true
  definition result.retention_met equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_DirectIncomeShareZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_DirectIncomeShareZero:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_DirectIncomeShareBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_DirectIncomeShareBelow:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_DirectIncomeShareAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_DirectIncomeShareAt:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_DirectIncomeShareAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_DirectIncomeShareAbove:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_ProfessionalCapitalShareZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_ProfessionalCapitalShareZero:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_ProfessionalCapitalShareBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_ProfessionalCapitalShareBelow:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_ProfessionalCapitalShareAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_ProfessionalCapitalShareAt:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_ProfessionalCapitalShareAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_ProfessionalCapitalShareAbove:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WithoutFarmManager:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WithoutFarmManager:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $95.00
  assertion result.farm_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WithoutTrainingInTime:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WithoutTrainingInTime:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $95.00
  assertion result.farm_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WithoutProfessionalHolder:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WithoutProfessionalHolder:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals false
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WithoutFarmerInTime:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WithoutFarmerInTime:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WithoutStatusPreserved:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WithoutStatusPreserved:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WithoutRetentionMet:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WithoutRetentionMet:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WithoutFarmRetentionOrSubstitution:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WithoutFarmRetentionOrSubstitution:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WithoutExclusiveFarmPurpose:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WithoutExclusiveFarmPurpose:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_WithoutAcquirerInProfessionalGroup:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_WithoutAcquirerInProfessionalGroup:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_Incompatible:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_Incompatible:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_IndividualZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_IndividualZero:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_IndividualBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_IndividualBelow:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_IndividualAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_IndividualAt:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $59.40
  assertion result.farm_reduction_exact = 59.4
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_IndividualAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_IndividualAbove:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $59.40
  assertion result.farm_reduction_exact = 59.4
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_FamilyZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_FamilyZero:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_FamilyBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_FamilyBelow:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_FamilyAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_FamilyAt:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $59.40
  assertion result.farm_reduction_exact = 59.4
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_FamilyAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_FamilyAbove:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $59.40
  assertion result.farm_reduction_exact = 59.4
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_EquityZero:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_EquityZero:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_EquityBelow:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_EquityBelow:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_EquityAt:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_EquityAt:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_EquityAbove:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_EquityAbove:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_SharesAdult:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_SharesAdult:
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $57.00
  assertion result.farm_reduction_exact = 57.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT14_Coder_SharesSingleRounding:
  output result scope Isd_cataluna_inheritance_farm.CataloniaIsdInheritanceFarm

scope Test_W8CT14_Coder_SharesSingleRounding:
  definition result.farm_value equals $0.01
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $30.00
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
  definition result.accrual_date equals |2026-12-31|
  definition result.professional_holder equals true
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.00495
  assertion result.version_applicable = true
```
