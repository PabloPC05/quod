> Using Isd_cantabria_multiplier
> Using Isd_state_tariff_and_tax

# W8-CB-05 · Pruebas del Coder

```catala
#[test]
declaration scope CB5_GroupINegative0_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupINegative0_01:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals -$0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $333.33
```

```catala
#[test]
declaration scope CB5_GroupI0:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI0:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $333.33
```

```catala
#[test]
declaration scope CB5_GroupI0_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI0_01:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $333.33
```

```catala
#[test]
declaration scope CB5_GroupI402999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI402999_99:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $333.33
```

```catala
#[test]
declaration scope CB5_GroupI403000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI403000:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $403,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $333.33
```

```catala
#[test]
declaration scope CB5_GroupI403000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI403000_01:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $403,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $49.99
  assertion result.theoretical_tax_liability = $1,000.01
  assertion result.tax_liability = $333.34
```

```catala
#[test]
declaration scope CB5_GroupI2006999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI2006999_99:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,006,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $350.00
```

```catala
#[test]
declaration scope CB5_GroupI2007000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI2007000:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $350.00
```

```catala
#[test]
declaration scope CB5_GroupI2007000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI2007000_01:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $49.99
  assertion result.theoretical_tax_liability = $1,050.01
  assertion result.tax_liability = $350.00
```

```catala
#[test]
declaration scope CB5_GroupI4019999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI4019999_99:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,019,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,100.00
  assertion result.tax_liability = $366.67
```

```catala
#[test]
declaration scope CB5_GroupI4020000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI4020000:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,100.00
  assertion result.tax_liability = $366.67
```

```catala
#[test]
declaration scope CB5_GroupI4020000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupI4020000_01:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $1,200.00
  assertion result.excess_reduction = $99.99
  assertion result.theoretical_tax_liability = $1,100.01
  assertion result.tax_liability = $366.67
```

```catala
#[test]
declaration scope CB5_GroupIINegative0_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIINegative0_01:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals -$0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $333.33
```

```catala
#[test]
declaration scope CB5_GroupII0:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII0:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $333.33
```

```catala
#[test]
declaration scope CB5_GroupII0_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII0_01:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $333.33
```

```catala
#[test]
declaration scope CB5_GroupII402999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII402999_99:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $402,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $333.33
```

```catala
#[test]
declaration scope CB5_GroupII403000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII403000:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $333.33
```

```catala
#[test]
declaration scope CB5_GroupII403000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII403000_01:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $49.99
  assertion result.theoretical_tax_liability = $1,000.01
  assertion result.tax_liability = $333.34
```

```catala
#[test]
declaration scope CB5_GroupII2006999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII2006999_99:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,006,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $350.00
```

```catala
#[test]
declaration scope CB5_GroupII2007000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII2007000:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,007,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $350.00
```

```catala
#[test]
declaration scope CB5_GroupII2007000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII2007000_01:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,007,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $49.99
  assertion result.theoretical_tax_liability = $1,050.01
  assertion result.tax_liability = $350.00
```

```catala
#[test]
declaration scope CB5_GroupII4019999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII4019999_99:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,019,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,100.00
  assertion result.tax_liability = $366.67
```

```catala
#[test]
declaration scope CB5_GroupII4020000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII4020000:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,020,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,100.00
  assertion result.tax_liability = $366.67
```

```catala
#[test]
declaration scope CB5_GroupII4020000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupII4020000_01:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,020,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $1,200.00
  assertion result.excess_reduction = $99.99
  assertion result.theoretical_tax_liability = $1,100.01
  assertion result.tax_liability = $366.67
```

```catala
#[test]
declaration scope CB5_GroupIIINegative0_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIIINegative0_01:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals -$0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,588.20
  assertion result.tax_liability = $529.40
```

```catala
#[test]
declaration scope CB5_GroupIII0:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII0:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,588.20
  assertion result.tax_liability = $529.40
```

```catala
#[test]
declaration scope CB5_GroupIII0_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII0_01:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,588.20
  assertion result.tax_liability = $529.40
```

```catala
#[test]
declaration scope CB5_GroupIII402999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII402999_99:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,588.20
  assertion result.tax_liability = $529.40
```

```catala
#[test]
declaration scope CB5_GroupIII403000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII403000:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,588.20
  assertion result.tax_liability = $529.40
```

```catala
#[test]
declaration scope CB5_GroupIII403000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII403000_01:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $79.39
  assertion result.theoretical_tax_liability = $1,588.21
  assertion result.tax_liability = $529.40
```

