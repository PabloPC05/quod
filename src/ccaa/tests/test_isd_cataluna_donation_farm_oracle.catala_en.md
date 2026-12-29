> Using Isd_cataluna_donation_farm

# W8-CT-32 · ISD 2026 · Cataluña · Donaciones · activos agrarios · Oracle

La acreditación en dos años y el mantenimiento quinquenal se aportan como hechos. La edad y la formación determinan el 99 % frente al 95 %. En participaciones se toma la fracción (800 − 200) / 1.000 y, sin fecha de muerte, queda pendiente el plazo del art. 632-29.2. La regularización en un mes es posterior al cálculo.

```catala

#[test]
declaration scope Test_W8CT32_earlier_version_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_earlier_version_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-22|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.version_applicable = false)

#[test]
declaration scope Test_W8CT32_next_day_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_next_day_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-24|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)
  assertion (result.retention_pending = false)

#[test]
declaration scope Test_W8CT32_month_end_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_month_end_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)
  assertion (result.retention_pending = false)

#[test]
declaration scope Test_W8CT32_farm_value_0_below_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_farm_value_0_below_Oracle:
  definition result.farm_value equals -$0.01
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_farm_value_0_at_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_farm_value_0_at_Oracle:
  definition result.farm_value equals $0.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_farm_value_0_above_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_farm_value_0_above_Oracle:
  definition result.farm_value equals $0.01
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.01)
  assertion (result.farm_reduction_exact = 0.0099)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_completed_age_zero_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_completed_age_zero_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 0
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_completed_age_below_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_completed_age_below_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 39
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_completed_age_at_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_completed_age_at_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_completed_age_above_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_completed_age_above_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 41
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $950.00)
  assertion (result.farm_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_training_hours_zero_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_training_hours_zero_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 0
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $950.00)
  assertion (result.farm_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_training_hours_below_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_training_hours_below_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 149
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $950.00)
  assertion (result.farm_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_training_hours_at_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_training_hours_at_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_training_hours_above_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_training_hours_above_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 151
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_not_manager_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_not_manager_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals false
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $950.00)
  assertion (result.farm_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_training_late_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_training_late_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals false
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $950.00)
  assertion (result.farm_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_farm_income_share_zero_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_farm_income_share_zero_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.0
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_farm_income_share_below_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_farm_income_share_below_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.4999
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_farm_income_share_at_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_farm_income_share_at_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.50
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_farm_income_share_above_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_farm_income_share_above_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5001
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_direct_income_share_zero_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_direct_income_share_zero_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.0
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_direct_income_share_below_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_direct_income_share_below_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.2499
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_direct_income_share_at_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_direct_income_share_at_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_direct_income_share_above_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_direct_income_share_above_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.2501
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_work_units_zero_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_work_units_zero_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.0
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_work_units_below_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_work_units_below_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.4999
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_work_units_at_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_work_units_at_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.50
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_work_units_above_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_work_units_above_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5001
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_professional_capital_share_zero_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_professional_capital_share_zero_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.0
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_professional_capital_share_below_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_professional_capital_share_below_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.4999
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_professional_capital_share_at_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_professional_capital_share_at_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.50
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_professional_capital_share_above_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_professional_capital_share_above_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_exclusive_farm_purpose_fails_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_exclusive_farm_purpose_fails_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals false
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_acquirer_in_professional_group_fails_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_acquirer_in_professional_group_fails_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals false
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_farmer_in_time_fails_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_farmer_in_time_fails_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals false
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_status_preserved_fails_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_status_preserved_fails_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals false
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_incompatible_business_option_fails_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_incompatible_business_option_fails_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals true
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_farm_retention_or_substitution_fails_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_farm_retention_or_substitution_fails_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals false
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_professional_holder_fails_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_professional_holder_fails_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals false
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_individual_share_zero_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_individual_share_zero_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_individual_share_below_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_individual_share_below_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_individual_share_at_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_individual_share_at_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $594.00)
  assertion (result.farm_reduction_exact = 594.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_individual_share_above_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_individual_share_above_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $594.00)
  assertion (result.farm_reduction_exact = 594.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_family_share_zero_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_family_share_zero_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_family_share_below_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_family_share_below_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.1999
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_family_share_at_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_family_share_at_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.20
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $594.00)
  assertion (result.farm_reduction_exact = 594.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_family_share_above_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_family_share_above_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2001
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $594.00)
  assertion (result.farm_reduction_exact = 594.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_no_death_yet_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_no_death_yet_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $594.00)
  assertion (result.farm_reduction_exact = 594.0)
  assertion (result.version_applicable = true)
  assertion (result.retention_pending = true)

#[test]
declaration scope Test_W8CT32_professional_holder_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_professional_holder_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 41
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $570.00)
  assertion (result.farm_reduction_exact = 570.0)
  assertion (result.version_applicable = true)
  assertion (result.retention_pending = true)

#[test]
declaration scope Test_W8CT32_death_on_donation_day_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_death_on_donation_day_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Present content |2026-05-23|
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $594.00)
  assertion (result.farm_reduction_exact = 594.0)
  assertion (result.version_applicable = true)
  assertion (result.retention_pending = true)

#[test]
declaration scope Test_W8CT32_zero_equity_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_zero_equity_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_negative_equity_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_negative_equity_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals -$100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_ratio_ceiling_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_ratio_ceiling_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $500.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $990.00)
  assertion (result.farm_reduction_exact = 990.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_no_net_assets_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_no_net_assets_Oracle:
  definition result.farm_value equals $1,000.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $800.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.00)
  assertion (result.farm_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_fractional_cent_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_fractional_cent_Oracle:
  definition result.farm_value equals $0.01
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.01)
  assertion (result.farm_reduction_exact = 0.00594)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT32_single_rounding_Oracle:
  result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Test_W8CT32_single_rounding_Oracle:
  definition result.farm_value equals $0.06
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.completed_age equals 41
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion (result.farm_reduction = $0.03)
  assertion (result.farm_reduction_exact = 0.0342)
  assertion (result.version_applicable = true)
```
