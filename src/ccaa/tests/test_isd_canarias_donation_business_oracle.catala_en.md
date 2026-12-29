> Using Isd_canarias_donation_business

# W8-CA-10 · Oracle · Donaciones · empresa y participaciones

BOC-j-2009-90008, arts. 26, 26 bis. ADR 083, §§ 1, 2 y 7.

Sobre una empresa de 1.000 € corresponden 950 € en familia y 500 € por la vía laboral. En participaciones se aplica la fracción neta de 700/1.000. Sólo la vía laboral del art. 26 bis exige superar el 50 % tras la donación. Los días pasivos y la cuota familiar llegan depurados por el llamador.

## Empresa, cese y antigüedad laboral

```catala
#[test]
declaration scope Test_W8_CA_10_BusinessAge64_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessAge64_Oracle:
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_BusinessAge65_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessAge65_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $950.00

#[test]
declaration scope Test_W8_CA_10_BusinessAge66_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessAge66_Oracle:
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $950.00

#[test]
declaration scope Test_W8_CA_10_BusinessDisability_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessDisability_Oracle:
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $950.00

#[test]
declaration scope Test_W8_CA_10_BusinessNoDeed_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessNoDeed_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_BusinessService9_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessService9_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 9
  definition result.management_duties_proven equals true
  definition result.management_years equals 7
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_BusinessService10_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessService10_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 7
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $500.00

#[test]
declaration scope Test_W8_CA_10_BusinessService11_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessService11_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 11
  definition result.management_duties_proven equals true
  definition result.management_years equals 7
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $500.00

#[test]
declaration scope Test_W8_CA_10_BusinessManagement4_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessManagement4_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 15
  definition result.management_duties_proven equals true
  definition result.management_years equals 4
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_BusinessManagement5_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessManagement5_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 15
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $500.00

#[test]
declaration scope Test_W8_CA_10_BusinessManagement6_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessManagement6_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 15
  definition result.management_duties_proven equals true
  definition result.management_years equals 6
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $500.00

#[test]
declaration scope Test_W8_CA_10_BusinessFormerEmployee_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessFormerEmployee_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_BusinessNoDuties_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessNoDuties_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals false
  definition result.management_years equals 5
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_BusinessZero_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessZero_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $0.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_BusinessCent_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_BusinessCent_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $0.01
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.01

# Minoración de un céntimo en el neto afecto.
#[test]
declaration scope Test_W8_CA_10_AdjustedBusiness_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_AdjustedBusiness_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals ($1,000.00 + (-$0.01))
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $949.99

#[test]
declaration scope Test_W8_CA_10_NoCessation_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_NoCessation_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_Indirect_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_Indirect_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals false
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_EarlySale_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_EarlySale_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals false
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_IncomeZero_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_IncomeZero_Oracle:
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.0
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_IncomeBelow_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_IncomeBelow_Oracle:
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.4999
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_IncomeAt_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_IncomeAt_Oracle:
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $950.00

#[test]
declaration scope Test_W8_CA_10_IncomeAbove_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness
scope Test_W8_CA_10_IncomeAbove_Oracle:
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.net_business_value equals $1,000.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0.5001
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $950.00
```

## Participaciones y control posterior

