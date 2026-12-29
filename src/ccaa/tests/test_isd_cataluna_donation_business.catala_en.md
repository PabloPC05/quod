> Using Isd_cataluna_donation_business

# W8-CT-22 — Pruebas del Coder

```catala
#[test]
declaration scope Ct22Value0Below:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22Value0Below:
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Ct22Value0At:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22Value0At:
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Ct22Value0Above:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22Value0Above:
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
  assertion result.family_business_reduction = $0.01
  assertion result.family_business_reduction_exact = 0.0095

#[test]
declaration scope Ct22ServiceYears10Below:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22ServiceYears10Below:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Ct22ServiceYears10At:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22ServiceYears10At:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Ct22ServiceYears10Above:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22ServiceYears10Above:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Ct22ManagementYears5Below:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22ManagementYears5Below:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Ct22ManagementYears5At:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22ManagementYears5At:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Ct22ManagementYears5Above:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22ManagementYears5Above:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Ct22DonorAge65Below:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22DonorAge65Below:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Ct22DonorAge65At:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22DonorAge65At:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Ct22DonorAge65Above:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22DonorAge65Above:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Ct22ActivityIncomeShare0_5Below:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22ActivityIncomeShare0_5Below:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Ct22ActivityIncomeShare0_5At:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22ActivityIncomeShare0_5At:
  definition result.net_affected_assets equals $100.00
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
  definition result.activity_income_share equals 0.5000
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Ct22ActivityIncomeShare0_5Above:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22ActivityIncomeShare0_5Above:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Ct22Retirement:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22Retirement:
  definition result.net_affected_assets equals $100.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals true
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Ct22Disability:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22Disability:
  definition result.net_affected_assets equals $100.00
  definition result.economic_activity equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals true
  definition result.management_and_pay_ceased equals true
  definition result.early_farm_retirement equals false
  definition result.direct_personal_activity equals true
  definition result.activity_income_share equals 0.5
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Ct22NoCessation:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22NoCessation:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Ct22Retention:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22Retention:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Ct22NoDirectControl:
  output result scope Isd_cataluna_donation_business.CataloniaIsdDonationBusiness

scope Ct22NoDirectControl:
  definition result.net_affected_assets equals $100.00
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```
