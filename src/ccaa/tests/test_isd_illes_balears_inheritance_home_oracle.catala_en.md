> Using Isd_illes_balears_inheritance_home

# W8-IB-05 · ISD 2026 · Illes Balears · Sucesiones · vivienda y seguro

ADR 084 · CCAA_ILLES_BALEARS 23 · CCAA_ILLES_BALEARS 24

Se contrastan los límites individuales de vivienda y seguro ordinario, la cuota usufructuaria
al consolidar y el seguro excepcional sin límite incluso con derecho a la DT cuarta.

El umbral de edad incluye los 65 años cumplidos al devengo (ADR 002 y 003).
La permanencia de cinco años o fallecimiento es un hecho acreditado. El plazo de un mes para
regularizar queda fuera de las salidas del contrato.

```catala
#[test]
declaration scope Test_W8IB05_Negative_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Negative_Oracle:
  definition result.habitual_home_value equals -$0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals -$0.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_Zero_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Zero_Oracle:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_Cent_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Cent_Oracle:
  definition result.habitual_home_value equals $0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $0.01)
  assertion (result.habitual_home_reduction_exact = 0.01)
  assertion (result.life_insurance_reduction = $0.01)
  assertion (result.life_insurance_reduction_exact = 0.01)

#[test]
declaration scope Test_W8IB05_BelowCaps_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_BelowCaps_Oracle:
  definition result.habitual_home_value equals $270,151.19
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $11,999.99
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $270,151.19)
  assertion (result.habitual_home_reduction_exact = 270151.19)
  assertion (result.life_insurance_reduction = $11,999.99)
  assertion (result.life_insurance_reduction_exact = 11999.99)

#[test]
declaration scope Test_W8IB05_AtCaps_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_AtCaps_Oracle:
  definition result.habitual_home_value equals $270,151.20
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $12,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $270,151.20)
  assertion (result.habitual_home_reduction_exact = 270151.2)
  assertion (result.life_insurance_reduction = $12,000.00)
  assertion (result.life_insurance_reduction_exact = 12000.0)

#[test]
declaration scope Test_W8IB05_AboveCaps_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_AboveCaps_Oracle:
  definition result.habitual_home_value equals $270,151.21
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $12,000.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $270,151.20)
  assertion (result.habitual_home_reduction_exact = 270151.2)
  assertion (result.life_insurance_reduction = $12,000.00)
  assertion (result.life_insurance_reduction_exact = 12000.0)

#[test]
declaration scope Test_W8IB05_CollateralAge0Years0_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_CollateralAge0Years0_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_CollateralAge64Years2_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_CollateralAge64Years2_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_CollateralAge65Years2_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_CollateralAge65Years2_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $10,000.00)
  assertion (result.habitual_home_reduction_exact = 10000.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_CollateralAge66Years0_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_CollateralAge66Years0_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_CollateralAge66Years1_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_CollateralAge66Years1_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 1
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_CollateralAge66Years2_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_CollateralAge66Years2_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $10,000.00)
  assertion (result.habitual_home_reduction_exact = 10000.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_CollateralAge66Years3_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_CollateralAge66Years3_Oracle:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 3
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $10,000.00)
  assertion (result.habitual_home_reduction_exact = 10000.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_OtherBeneficiary_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_OtherBeneficiary_Oracle:
  definition result.habitual_home_value equals $8,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $25,000.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
  assertion (result.life_insurance_reduction = $25,000.00)
  assertion (result.life_insurance_reduction_exact = 25000.0)

#[test]
declaration scope Test_W8IB05_RetentionBreach_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_RetentionBreach_Oracle:
  definition result.habitual_home_value equals $40,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals false
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $5,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
  assertion (result.life_insurance_reduction = $5,000.00)
  assertion (result.life_insurance_reduction_exact = 5000.0)

#[test]
declaration scope Test_W8IB05_Consolidation_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_Consolidation_Oracle:
  definition result.habitual_home_value equals $85,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals true
  definition result.previous_usufruct_relief equals $32,000.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $32,000.00)
  assertion (result.habitual_home_reduction_exact = 32000.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_BareOwnership_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_BareOwnership_Oracle:
  definition result.habitual_home_value equals $85,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $32,000.00
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $85,000.00)
  assertion (result.habitual_home_reduction_exact = 85000.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_TransitionalOnly_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_TransitionalOnly_Oracle:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $14,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals true
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB05_ExceptionalWithTransitional_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_ExceptionalWithTransitional_Oracle:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $14,000.00
  definition result.exceptional_life_insurance equals $23,000.00
  definition result.transitional_insurance_relief_applies equals true
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
  assertion (result.life_insurance_reduction = $23,000.00)
  assertion (result.life_insurance_reduction_exact = 23000.0)

#[test]
declaration scope Test_W8IB05_OrdinaryAndExceptional_Oracle:
  result scope Isd_illes_balears_inheritance_home.BalearicIslandsIsdInheritanceHome

scope Test_W8IB05_OrdinaryAndExceptional_Oracle:
  definition result.habitual_home_value equals $100.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.retained_or_death equals true
  definition result.usufruct_consolidation equals false
  definition result.previous_usufruct_relief equals $0.00
  definition result.eligible_life_insurance equals $17,000.00
  definition result.exceptional_life_insurance equals $23,000.00
  definition result.transitional_insurance_relief_applies equals false
  assertion (result.habitual_home_reduction = $100.00)
  assertion (result.habitual_home_reduction_exact = 100.0)
  assertion (result.life_insurance_reduction = $35,000.00)
  assertion (result.life_insurance_reduction_exact = 35000.0)
```
