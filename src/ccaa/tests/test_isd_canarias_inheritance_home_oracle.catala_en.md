> Using Isd_canarias_inheritance_home

# W8-CA-05 · Oracle · Sucesiones · vivienda y prorrateo

BOC-j-2009-90008, arts. 22 ter. ADR 083, §§ 1, 2 y 7.

El 99 % se aplica al valor individual. Sólo el tope de 200.000 € se prorratea. Para el colateral se exigen más de 65 años y al menos dos de convivencia. La vivienda con anexos, la residencia previa al centro y la permanencia quinquenal llegan acreditadas.

## Tope íntegro, reparto y vía estatal

```catala
#[test]
declaration scope Test_W8_CA_05_Zero_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Zero_Oracle:
  definition result.habitual_home_value equals $0.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8_CA_05_Cent_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Cent_Oracle:
  definition result.habitual_home_value equals $0.01
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.01

#[test]
declaration scope Test_W8_CA_05_BelowCap_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_BelowCap_Oracle:
  definition result.habitual_home_value equals $199,999.99
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $197,999.99

#[test]
declaration scope Test_W8_CA_05_Cap_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Cap_Oracle:
  definition result.habitual_home_value equals $200,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $198,000.00

#[test]
declaration scope Test_W8_CA_05_AboveCap_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_AboveCap_Oracle:
  definition result.habitual_home_value equals $200,000.01
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $198,000.01

#[test]
declaration scope Test_W8_CA_05_BelowCut_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_BelowCut_Oracle:
  definition result.habitual_home_value equals $202,020.19
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $199,999.99

#[test]
declaration scope Test_W8_CA_05_Cut_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Cut_Oracle:
  definition result.habitual_home_value equals $202,020.20
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $200,000.00

#[test]
declaration scope Test_W8_CA_05_AboveCut_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_AboveCut_Oracle:
  definition result.habitual_home_value equals $202,020.21
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $200,000.00

# Rectificación de un céntimo del valor individual.
#[test]
declaration scope Test_W8_CA_05_AdjustedHome_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_AdjustedHome_Oracle:
  definition result.habitual_home_value equals ($100,000.00 + (-$0.01))
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $98,999.99

#[test]
declaration scope Test_W8_CA_05_Quarter_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Quarter_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 0.25
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $50,000.00

#[test]
declaration scope Test_W8_CA_05_QuarterBelowLimit_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_QuarterBelowLimit_Oracle:
  definition result.habitual_home_value equals $40,000.00
  definition result.home_share equals 0.25
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $39,600.00

#[test]
declaration scope Test_W8_CA_05_StateHigher_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_StateHigher_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 0.25
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $95,000.00
  assertion result.habitual_home_reduction = $95,000.00

#[test]
declaration scope Test_W8_CA_05_Ascendant_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Ascendant_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $95,000.00
  assertion result.habitual_home_reduction = $95,000.00

#[test]
declaration scope Test_W8_CA_05_NonLocal_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_NonLocal_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals false
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

# Última vivienda antes del centro, con trastero y una plaza disponibles.
#[test]
declaration scope Test_W8_CA_05_PriorResidence_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_PriorResidence_Oracle:
  definition result.habitual_home_value equals $120,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $118,800.00

# Se acredita fallecimiento del adquirente dentro del quinquenio.
#[test]
declaration scope Test_W8_CA_05_DeathBeforeFiveYears_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_DeathBeforeFiveYears_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $99,000.00

#[test]
declaration scope Test_W8_CA_05_EarlySale_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_EarlySale_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals false
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00
```

## Colateral y convivencia inmediatamente anterior

```catala
#[test]
declaration scope Test_W8_CA_05_Age64_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Age64_Oracle:
  definition result.habitual_home_value equals $100,000.00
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
declaration scope Test_W8_CA_05_Age65_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Age65_Oracle:
  definition result.habitual_home_value equals $100,000.00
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
declaration scope Test_W8_CA_05_Age66_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Age66_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $99,000.00

#[test]
declaration scope Test_W8_CA_05_Years0_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Years0_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 67
  definition result.cohabitation_years equals 0
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8_CA_05_Years1_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Years1_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 67
  definition result.cohabitation_years equals 1
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $0.00

#[test]
declaration scope Test_W8_CA_05_Years2_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Years2_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 67
  definition result.cohabitation_years equals 2
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $99,000.00

#[test]
declaration scope Test_W8_CA_05_Years3_Oracle:
  output result scope Isd_canarias_inheritance_home.IsdCanariasInheritanceHome
scope Test_W8_CA_05_Years3_Oracle:
  definition result.habitual_home_value equals $100,000.00
  definition result.home_share equals 1.0
  definition result.spouse_descendant_or_adopted equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 67
  definition result.cohabitation_years equals 3
  definition result.qualifying_local_home equals true
  definition result.home_retention_met equals true
  definition result.state_home_reduction equals $0.00
  assertion result.habitual_home_reduction = $99,000.00
```
