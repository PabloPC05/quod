> Using Isd_asturias_inheritance_bonus
> Using Fiscal_types

# W8-AS-11 · ISD 2026 · Principado de Asturias · Sucesiones · discapacidad

Oracle independiente. BOE-A-2015-945, 23. ADR 083 §§1, 2 y 4.

Con discapacidad reconocida desde el 65 % y patrimonio hasta 402.678,11 €, la bonificación agota el saldo tras las dos deducciones. Se contrasta el destino del saldo al céntimo a ambos lados de los límites.

## Artículo 23 · bonificación del 100 % tras deducciones

```catala
#[test]
declaration scope Test_W8AS11_WealthZero_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_WealthZero_Oracle:
  # 1.000 − 125,25 − 74,75 = 800.
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0.00
  assertion result.regional_bonus_amount = $800.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_WealthBelow_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_WealthBelow_Oracle:
  # 1.000 − 125,25 − 74,75 = 800.
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.10
  assertion result.regional_bonus_amount = $800.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_WealthAt_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_WealthAt_Oracle:
  # 1.000 − 125,25 − 74,75 = 800.
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $800.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_WealthAbove_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_WealthAbove_Oracle:
  # 1.000 − 125,25 − 74,75 = 800.
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.12
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $800.00
```

```catala
#[test]
declaration scope Test_W8AS11_Disability0_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_Disability0_Oracle:
  # Discapacidad acreditada del 0 % en la banda indicada.
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $800.00
```

```catala
#[test]
declaration scope Test_W8AS11_Disability64_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_Disability64_Oracle:
  # Discapacidad acreditada del 64 % en la banda indicada.
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $800.00
```

```catala
#[test]
declaration scope Test_W8AS11_Disability65_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_Disability65_Oracle:
  # Discapacidad acreditada del 65 % en la banda indicada.
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $800.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_Disability66_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_Disability66_Oracle:
  # Discapacidad acreditada del 66 % en la banda indicada.
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $800.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_Neither_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_Neither_Oracle:
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.12
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $800.00
```

```catala
#[test]
declaration scope Test_W8AS11_NoDeductions_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_NoDeductions_Oracle:
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $0.00
  definition result.other_regional_deductions equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $1,000.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_OnlyState_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_OnlyState_Oracle:
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $874.75
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_OnlyRegional_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_OnlyRegional_Oracle:
  definition result.current_tax_exact equals 1000.00
  definition result.state_deductions equals $0.00
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $925.25
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_Zero_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_Zero_Oracle:
  definition result.current_tax_exact equals 0.0
  definition result.state_deductions equals $0.00
  definition result.other_regional_deductions equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_Cent_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_Cent_Oracle:
  definition result.current_tax_exact equals 0.01
  definition result.state_deductions equals $0.00
  definition result.other_regional_deductions equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_NegativeBalance_Oracle:
  internal deductions content money
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_NegativeBalance_Oracle:
  # Una minoración de un céntimo deja la cuota por debajo de las deducciones.
  definition deductions equals $125.25 + $74.75
  definition result.current_tax_exact equals 199.99
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals deductions - $125.25
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion ($199.99 - deductions) = -$0.01
```

```catala
#[test]
declaration scope Test_W8AS11_Exhausted_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_Exhausted_Oracle:
  definition result.current_tax_exact equals 200.0
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_ResidualCent_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_ResidualCent_Oracle:
  definition result.current_tax_exact equals 200.01
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_ResidualHalfCent_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_ResidualHalfCent_Oracle:
  definition result.current_tax_exact equals 200.005
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_NetHalfCent_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_NetHalfCent_Oracle:
  definition result.current_tax_exact equals 200.005
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.01
```

```catala
#[test]
declaration scope Test_W8AS11_ResidualSubCent_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_ResidualSubCent_Oracle:
  definition result.current_tax_exact equals 200.0049
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS11_StateExhausts_Oracle:
  output result scope Isd_asturias_inheritance_bonus.IsdAsturiasInheritanceBonus

scope Test_W8AS11_StateExhausts_Oracle:
  definition result.current_tax_exact equals 100.00
  definition result.state_deductions equals $125.25
  definition result.other_regional_deductions equals $74.75
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.11
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```