```catala
#[test]
declaration scope CB5_GroupIII2006999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII2006999_99:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,006,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,667.60
  assertion result.tax_liability = $555.87
```

```catala
#[test]
declaration scope CB5_GroupIII2007000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII2007000:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,667.60
  assertion result.tax_liability = $555.87
```

```catala
#[test]
declaration scope CB5_GroupIII2007000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII2007000_01:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $1,747.10
  assertion result.excess_reduction = $79.49
  assertion result.theoretical_tax_liability = $1,667.61
  assertion result.tax_liability = $555.87
```

```catala
#[test]
declaration scope CB5_GroupIII4019999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII4019999_99:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,019,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $1,747.10
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,747.10
  assertion result.tax_liability = $582.37
```

```catala
#[test]
declaration scope CB5_GroupIII4020000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII4020000:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $1,747.10
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,747.10
  assertion result.tax_liability = $582.37
```

```catala
#[test]
declaration scope CB5_GroupIII4020000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIII4020000_01:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_with_multiplier = $1,905.90
  assertion result.excess_reduction = $158.79
  assertion result.theoretical_tax_liability = $1,747.11
  assertion result.tax_liability = $582.37
```

```catala
#[test]
declaration scope CB5_GroupIVNegative0_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIVNegative0_01:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals -$0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $2,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,000.00
  assertion result.tax_liability = $666.67
```

```catala
#[test]
declaration scope CB5_GroupIV0:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV0:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $2,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,000.00
  assertion result.tax_liability = $666.67
```

```catala
#[test]
declaration scope CB5_GroupIV0_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV0_01:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $2,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,000.00
  assertion result.tax_liability = $666.67
```

```catala
#[test]
declaration scope CB5_GroupIV402999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV402999_99:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $2,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,000.00
  assertion result.tax_liability = $666.67
```

```catala
#[test]
declaration scope CB5_GroupIV403000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV403000:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $403,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $2,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,000.00
  assertion result.tax_liability = $666.67
```

```catala
#[test]
declaration scope CB5_GroupIV403000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV403000_01:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $403,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $2,100.00
  assertion result.excess_reduction = $99.99
  assertion result.theoretical_tax_liability = $2,000.01
  assertion result.tax_liability = $666.67
```

```catala
#[test]
declaration scope CB5_GroupIV2006999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV2006999_99:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,006,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $2,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,100.00
  assertion result.tax_liability = $700.00
```

```catala
#[test]
declaration scope CB5_GroupIV2007000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV2007000:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $2,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,100.00
  assertion result.tax_liability = $700.00
```

```catala
#[test]
declaration scope CB5_GroupIV2007000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV2007000_01:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $2,200.00
  assertion result.excess_reduction = $99.99
  assertion result.theoretical_tax_liability = $2,100.01
  assertion result.tax_liability = $700.00
```

```catala
#[test]
declaration scope CB5_GroupIV4019999_99:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV4019999_99:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,019,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $2,200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,200.00
  assertion result.tax_liability = $733.33
```

```catala
#[test]
declaration scope CB5_GroupIV4020000:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV4020000:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $2,200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,200.00
  assertion result.tax_liability = $733.33
```

```catala
#[test]
declaration scope CB5_GroupIV4020000_01:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_GroupIV4020000_01:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_with_multiplier = $2,400.00
  assertion result.excess_reduction = $199.99
  assertion result.theoretical_tax_liability = $2,200.01
  assertion result.tax_liability = $733.34
```

```catala
#[test]
declaration scope CB5_Unknown:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_Unknown:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $403,001.00
  definition result.unknown_heirs equals true
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_with_multiplier = $2,400.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,400.00
  assertion result.tax_liability = $800.00
```

```catala
#[test]
declaration scope CB5_ZeroDivisor:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_ZeroDivisor:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope CB5_FullCorrection:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_FullCorrection:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,050.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $350.00
```

```catala
#[test]
declaration scope CB5_NoCorrection:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_NoCorrection:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,051.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $350.00
```

```catala
#[test]
declaration scope CB5_FractionalCent:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_FractionalCent:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,001.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $2.00
  definition result.gross_tax equals $3.15
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $5.25
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $5.25
  assertion result.tax_liability = $2.63
```

```catala
#[test]
declaration scope CB5_NegativeGross:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope CB5_NegativeGross:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals -$1.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $0.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $0.00
  assertion result.tax_liability = $0.00
```
