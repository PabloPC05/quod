> Using Isd_canarias_inheritance_business

# W8-CA-04 · Oracle · Sucesiones · empresa y participaciones

BOC-j-2009-90008, arts. 22, 22 bis. ADR 083, §§ 1, 2 y 7.

De 1.000 € de participaciones se computan 700 € por los activos de 800 € menos 100 € de deuda sobre 1.000 € de patrimonio neto. Resultan 693 € o 665 €. El llamador acredita el grado, los dos ejercicios previos y los cinco años de permanencia. Los días pasivos ya incorporan las exclusiones del 90 % y los diez ejercicios.

## Empresa o negocio y derecho subsidiario

```catala
#[test]
declaration scope Test_W8_CA_04_Direct_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_Direct_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $1,000.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $990.00

#[test]
declaration scope Test_W8_CA_04_SpouseNoChildren_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_SpouseNoChildren_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $1,000.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $990.00

#[test]
declaration scope Test_W8_CA_04_ThirdDegree_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_ThirdDegree_Oracle:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.net_business_value equals $1,000.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $950.00

#[test]
declaration scope Test_W8_CA_04_FourthDegree_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_FourthDegree_Oracle:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $1,000.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_ExistingChildren_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_ExistingChildren_Oracle:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.net_business_value equals $1,000.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

# La única exención acreditada corresponde al segundo ejercicio anterior.
#[test]
declaration scope Test_W8_CA_04_SecondPriorYear_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_SecondPriorYear_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $2,000.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $1,980.00

# La exención del tercer ejercicio anterior queda fuera del bienio.
#[test]
declaration scope Test_W8_CA_04_ThirdPriorYear_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_ThirdPriorYear_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $2,000.00
  definition result.exempt_in_either_prior_year equals false
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

# Aportación a sociedad local con participaciones exentas durante el quinquenio.
#[test]
declaration scope Test_W8_CA_04_ExemptExchange_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_ExemptExchange_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $500.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $495.00

# Colateral de segundo grado sin descendientes del causante.
#[test]
declaration scope Test_W8_CA_04_SecondDegree_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_SecondDegree_Oracle:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.net_business_value equals $500.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $475.00

#[test]
declaration scope Test_W8_CA_04_NoPriorExemption_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_NoPriorExemption_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $1,000.00
  definition result.exempt_in_either_prior_year equals false
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_ControlMoved_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_ControlMoved_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $1,000.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals false
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_UseLost_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_UseLost_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $1,000.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_BusinessZero_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_BusinessZero_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $0.00
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_BusinessCent_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_BusinessCent_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals $0.01
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $0.01

# Rectificación del valor neto de 100 € en un céntimo.
#[test]
declaration scope Test_W8_CA_04_AdjustedBusiness_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceBusiness
scope Test_W8_CA_04_AdjustedBusiness_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.net_business_value equals ($100.00 + (-$0.01))
  definition result.exempt_in_either_prior_year equals true
  definition result.local_activity_management_control_kept equals true
  definition result.retained_and_used_or_exempt_exchange equals true
  assertion result.family_business_reduction = $98.99
```

## Participaciones y remuneración directiva

