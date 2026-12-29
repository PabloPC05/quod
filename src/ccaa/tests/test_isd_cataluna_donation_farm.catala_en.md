> Using Isd_cataluna_donation_farm

# W8-CT-32 — Pruebas del Coder

```catala
#[test]
declaration scope Ct32Value0Below:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32Value0Below:
  definition result.farm_value equals -$0.01
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.00

#[test]
declaration scope Ct32Value0At:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32Value0At:
  definition result.farm_value equals $0.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.00

#[test]
declaration scope Ct32Value0Above:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32Value0Above:
  definition result.farm_value equals $0.01
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.01
  assertion result.farm_reduction_exact = 0.0099

#[test]
declaration scope Ct32CompletedAge40Below:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32CompletedAge40Below:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32CompletedAge40At:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32CompletedAge40At:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32CompletedAge40Above:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32CompletedAge40Above:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $95.00
  assertion result.farm_reduction_exact = 95.0

#[test]
declaration scope Ct32TrainingHours150Below:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32TrainingHours150Below:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $95.00
  assertion result.farm_reduction_exact = 95.0

#[test]
declaration scope Ct32TrainingHours150At:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32TrainingHours150At:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32TrainingHours150Above:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32TrainingHours150Above:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32FarmIncomeShare0_5Below:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32FarmIncomeShare0_5Below:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32FarmIncomeShare0_5At:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32FarmIncomeShare0_5At:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5000
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32FarmIncomeShare0_5Above:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32FarmIncomeShare0_5Above:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32DirectIncomeShare0_25Below:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32DirectIncomeShare0_25Below:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32DirectIncomeShare0_25At:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32DirectIncomeShare0_25At:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.2500
  definition result.work_units equals 0.5
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32DirectIncomeShare0_25Above:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32DirectIncomeShare0_25Above:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32WorkUnits0_5Below:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32WorkUnits0_5Below:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32WorkUnits0_5At:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32WorkUnits0_5At:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.completed_age equals 40
  definition result.farm_manager equals true
  definition result.training_hours equals 150
  definition result.training_in_time equals true
  definition result.farmer_in_time equals true
  definition result.farm_income_share equals 0.5
  definition result.direct_income_share equals 0.25
  definition result.work_units equals 0.5000
  definition result.status_preserved equals true
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32WorkUnits0_5Above:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32WorkUnits0_5Above:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32ProfessionalCapitalShare0_5Below:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32ProfessionalCapitalShare0_5Below:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.4999
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32ProfessionalCapitalShare0_5At:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32ProfessionalCapitalShare0_5At:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5000
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32ProfessionalCapitalShare0_5Above:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32ProfessionalCapitalShare0_5Above:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32IndividualShare0_05Below:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32IndividualShare0_05Below:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32IndividualShare0_05At:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32IndividualShare0_05At:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0500
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32IndividualShare0_05Above:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32IndividualShare0_05Above:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32FamilyShare0_2Below:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32FamilyShare0_2Below:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1999
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32FamilyShare0_2At:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32FamilyShare0_2At:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2000
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32FamilyShare0_2Above:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32FamilyShare0_2Above:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2001
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32NoEquity:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32NoEquity:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32NoObject:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32NoObject:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals false
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32NoAcquirer:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32NoAcquirer:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals false
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32Proportion:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32Proportion:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $300.00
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
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $33.00
  assertion result.farm_reduction_exact = 33.0

#[test]
declaration scope Ct32NoTraining:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32NoTraining:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $95.00
  assertion result.farm_reduction_exact = 95.0

#[test]
declaration scope Ct32NoControl:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32NoControl:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $95.00
  assertion result.farm_reduction_exact = 95.0

#[test]
declaration scope Ct32LateFarmer:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32LateFarmer:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32NoHolder:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32NoHolder:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals false
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32Incompatible:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32Incompatible:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32Status:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32Status:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32Retention:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32Retention:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0

#[test]
declaration scope Ct32May22:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32May22:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-22|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.version_applicable = false
  assertion result.farm_reduction = $0.00
  assertion result.farm_reduction_exact = 0.0
  assertion result.retention_pending = false

#[test]
declaration scope Ct32May23:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32May23:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-23|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.version_applicable = true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.retention_pending = false

#[test]
declaration scope Ct32May24:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32May24:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals false
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-05-24|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.version_applicable = true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
  assertion result.retention_pending = false

#[test]
declaration scope Ct32DeathUnknown:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32DeathUnknown:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Absent
  definition result.farm_retention_or_substitution equals true
  assertion result.retention_pending = true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32DeathBefore:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32DeathBefore:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Present content |2021-07-30|
  definition result.farm_retention_or_substitution equals true
  assertion result.retention_pending = false
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32DeathAt:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32DeathAt:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Present content |2021-07-31|
  definition result.farm_retention_or_substitution equals true
  assertion result.retention_pending = false
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0

#[test]
declaration scope Ct32DeathAfter:
  output result scope Isd_cataluna_donation_farm.CataloniaIsdDonationFarm

scope Ct32DeathAfter:
  definition result.farm_value equals $100.00
  definition result.corporate_farm equals true
  definition result.exclusive_farm_purpose equals true
  definition result.professional_capital_share equals 0.5001
  definition result.acquirer_in_professional_group equals true
  definition result.shares_acquired equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.operating_assets equals $110.00
  definition result.activity_debts equals $10.00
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
  definition result.incompatible_business_option equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.professional_holder equals true
  definition result.donor_death_date equals Present content |2021-08-01|
  definition result.farm_retention_or_substitution equals true
  assertion result.retention_pending = true
  assertion result.farm_reduction = $99.00
  assertion result.farm_reduction_exact = 99.0
```
