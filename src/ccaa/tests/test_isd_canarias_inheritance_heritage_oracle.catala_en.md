> Using Isd_canarias_inheritance_heritage

# W8-CA-06 · Oracle · Sucesiones · patrimonio histórico o natural

BOC-j-2009-90008, arts. 23, 23 bis. ADR 083, §§ 1, 2 y 7.

El 97 % se contrasta separadamente para cada clase de bien. El mantenimiento de cinco años incluye la dispensa por fallecimiento. La adquisición pública canaria conserva el beneficio aunque falte permanencia.

## Protección cultural y espacio natural

```catala
#[test]
declaration scope Test_W8_CA_06_Zero_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_Zero_Oracle:
  definition result.reduction_base equals $0.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_W8_CA_06_Cent_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_Cent_Oracle:
  definition result.reduction_base equals $0.01
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.01
  assertion result.natural_reduction = $0.00

# Rectificación de un céntimo en el valor neto.
#[test]
declaration scope Test_W8_CA_06_AdjustedValue_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_AdjustedValue_Oracle:
  definition result.reduction_base equals ($1,000.00 + (-$0.01))
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $969.99
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_W8_CA_06_Unprotected_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_Unprotected_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals false
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_W8_CA_06_Historic_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_Historic_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $970.00
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_W8_CA_06_HistoricSale_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_HistoricSale_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals false
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_W8_CA_06_HistoricPublic_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_HistoricPublic_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals false
  definition result.acquired_by_local_public_body equals true
  assertion result.cultural_reduction = $970.00
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_W8_CA_06_HistoricUnrelated_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_HistoricUnrelated_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_W8_CA_06_Natural_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_Natural_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals false
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $970.00

#[test]
declaration scope Test_W8_CA_06_NaturalSale_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_NaturalSale_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals false
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals false
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_W8_CA_06_NaturalPublic_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_NaturalPublic_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals false
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals false
  definition result.acquired_by_local_public_body equals true
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $970.00

#[test]
declaration scope Test_W8_CA_06_NaturalUnrelated_Oracle:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage
scope Test_W8_CA_06_NaturalUnrelated_Oracle:
  definition result.reduction_base equals $1,000.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.protected_cultural_asset equals false
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $0.00
```
