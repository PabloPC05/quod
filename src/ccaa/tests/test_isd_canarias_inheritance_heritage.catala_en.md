> Using Isd_canarias_inheritance_heritage

# W8-CA-06 · Coder · ADR 083 · ISD 2026 · Canarias · Sucesiones · patrimonio histórico o natural

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA06_Negative.
declaration scope Reject_CA06_Negative:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Reject_CA06_Negative:
  definition result.reduction_base equals -$0.01
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false

#[test]
declaration scope Test_CA06_Zero:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Test_CA06_Zero:
  definition result.reduction_base equals $0.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_CA06_Cent:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Test_CA06_Cent:
  definition result.reduction_base equals $0.01
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals false
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.01
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_CA06_Natural:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Test_CA06_Natural:
  definition result.reduction_base equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals false
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $97.00

#[test]
declaration scope Test_CA06_BothCandidates:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Test_CA06_BothCandidates:
  definition result.reduction_base equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $97.00
  assertion result.natural_reduction = $97.00

#[test]
declaration scope Test_CA06_PublicBody:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Test_CA06_PublicBody:
  definition result.reduction_base equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals false
  definition result.acquired_by_local_public_body equals true
  assertion result.cultural_reduction = $97.00
  assertion result.natural_reduction = $97.00

#[test]
declaration scope Test_CA06_Alienated:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Test_CA06_Alienated:
  definition result.reduction_base equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals false
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_CA06_Unrelated:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Test_CA06_Unrelated:
  definition result.reduction_base equals $100.00
  definition result.spouse_descendant_or_adopted equals false
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals true
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $0.00

# Fronteras de los hechos que el expediente entrega ya calificados (ADR 083 §§1–2).

#[test]
declaration scope Test_CA06_RetentionBefore:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Test_CA06_RetentionBefore:
  definition result.reduction_base equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals
    |2031-06-29| >= (Date.add_round_down of |2026-06-30|, 5 year)
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $0.00
  assertion result.natural_reduction = $0.00

#[test]
declaration scope Test_CA06_RetentionAt:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Test_CA06_RetentionAt:
  definition result.reduction_base equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals
    |2031-06-30| >= (Date.add_round_down of |2026-06-30|, 5 year)
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $97.00
  assertion result.natural_reduction = $97.00

#[test]
declaration scope Test_CA06_RetentionAfter:
  output result scope Isd_canarias_inheritance_heritage.IsdCanariasInheritanceHeritage

scope Test_CA06_RetentionAfter:
  definition result.reduction_base equals $100.00
  definition result.spouse_descendant_or_adopted equals true
  definition result.protected_cultural_asset equals true
  definition result.qualifying_natural_land equals true
  definition result.retention_met equals
    |2031-07-01| >= (Date.add_round_down of |2026-06-30|, 5 year)
  definition result.acquired_by_local_public_body equals false
  assertion result.cultural_reduction = $97.00
  assertion result.natural_reduction = $97.00
```
