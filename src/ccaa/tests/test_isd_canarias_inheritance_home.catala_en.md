> Using Isd_canarias_inheritance_home

# W8-CA-05 · Coder · ADR 083 · ISD 2026 · Canarias · Sucesiones · vivienda y prorrateo

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA05_Negative.
declaration scope Reject_CA05_Negative:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Reject_CA05_Negative:
  definition result.habitual_home_value equals -$0.01
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00

#[test]
declaration scope Test_CA05_Zero:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Zero:
  definition result.habitual_home_value equals $0.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_Cent:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Cent:
  definition result.habitual_home_value equals $0.01
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.01

#[test]
declaration scope Test_CA05_Value200000Zero:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Value200000Zero:
  definition result.habitual_home_value equals $0.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_Value200000Below:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Value200000Below:
  definition result.habitual_home_value equals $199,999.99
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $197,999.99

#[test]
declaration scope Test_CA05_Value200000At:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Value200000At:
  definition result.habitual_home_value equals $200,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $198,000.00

#[test]
declaration scope Test_CA05_Value200000Above:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Value200000Above:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $198,000.01

#[test]
declaration scope Test_CA05_Value202020_20Zero:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Value202020_20Zero:
  definition result.habitual_home_value equals $0.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_Value202020_20Below:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Value202020_20Below:
  definition result.habitual_home_value equals $202,020.19
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $199,999.99

#[test]
declaration scope Test_CA05_Value202020_20At:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Value202020_20At:
  definition result.habitual_home_value equals $202,020.20
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $200,000.00

#[test]
declaration scope Test_CA05_Value202020_20Above:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Value202020_20Above:
  definition result.habitual_home_value equals $202,020.21
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $200,000.00

#[test]
declaration scope Test_CA05_HalfLimit:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_HalfLimit:
  definition result.habitual_home_value equals $180,000.00
  definition result.home_share equals 50%
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $100,000.00

#[test]
declaration scope Test_CA05_Collateral0Years2:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Collateral0Years2:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 2
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_Collateral64Years2:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Collateral64Years2:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_Collateral65Years2:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Collateral65Years2:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_Collateral66Years0:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Collateral66Years0:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_Collateral66Years1:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Collateral66Years1:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 1
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_Collateral66Years2:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Collateral66Years2:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $99.00

#[test]
declaration scope Test_CA05_Collateral66Years3:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_Collateral66Years3:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 3
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $99.00

#[test]
declaration scope Test_CA05_AscendantState:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_AscendantState:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $95.00
  assertion result.habitual_home_reduction = $95.00

#[test]
declaration scope Test_CA05_NotLocal:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_NotLocal:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals false
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_NoRetention:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_NoRetention:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals false
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_PreferState:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_PreferState:
  definition result.habitual_home_value equals $120,000.00
  definition result.home_share equals 50%
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $110,000.00
  assertion result.habitual_home_reduction = $110,000.00

# Fronteras de los hechos que el expediente entrega ya calificados (ADR 083 §§1–2).

#[test]
declaration scope Test_CA05_RetentionBefore:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_RetentionBefore:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals
    |2031-06-29| >= (Date.add_round_down of |2026-06-30|, 5 year)
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_CA05_RetentionAt:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_RetentionAt:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals
    |2031-06-30| >= (Date.add_round_down of |2026-06-30|, 5 year)
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $99.00

#[test]
declaration scope Test_CA05_RetentionAfter:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome

scope Test_CA05_RetentionAfter:
  definition result.habitual_home_value equals $100.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 40
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals
    |2031-07-01| >= (Date.add_round_down of |2026-06-30|, 5 year)
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $99.00
```
