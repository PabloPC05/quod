> Using Isd_asturias_inheritance_personal
> Using Isd_state_tariff_and_tax

# W8-AS-02 · Pruebas del Coder

## IsdAsturiasInheritanceHome

```catala
#[test]
declaration scope As02Zero:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Zero:
  definition result.habitual_home_value equals $0.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $0.00
  assertion result.home_rate = 99%
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope As02Cent:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Cent:
  definition result.habitual_home_value equals $0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $0.01
  assertion result.home_rate = 99%
  assertion result.habitual_home_reduction = $0.01
```

```catala
#[test]
declaration scope As02Whole90000Below:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole90000Below:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $89,999.99
  assertion result.home_rate = 99%
  assertion result.habitual_home_reduction = $9,900.00
```

```catala
#[test]
declaration scope As02Whole90000At:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole90000At:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.00
  assertion result.home_rate = 99%
  assertion result.habitual_home_reduction = $9,900.00
```

```catala
#[test]
declaration scope As02Whole90000Above:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole90000Above:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $90,000.01
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $9,800.00
```

```catala
#[test]
declaration scope As02Whole120000Below:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole120000Below:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $119,999.99
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $9,800.00
```

```catala
#[test]
declaration scope As02Whole120000At:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole120000At:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $120,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $9,800.00
```

```catala
#[test]
declaration scope As02Whole120000Above:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole120000Above:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $120,000.01
  assertion result.home_rate = 97%
  assertion result.habitual_home_reduction = $9,700.00
```

```catala
#[test]
declaration scope As02Whole180000Below:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole180000Below:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $179,999.99
  assertion result.home_rate = 97%
  assertion result.habitual_home_reduction = $9,700.00
```

```catala
#[test]
declaration scope As02Whole180000At:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole180000At:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $180,000.00
  assertion result.home_rate = 97%
  assertion result.habitual_home_reduction = $9,700.00
```

```catala
#[test]
declaration scope As02Whole180000Above:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole180000Above:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $180,000.01
  assertion result.home_rate = 96%
  assertion result.habitual_home_reduction = $9,600.00
```

```catala
#[test]
declaration scope As02Whole240000Below:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole240000Below:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $239,999.99
  assertion result.home_rate = 96%
  assertion result.habitual_home_reduction = $9,600.00
```

```catala
#[test]
declaration scope As02Whole240000At:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole240000At:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $240,000.00
  assertion result.home_rate = 96%
  assertion result.habitual_home_reduction = $9,600.00
```

```catala
#[test]
declaration scope As02Whole240000Above:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Whole240000Above:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $240,000.01
  assertion result.home_rate = 95%
  assertion result.habitual_home_reduction = $9,500.00
```

```catala
#[test]
declaration scope As02Share12260647Below:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12260647Below:
  definition result.habitual_home_value equals $122,606.46
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $150,000.00
  assertion result.home_rate = 97%
  assertion result.habitual_home_reduction = $118,928.27
```

```catala
#[test]
declaration scope As02Share12260647At:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12260647At:
  definition result.habitual_home_value equals $122,606.47
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $150,000.00
  assertion result.home_rate = 97%
  assertion result.habitual_home_reduction = $118,928.28
```

```catala
#[test]
declaration scope As02Share12260647Above:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12260647Above:
  definition result.habitual_home_value equals $122,606.48
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $150,000.00
  assertion result.home_rate = 97%
  assertion result.habitual_home_reduction = $118,928.29
```

```catala
#[test]
declaration scope As02Share12639842Below:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12639842Below:
  definition result.habitual_home_value equals $126,398.41
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $150,000.00
  assertion result.home_rate = 97%
  assertion result.habitual_home_reduction = $122,606.46
```

```catala
#[test]
declaration scope As02Share12639842At:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12639842At:
  definition result.habitual_home_value equals $126,398.42
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $150,000.00
  assertion result.home_rate = 97%
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope As02Share12639842Above:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12639842Above:
  definition result.habitual_home_value equals $126,398.43
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $150,000.00
  assertion result.home_rate = 97%
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope As02Share12771507Below:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12771507Below:
  definition result.habitual_home_value equals $127,715.06
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $200,000.00
  assertion result.home_rate = 96%
  assertion result.habitual_home_reduction = $122,606.46
```

