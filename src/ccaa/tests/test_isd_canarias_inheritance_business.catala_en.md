> Using Isd_canarias_inheritance_business

# W8-CA-04 · Coder · ADR 083 · ISD 2026 · Canarias · Sucesiones · empresa y participaciones

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA04_Negative.
declaration scope Reject_CA04_Negative:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Reject_CA04_Negative:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals -$0.01
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true

#[test]
declaration scope Test_CA04_Zero:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_Zero:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $0.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA04_Cent:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_Cent:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $0.01
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.01

#[test]
declaration scope Test_CA04_Spouse:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_Spouse:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_CA04_Subsidiary:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_Subsidiary:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA04_DescendantsExist:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_DescendantsExist:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA04_Missing_exempt_in_either_prior_year:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_Missing_exempt_in_either_prior_year:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals false
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA04_Missing_local_activity_management_control_kept:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_Missing_local_activity_management_control_kept:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals false
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA04_Missing_retained_and_used_or_exempt_exchange:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_Missing_retained_and_used_or_exempt_exchange:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA04_NoEquity:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_NoEquity:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $0.00
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA04_ZeroDivisor.
declaration scope Reject_CA04_ZeroDivisor:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Reject_CA04_ZeroDivisor:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $0.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA04_ExcessFraction.
declaration scope Reject_CA04_ExcessFraction:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Reject_CA04_ExcessFraction:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $111.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA04_NegativeFraction.
declaration scope Reject_CA04_NegativeFraction:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Reject_CA04_NegativeFraction:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $71.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true

#[test]
declaration scope Test_CA04_NoAssets:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_NoAssets:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $10.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_Listed:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Listed:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals false
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_Collective:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Collective:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals true
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_NoRetention:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_NoRetention:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals false
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_Passive0:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Passive0:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 0
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_Passive89:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Passive89:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 89
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_Passive90:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Passive90:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_Passive91:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Passive91:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 91
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_Individual0:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Individual0:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_Individual1:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Individual1:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 4.99%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_Individual2:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Individual2:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_Individual3:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Individual3:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5.01%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_Family0:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Family0:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0%
  definition result.family_share equals 0%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_Family1:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Family1:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0%
  definition result.family_share equals 19.99%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_Family2:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Family2:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0%
  definition result.family_share equals 20%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_Family3:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Family3:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0%
  definition result.family_share equals 20.01%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_NoManagement:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_NoManagement:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals false
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_SubsidiaryShares:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_SubsidiaryShares:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $570.00

#[test]
declaration scope Test_CA04_OneRounding:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_OneRounding:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1.00
  definition result.necessary_assets equals $109.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $200.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.49

#[test]
declaration scope Test_CA04_Pay0:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Pay0:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_Pay1:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Pay1:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 49.99%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_Pay2:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Pay2:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_Pay3:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_Pay3:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 5%
  definition result.family_share equals 19%
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.effective_management equals true
  definition result.management_income_share equals 50.01%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

# Fronteras de los hechos que el expediente entrega ya calificados (ADR 083 §§1–2).

#[test]
declaration scope Test_CA04_RetentionBefore:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_RetentionBefore:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals
    |2031-06-29| >= (Date.add_round_down of |2026-06-30|, 5 year)
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA04_RetentionAt:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_RetentionAt:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals
    |2031-06-30| >= (Date.add_round_down of |2026-06-30|, 5 year)
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_CA04_RetentionAfter:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_RetentionAfter:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals
    |2031-07-01| >= (Date.add_round_down of |2026-06-30|, 5 year)
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_CA04_CollateralDegree2:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_CollateralDegree2:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals
    2 <= 3
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA04_CollateralDegree3:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_CollateralDegree3:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals
    3 <= 3
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA04_CollateralDegree4:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_CollateralDegree4:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals
    4 <= 3
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA04_PriorExemption2023:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_PriorExemption2023:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals
    2026 - 2023 <= 2
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_CA04_PriorExemption2024:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_PriorExemption2024:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals
    2026 - 2024 <= 2
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA04_PriorExemption2025:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness

scope Test_CA04_PriorExemption2025:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.net_business_value equals $100.00
  definition result.exempt_in_either_prior_year equals
    2026 - 2025 <= 2
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $95.00

#[test]
declaration scope Test_CA04_FamilyDegree2:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_FamilyDegree2:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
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
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_FamilyDegree3:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_FamilyDegree3:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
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
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_FamilyDegree4:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_FamilyDegree4:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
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
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_RetainedProfitBelow:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_RetainedProfitBelow:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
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
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_CA04_RetainedProfitAt:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_RetainedProfitAt:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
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
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_RetainedProfitAbove:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_RetainedProfitAbove:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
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
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_RetainedProfitNine:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_RetainedProfitNine:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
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
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $594.00

#[test]
declaration scope Test_CA04_RetainedProfitEleven:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares

scope Test_CA04_RetainedProfitEleven:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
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
  definition result.effective_management equals true
  definition result.management_income_share equals 50%
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00
```
