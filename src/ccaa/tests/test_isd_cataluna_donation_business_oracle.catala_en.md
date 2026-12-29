> Using Isd_cataluna_donation_business

# W8-CT-22 · ISD 2026 · Cataluña · Donaciones · negocio · Oracle

El 95 % se aplica al neto afecto. El parentesco hasta tercer grado se acredita con eligible_relative. Fuera de él se exigen diez años de servicio y cinco de dirección. La renta mínima del 50 % admite igualdad.

```catala

#[test]
declaration scope Test_W8CT22_net_affected_assets_0_below_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_net_affected_assets_0_below_Oracle:
  definition result.net_affected_assets equals -$0.01
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_net_affected_assets_0_at_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_net_affected_assets_0_at_Oracle:
  definition result.net_affected_assets equals $0.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_net_affected_assets_0_above_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_net_affected_assets_0_above_Oracle:
  definition result.net_affected_assets equals $0.01
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.01)
  assertion (result.family_business_reduction_exact = 0.0095)

#[test]
declaration scope Test_W8CT22_donor_age_zero_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_donor_age_zero_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 0
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_donor_age_below_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_donor_age_below_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_donor_age_at_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_donor_age_at_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $950.00)
  assertion (result.family_business_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT22_donor_age_above_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_donor_age_above_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 66
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $950.00)
  assertion (result.family_business_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT22_service_years_zero_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_service_years_zero_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 0
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_service_years_below_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_service_years_below_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 9
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_service_years_at_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_service_years_at_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $950.00)
  assertion (result.family_business_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT22_service_years_above_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_service_years_above_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 11
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $950.00)
  assertion (result.family_business_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT22_management_years_zero_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_management_years_zero_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_management_years_below_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_management_years_below_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 4
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_management_years_at_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_management_years_at_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $950.00)
  assertion (result.family_business_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT22_management_years_above_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_management_years_above_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 6
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $950.00)
  assertion (result.family_business_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT22_activity_income_share_zero_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_activity_income_share_zero_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.0
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_activity_income_share_below_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_activity_income_share_below_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.4999
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_activity_income_share_at_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_activity_income_share_at_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $950.00)
  assertion (result.family_business_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT22_activity_income_share_above_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_activity_income_share_above_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5001
  assertion (result.family_business_reduction = $950.00)
  assertion (result.family_business_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT22_incapacity_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_incapacity_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals true
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $950.00)
  assertion (result.family_business_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT22_farm_retirement_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_farm_retirement_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals true
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $950.00)
  assertion (result.family_business_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT22_eligible_relative_fails_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_eligible_relative_fails_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_economic_activity_fails_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_economic_activity_fails_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_retention_met_fails_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_retention_met_fails_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals false
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_direct_personal_activity_fails_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_direct_personal_activity_fails_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals false
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT22_management_and_pay_ceased_fails_Oracle:
  result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Test_W8CT22_management_and_pay_ceased_fails_Oracle:
  definition result.net_affected_assets equals $1,000.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals false
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```
