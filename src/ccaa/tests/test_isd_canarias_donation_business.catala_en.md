> Using Isd_canarias_donation_business

# W8-CA-10 · Coder · ADR 083 · ISD 2026 · Canarias · Donaciones · empresa y participaciones

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA10_Negative.
declaration scope Reject_CA10_Negative:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Reject_CA10_Negative:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals -$0.01
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true

#[test]
declaration scope Test_CA10_Zero:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_Zero:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $0.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_Cent:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_Cent:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $0.01
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.01

#[test]
declaration scope Test_CA10_Income0:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_Income0:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 0%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_Income1:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_Income1:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 49.99%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_Income2:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_Income2:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA10_Income3:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_Income3:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50.01%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA10_Continues:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_Continues:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_Indirect:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_Indirect:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals false
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_NoEquity:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_NoEquity:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $0.00
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA10_ZeroDivisor.
declaration scope Reject_CA10_ZeroDivisor:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Reject_CA10_ZeroDivisor:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $0.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA10_ExcessFraction.
declaration scope Reject_CA10_ExcessFraction:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Reject_CA10_ExcessFraction:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $111.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA10_NegativeFraction.
declaration scope Reject_CA10_NegativeFraction:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Reject_CA10_NegativeFraction:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $71.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%

#[test]
declaration scope Test_CA10_NoAssets:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_NoAssets:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $10.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Listed:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Listed:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals false
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Collective:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Collective:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals true
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_NoRetention:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_NoRetention:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals false
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Passive0:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Passive0:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 0
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_Passive89:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Passive89:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 89
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_Passive90:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Passive90:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_Passive91:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Passive91:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 91
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Individual0:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Individual0:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Individual1:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Individual1:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 4.99%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Individual2:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Individual2:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_Individual3:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Individual3:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5.01%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_Family0:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Family0:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0%
  definition result.family_share equals 0%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Family1:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Family1:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0%
  definition result.family_share equals 19.99%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Family2:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Family2:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0%
  definition result.family_share equals 20%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_Family3:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Family3:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0%
  definition result.family_share equals 20.01%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_NoDonorDirection:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_NoDonorDirection:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals false
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_FamilyNoControl:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_FamilyNoControl:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 10%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_OneRounding:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_OneRounding:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1.00
  definition result.necessary_assets equals $109.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $200.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.47

#[test]
declaration scope Test_CA10_Majority0:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Majority0:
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
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 0%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Majority1:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Majority1:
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
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 49.99%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Majority2:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Majority2:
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
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_Majority3:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_Majority3:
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
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $300.00

#[test]
declaration scope Test_CA10_BusinessAge0:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessAge0:
  definition result.donor_completed_age equals 0
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_BusinessAge64:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessAge64:
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_BusinessAge65:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessAge65:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA10_BusinessAge66:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessAge66:
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA10_BusinessDisability:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessDisability:
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA10_BusinessNoDeed:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessNoDeed:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_BusinessBreach:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessBreach:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals false
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_BusinessNoContract:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessNoContract:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_BusinessNoDuties:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessNoDuties:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals false
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_BusinessService0Duties5:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessService0Duties5:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 0
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_BusinessService9Duties5:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessService9Duties5:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 9
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_BusinessService10Duties5:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessService10Duties5:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $50.00

#[test]
declaration scope Test_CA10_BusinessService11Duties5:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessService11Duties5:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 11
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $50.00

#[test]
declaration scope Test_CA10_BusinessService10Duties0:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessService10Duties0:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 0
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_BusinessService10Duties4:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessService10Duties4:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 4
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_BusinessService10Duties6:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_BusinessService10Duties6:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 6
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $50.00

#[test]
declaration scope Test_CA10_SharesAge0:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesAge0:
  definition result.donor_completed_age equals 0
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_SharesAge64:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesAge64:
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_SharesAge65:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesAge65:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_SharesAge66:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesAge66:
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_SharesDisability:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesDisability:
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_SharesNoDeed:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesNoDeed:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_SharesBreach:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesBreach:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals false
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_SharesNoContract:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesNoContract:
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
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_SharesNoDuties:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesNoDuties:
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
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_SharesService0Duties5:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesService0Duties5:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 0
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_SharesService9Duties5:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesService9Duties5:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 9
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_SharesService10Duties5:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesService10Duties5:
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
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $300.00

#[test]
declaration scope Test_CA10_SharesService11Duties5:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesService11Duties5:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 11
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $300.00

#[test]
declaration scope Test_CA10_SharesService10Duties0:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesService10Duties0:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 0
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_SharesService10Duties4:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesService10Duties4:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 4
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_SharesService10Duties6:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_SharesService10Duties6:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals false
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 6
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $300.00

# Fronteras de los hechos que el expediente entrega ya calificados (ADR 083 §§1–2).

#[test]
declaration scope Test_CA10_RetentionBefore:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_RetentionBefore:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals
    |2031-06-29| >= (Date.add_round_down of |2026-06-30|, 5 year)
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA10_RetentionAt:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_RetentionAt:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals
    |2031-06-30| >= (Date.add_round_down of |2026-06-30|, 5 year)
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA10_RetentionAfter:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationBusiness

scope Test_CA10_RetentionAfter:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals
    |2031-07-01| >= (Date.add_round_down of |2026-06-30|, 5 year)
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.net_business_value equals $100.00
  definition result.direct_personal_activity equals true
  definition result.adjusted_business_income_share equals 50%
  definition result.donor_ceased_activity_and_income equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA10_FamilyDegree2:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_FamilyDegree2:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 4%
  definition result.family_share equals
    if 2 <= 3 then 20% else 4%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_FamilyDegree3:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_FamilyDegree3:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 4%
  definition result.family_share equals
    if 3 <= 3 then 20% else 4%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_FamilyDegree4:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_FamilyDegree4:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 4%
  definition result.family_share equals
    if 4 <= 3 then 20% else 4%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_RetainedProfitBelow:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_RetainedProfitBelow:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals
    if 89.99% >= 90% and 10 <= 10 then 90 else 91
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA10_RetainedProfitAt:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_RetainedProfitAt:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals
    if 90% >= 90% and 10 <= 10 then 90 else 91
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_RetainedProfitAbove:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_RetainedProfitAbove:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals
    if 90.01% >= 90% and 10 <= 10 then 90 else 91
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_RetainedProfitNine:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_RetainedProfitNine:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals
    if 90% >= 90% and 9 <= 10 then 90 else 91
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA10_RetainedProfitEleven:
  output result scope Isd_canarias_donation_business.IsdCanariasDonationShares

scope Test_CA10_RetainedProfitEleven:
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.spouse_descendant_or_adopted equals true
  definition result.retention_met equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals
    if 90% >= 90% and 11 <= 10 then 90 else 91
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.donor_director equals true
  definition result.resulting_donee_share equals 50.01%
  assertion result.share_reduction = $0.00
```
