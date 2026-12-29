> Module Isd_asturias_inheritance_bonus
> Using Fiscal_types

```catala-metadata
declaration scope IsdAsturiasInheritanceBonus:
  input current_tax_exact content decimal
  input state_deductions content money
  input other_regional_deductions content money
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input preexisting_wealth content money
  output regional_bonus_amount content money
  output net_tax content money
```

###### Artículo 23. Bonificación para contribuyentes discapacitados aplicable en transmisiones mortis causa.

En las adquisiciones mortis causa por contribuyentes con discapacidad con un grado de minusvalía reconocido igual o superior al 65 %, de acuerdo con el baremo al que se refiere el artículo 148 del Texto Refundido de la Ley General de la Seguridad Social, aprobado por Real Decreto Legislativo 1/1994, de 20 de junio, se aplicará una bonificación del 100 % de la cuota que resulte después de aplicar las deducciones estatales y autonómicas que, en su caso, resulten aplicables, siempre que el patrimonio preexistente del heredero no sea superior a 402.678,11 euros.

```catala
scope IsdAsturiasInheritanceBonus:
  assertion current_tax_exact >= 0.0
  assertion state_deductions >= $0 and other_regional_deductions >= $0

  label no_bonus
  definition regional_bonus_amount equals $0
  exception no_bonus
  definition regional_bonus_amount
  under condition taxpayer_disability_level = AtLeast65 and preexisting_wealth <= $402,678.11
  consequence equals
    money of (Decimal.max of 0.0,
      (current_tax_exact - (decimal of state_deductions) - (decimal of other_regional_deductions)))

  label ordinary_balance
  definition net_tax equals
    money of (Decimal.max of 0.0,
      (current_tax_exact - (decimal of state_deductions) - (decimal of other_regional_deductions)))
  exception ordinary_balance
  definition net_tax
  under condition taxpayer_disability_level = AtLeast65 and preexisting_wealth <= $402,678.11
  consequence equals $0
```