```catala
#[test]
declaration scope Test_W8_CA_10_SharesAge64_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesAge64_Oracle:
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_SharesAge65_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesAge65_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_10_SharesAge66_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesAge66_Oracle:
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_10_SharesDisability_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesDisability_Oracle:
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_10_SharesNoDeed_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesNoDeed_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_Listed_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_Listed_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals false
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_Fund_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_Fund_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals true
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_ShortHolding_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_ShortHolding_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals false
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_NoDirector_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_NoDirector_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals false
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_PassiveDays0_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_PassiveDays0_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 0
  definition result.individual_share equals 0.1
  definition result.family_share equals 0.1
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_10_PassiveDays89_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_PassiveDays89_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 89
  definition result.individual_share equals 0.1
  definition result.family_share equals 0.1
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_10_PassiveDays90_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_PassiveDays90_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.1
  definition result.family_share equals 0.1
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_10_PassiveDays91_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_PassiveDays91_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 91
  definition result.individual_share equals 0.1
  definition result.family_share equals 0.1
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_IndividualBelow_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_IndividualBelow_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 30
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.0499
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_IndividualAt_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_IndividualAt_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 30
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_10_IndividualAbove_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_IndividualAbove_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 30
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.0501
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_10_FamilyBelow_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_FamilyBelow_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.1999
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_FamilyAt_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_FamilyAt_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.2
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_10_FamilyAbove_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_FamilyAbove_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.2001
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

# El 89,99 % de ingresos económicos no permite excluir los valores. Resultan 91 días.
#[test]
declaration scope Test_W8_CA_10_DividendBelow_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_DividendBelow_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 91
  definition result.individual_share equals 0.2
  definition result.family_share equals 0.2
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

# El 90 % permite la exclusión. Resultan 90 días tras depurar el activo.
#[test]
declaration scope Test_W8_CA_10_DividendAt_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_DividendAt_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.2
  definition result.family_share equals 0.2
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

# El 90,01 % permite excluir los valores de los días afectados.
#[test]
declaration scope Test_W8_CA_10_DividendAbove_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_DividendAbove_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 89
  definition result.individual_share equals 0.2
  definition result.family_share equals 0.2
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

# Beneficios del décimo ejercicio anterior que aún permiten excluir los valores.
#[test]
declaration scope Test_W8_CA_10_TenthExercise_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_TenthExercise_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.3
  definition result.family_share equals 0.3
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

# El undécimo ejercicio queda fuera. El expediente acredita 91 días pasivos.
#[test]
declaration scope Test_W8_CA_10_EleventhExercise_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_EleventhExercise_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 91
  definition result.individual_share equals 0.3
  definition result.family_share equals 0.3
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

# El colateral de tercer grado completa la participación conjunta del 20 %.
#[test]
declaration scope Test_W8_CA_10_ThirdDegreeCapital_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_ThirdDegreeCapital_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.02
  definition result.family_share equals 0.2
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $665.00

# El colateral de cuarto grado queda fuera del cómputo familiar.
#[test]
declaration scope Test_W8_CA_10_FourthDegreeCapital_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_FourthDegreeCapital_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.01
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

# Sin participaciones ni patrimonio neto, no procede dividir.
#[test]
declaration scope Test_W8_CA_10_NoShares_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_NoShares_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.share_value equals $0.00
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_NoNetAssets_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_NoNetAssets_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $800.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_FullAssets_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_FullAssets_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $1,100.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $95.00

# 0,49 € × 1/3 × 95 % da 0,16 €. Redondear antes daría 0,15 €.
#[test]
declaration scope Test_W8_CA_10_SingleRounding_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SingleRounding_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $0.49
  definition result.necessary_assets equals $1.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $3.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.16

#[test]
declaration scope Test_W8_CA_10_SharesService9_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesService9_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 9
  definition result.management_duties_proven equals true
  definition result.management_years equals 7
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_SharesService10_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesService10_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 7
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $350.00

#[test]
declaration scope Test_W8_CA_10_SharesService11_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesService11_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 11
  definition result.management_duties_proven equals true
  definition result.management_years equals 7
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $350.00

#[test]
declaration scope Test_W8_CA_10_SharesManagement4_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesManagement4_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 15
  definition result.management_duties_proven equals true
  definition result.management_years equals 4
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_SharesManagement5_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesManagement5_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 15
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $350.00

#[test]
declaration scope Test_W8_CA_10_SharesManagement6_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesManagement6_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 15
  definition result.management_duties_proven equals true
  definition result.management_years equals 6
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $350.00

#[test]
declaration scope Test_W8_CA_10_SharesFormerEmployee_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesFormerEmployee_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_SharesNoDuties_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_SharesNoDuties_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals false
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_RelativeWithoutControl_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_RelativeWithoutControl_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.05
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_10_EmployeeBelow_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_EmployeeBelow_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.4999
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_EmployeeHalf_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_EmployeeHalf_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_10_EmployeeAbove_Oracle:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares
scope Test_W8_CA_10_EmployeeAbove_Oracle:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0.5001
  assertion result.share_reduction = $350.00
```