```catala
#[test]
declaration scope As02Share12771507At:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12771507At:
  definition result.habitual_home_value equals $127,715.07
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $200,000.00
  assertion result.home_rate = 96%
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope As02Share12771507Above:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12771507Above:
  definition result.habitual_home_value equals $127,715.08
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $200,000.00
  assertion result.home_rate = 96%
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope As02Share12905944Below:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12905944Below:
  definition result.habitual_home_value equals $129,059.43
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $250,000.00
  assertion result.home_rate = 95%
  assertion result.habitual_home_reduction = $122,606.46
```

```catala
#[test]
declaration scope As02Share12905944At:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12905944At:
  definition result.habitual_home_value equals $129,059.44
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $250,000.00
  assertion result.home_rate = 95%
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope As02Share12905944Above:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Share12905944Above:
  definition result.habitual_home_value equals $129,059.45
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $250,000.00
  assertion result.home_rate = 95%
  assertion result.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope As02CollateralAge0:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02CollateralAge0:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope As02CollateralAge64:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02CollateralAge64:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope As02CollateralAge65:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02CollateralAge65:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope As02CollateralAge66:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02CollateralAge66:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $9,800.00
```

```catala
#[test]
declaration scope As02Cohabitation0:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Cohabitation0:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope As02Cohabitation1:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Cohabitation1:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope As02Cohabitation2:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Cohabitation2:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $9,800.00
```

```catala
#[test]
declaration scope As02Cohabitation3:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Cohabitation3:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $9,800.00
```

El expediente acredita el plazo de tres años desde el fallecimiento o la dispensa por muerte.
Los casos siguientes reciben el resultado de esa comprobación.

```catala
#[test]
declaration scope As02ThreeYearsMet:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02ThreeYearsMet:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $9,800.00
```

```catala
#[test]
declaration scope As02DeathWithinThreeYears:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02DeathWithinThreeYears:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 50
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $9,800.00
```

```catala
#[test]
declaration scope As02NoRetention:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02NoRetention:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals false
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $0.00
```

```catala
#[test]
declaration scope As02Unrelated:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02Unrelated:
  definition result.habitual_home_value equals $10,000.00
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
  assertion result.home_rate = 98%
  assertion result.habitual_home_reduction = $0.00
```

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As02RejectNegativeHome`.

```catala
declaration scope As02RejectNegativeHome:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceHome

scope As02RejectNegativeHome:
  definition result.habitual_home_value equals -$0.01
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.whole_home_value equals $100,000.00
```

## IsdAsturiasInheritanceBase

```catala
#[test]
declaration scope As02Base0Below:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope As02Base0Below:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope As02Base0At:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope As02Base0At:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope As02Base0Above:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope As02Base0Above:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope As02Base300000Below:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope As02Base300000Below:
  definition result.taxable_base equals $299,999.99
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope As02Base300000At:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope As02Base300000At:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
```

```catala
#[test]
declaration scope As02Base300000Above:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope As02Base300000Above:
  definition result.taxable_base equals $300,000.01
  definition result.relationship_group equals GroupII
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.01
```

```catala
#[test]
declaration scope As02Compatible:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope As02Compatible:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupI
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $1,000.00
  definition result.life_insurance_reduction equals $2,000.00
  definition result.habitual_home_reduction equals $3,000.00
  definition result.family_business_reduction equals $4,000.00
  definition result.other_compatible_reductions equals $5,000.00
  assertion result.relationship_reduction = $300,000.00
  assertion result.reduced_taxable_base = $85,000.00
```

```catala
#[test]
declaration scope As02StateOnly:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope As02StateOnly:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupIII
  definition result.state_relationship_reduction equals $7,993.46
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $7,993.46
  assertion result.reduced_taxable_base = $392,006.54
```

```catala
#[test]
declaration scope As02NoKinship:
  output result scope Isd_asturias_inheritance_personal.IsdAsturiasInheritanceBase

scope As02NoKinship:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupIV
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  definition result.life_insurance_reduction equals $0.00
  definition result.habitual_home_reduction equals $0.00
  definition result.family_business_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.reduced_taxable_base = $400,000.00
```