```catala
#[test]
declaration scope Test_W8_CA_04_Listed_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_Listed_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals false
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_Fund_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_Fund_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals true
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_ShortHolding_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_ShortHolding_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals false
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_NoDirector_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_NoDirector_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals false
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_PassiveDays0_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_PassiveDays0_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 0
  definition result.individual_share equals 0.1
  definition result.family_share equals 0.1
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

#[test]
declaration scope Test_W8_CA_04_PassiveDays89_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_PassiveDays89_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 89
  definition result.individual_share equals 0.1
  definition result.family_share equals 0.1
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

#[test]
declaration scope Test_W8_CA_04_PassiveDays90_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_PassiveDays90_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.1
  definition result.family_share equals 0.1
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

#[test]
declaration scope Test_W8_CA_04_PassiveDays91_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_PassiveDays91_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 91
  definition result.individual_share equals 0.1
  definition result.family_share equals 0.1
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_IndividualBelow_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_IndividualBelow_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 30
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.0499
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_IndividualAt_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_IndividualAt_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 30
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

#[test]
declaration scope Test_W8_CA_04_IndividualAbove_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_IndividualAbove_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 30
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.0501
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

#[test]
declaration scope Test_W8_CA_04_FamilyBelow_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_FamilyBelow_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.1999
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_FamilyAt_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_FamilyAt_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.2
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

#[test]
declaration scope Test_W8_CA_04_FamilyAbove_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_FamilyAbove_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.2001
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

# El 89,99 % de ingresos económicos no permite excluir los valores. Resultan 91 días.
#[test]
declaration scope Test_W8_CA_04_DividendBelow_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_DividendBelow_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 91
  definition result.individual_share equals 0.2
  definition result.family_share equals 0.2
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

# El 90 % permite la exclusión. Resultan 90 días tras depurar el activo.
#[test]
declaration scope Test_W8_CA_04_DividendAt_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_DividendAt_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.2
  definition result.family_share equals 0.2
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

# El 90,01 % permite excluir los valores de los días afectados.
#[test]
declaration scope Test_W8_CA_04_DividendAbove_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_DividendAbove_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 89
  definition result.individual_share equals 0.2
  definition result.family_share equals 0.2
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

# Beneficios del décimo ejercicio anterior que aún permiten excluir los valores.
#[test]
declaration scope Test_W8_CA_04_TenthExercise_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_TenthExercise_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.3
  definition result.family_share equals 0.3
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

# El undécimo ejercicio queda fuera. El expediente acredita 91 días pasivos.
#[test]
declaration scope Test_W8_CA_04_EleventhExercise_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_EleventhExercise_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 91
  definition result.individual_share equals 0.3
  definition result.family_share equals 0.3
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

# El colateral de tercer grado completa la participación conjunta del 20 %.
#[test]
declaration scope Test_W8_CA_04_ThirdDegreeCapital_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_ThirdDegreeCapital_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.02
  definition result.family_share equals 0.2
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

# El colateral de cuarto grado queda fuera del cómputo familiar.
#[test]
declaration scope Test_W8_CA_04_FourthDegreeCapital_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_FourthDegreeCapital_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.01
  definition result.family_share equals 0.01
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

# Sin participaciones ni patrimonio neto, no procede dividir.
#[test]
declaration scope Test_W8_CA_04_NoShares_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_NoShares_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.share_value equals $0.00
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_NoNetAssets_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_NoNetAssets_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $800.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_FullAssets_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_FullAssets_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $1,100.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $99.00

# 0,53 € × 1/3 × 99 % da 0,17 €. Redondear antes daría 0,18 €.
#[test]
declaration scope Test_W8_CA_04_SingleRounding_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_SingleRounding_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $0.53
  definition result.necessary_assets equals $1.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $3.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.17

#[test]
declaration scope Test_W8_CA_04_SharesThirdDegree_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_SharesThirdDegree_Oracle:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals true
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $665.00

#[test]
declaration scope Test_W8_CA_04_SharesWithChildren_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_SharesWithChildren_Oracle:
  definition result.spouse_descendant_or_adopted equals false
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals true
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_RemunerationZero_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_RemunerationZero_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.0
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_RemunerationBelow_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_RemunerationBelow_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.4999
  definition result.retention_met equals true
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8_CA_04_RemunerationAt_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_RemunerationAt_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00

#[test]
declaration scope Test_W8_CA_04_RemunerationAbove_Oracle:
  output result scope Isd_canarias_inheritance_business.IsdCanariasInheritanceShares
scope Test_W8_CA_04_RemunerationAbove_Oracle:
  definition result.spouse_descendant_or_adopted equals true
  definition result.no_descendants_or_adoptees equals false
  definition result.ascendant_adopter_or_collateral_to_third equals false
  definition result.unlisted equals true
  definition result.collective_investment equals false
  definition result.passive_days equals 90
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.05
  definition result.share_value equals $1,000.00
  definition result.necessary_assets equals $800.00
  definition result.activity_debts equals $100.00
  definition result.net_equity equals $1,000.00
  definition result.effective_management equals true
  definition result.management_income_share equals 0.5001
  definition result.retention_met equals true
  assertion result.share_reduction = $693.00
```
