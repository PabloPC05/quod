> Using Isd_asturias_inheritance_bonus
> Using Fiscal_types

# W8-AS-11 · Pruebas del Coder

## IsdAsturiasInheritanceBonus

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As11RejectNegativeDeduction`.

```catala
declaration scope As11RejectNegativeDeduction:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11RejectNegativeDeduction:
  definition result.current_tax_exact equals 100.005
  definition result.state_deductions equals -$0.01
  definition result.other_regional_deductions equals $20.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
```

```catala
#[test]
declaration scope As11Zero:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11Zero:
  definition result.current_tax_exact equals 0.0
  definition result.state_deductions equals $0.00
  definition result.other_regional_deductions equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope As11Cent:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11Cent:
  definition result.current_tax_exact equals 0.01
  definition result.state_deductions equals $0.00
  definition result.other_regional_deductions equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope As11DeductionCent:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11DeductionCent:
  definition result.current_tax_exact equals 100.005
  definition result.state_deductions equals $0.01
  definition result.other_regional_deductions equals $20.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope As11Full:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11Full:
  definition result.current_tax_exact equals 100.005
  definition result.state_deductions equals $10.00
  definition result.other_regional_deductions equals $20.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  assertion result.regional_bonus_amount = $70.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope As11WealthBelow:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11WealthBelow:
  definition result.current_tax_exact equals 100.005
  definition result.state_deductions equals $10.00
  definition result.other_regional_deductions equals $20.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.10
  assertion result.regional_bonus_amount = $70.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope As11WealthAt:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11WealthAt:
  definition result.current_tax_exact equals 100.005
  definition result.state_deductions equals $10.00
  definition result.other_regional_deductions equals $20.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $70.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope As11WealthAbove:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11WealthAbove:
  definition result.current_tax_exact equals 100.005
  definition result.state_deductions equals $10.00
  definition result.other_regional_deductions equals $20.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.12
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $70.01
```

```catala
#[test]
declaration scope As11DisabilityNone:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11DisabilityNone:
  definition result.current_tax_exact equals 100.005
  definition result.state_deductions equals $10.00
  definition result.other_regional_deductions equals $20.00
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $70.01
```

```catala
#[test]
declaration scope As11DisabilityBetween33And65:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11DisabilityBetween33And65:
  definition result.current_tax_exact equals 100.005
  definition result.state_deductions equals $10.00
  definition result.other_regional_deductions equals $20.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $70.01
```

```catala
#[test]
declaration scope As11Exhausted:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11Exhausted:
  definition result.current_tax_exact equals 100.005
  definition result.state_deductions equals $100.00
  definition result.other_regional_deductions equals $20.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope As11Excess:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11Excess:
  definition result.current_tax_exact equals 100.005
  definition result.state_deductions equals $10.00
  definition result.other_regional_deductions equals $100.00
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope As11BelowHalfCent:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope As11BelowHalfCent:
  definition result.current_tax_exact equals 30.0049
  definition result.state_deductions equals $10.00
  definition result.other_regional_deductions equals $20.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```
