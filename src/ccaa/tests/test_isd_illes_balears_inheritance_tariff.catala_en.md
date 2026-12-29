> Using Isd_illes_balears_inheritance_tariff
> Using Isd_state_tariff_and_tax
> Using Fiscal_math

# W8-IB-13 · Pruebas del Coder · escala y cuota corregida

Cada céntimo adyacente a un corte conserva la cuota de arranque publicada
en el art. 33 porque ambos marginales son inferiores al 50 %. Para el art. 34
se fija una íntegra de 10.000 € en I y II o de 612 € en III y IV. Al pasar
un céntimo del corte, la cuota corregida solo aumenta ese céntimo.

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_0_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_0_Below:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_0_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_0_At:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_0_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_0_Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_8000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_8000_Below:
  definition result.reduced_taxable_base equals $7,999.99
  definition result.theoretical_taxable_base equals $7,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,040.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_8000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_8000_At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,040.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_8000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_8000_Above:
  definition result.reduced_taxable_base equals $8,000.01
  definition result.theoretical_taxable_base equals $8,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,040.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_16000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_16000_Below:
  definition result.reduced_taxable_base equals $15,999.99
  definition result.theoretical_taxable_base equals $15,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,196.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_16000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_16000_At:
  definition result.reduced_taxable_base equals $16,000.00
  definition result.theoretical_taxable_base equals $16,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,196.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_16000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_16000_Above:
  definition result.reduced_taxable_base equals $16,000.01
  definition result.theoretical_taxable_base equals $16,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,196.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_24000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_24000_Below:
  definition result.reduced_taxable_base equals $23,999.99
  definition result.theoretical_taxable_base equals $23,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $2,040.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $3,468.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_24000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_24000_At:
  definition result.reduced_taxable_base equals $24,000.00
  definition result.theoretical_taxable_base equals $24,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $2,040.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $3,468.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_24000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_24000_Above:
  definition result.reduced_taxable_base equals $24,000.01
  definition result.theoretical_taxable_base equals $24,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $2,040.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $3,468.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_32000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_32000_Below:
  definition result.reduced_taxable_base equals $31,999.99
  definition result.theoretical_taxable_base equals $31,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $2,856.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $4,855.20
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_32000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_32000_At:
  definition result.reduced_taxable_base equals $32,000.00
  definition result.theoretical_taxable_base equals $32,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $2,856.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $4,855.20
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_32000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_32000_Above:
  definition result.reduced_taxable_base equals $32,000.01
  definition result.theoretical_taxable_base equals $32,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $2,856.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $4,855.20
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_40000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_40000_Below:
  definition result.reduced_taxable_base equals $39,999.99
  definition result.theoretical_taxable_base equals $39,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $3,740.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,358.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_40000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_40000_At:
  definition result.reduced_taxable_base equals $40,000.00
  definition result.theoretical_taxable_base equals $40,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $3,740.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,358.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_40000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_40000_Above:
  definition result.reduced_taxable_base equals $40,000.01
  definition result.theoretical_taxable_base equals $40,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $3,740.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,358.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_48000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_48000_Below:
  definition result.reduced_taxable_base equals $47,999.99
  definition result.theoretical_taxable_base equals $47,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $4,692.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,976.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_48000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_48000_At:
  definition result.reduced_taxable_base equals $48,000.00
  definition result.theoretical_taxable_base equals $48,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $4,692.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,976.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_48000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_48000_Above:
  definition result.reduced_taxable_base equals $48,000.01
  definition result.theoretical_taxable_base equals $48,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $4,692.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,976.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_56000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_56000_Below:
  definition result.reduced_taxable_base equals $55,999.99
  definition result.theoretical_taxable_base equals $55,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $5,712.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $9,710.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_56000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_56000_At:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $5,712.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $9,710.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_56000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_56000_Above:
  definition result.reduced_taxable_base equals $56,000.01
  definition result.theoretical_taxable_base equals $56,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $5,712.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $9,710.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_64000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_64000_Below:
  definition result.reduced_taxable_base equals $63,999.99
  definition result.theoretical_taxable_base equals $63,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $11,560.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_64000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_64000_At:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $11,560.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_64000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_64000_Above:
  definition result.reduced_taxable_base equals $64,000.01
  definition result.theoretical_taxable_base equals $64,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $11,560.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_72000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_72000_Below:
  definition result.reduced_taxable_base equals $71,999.99
  definition result.theoretical_taxable_base equals $71,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $7,956.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $13,525.20
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_72000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_72000_At:
  definition result.reduced_taxable_base equals $72,000.00
  definition result.theoretical_taxable_base equals $72,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $7,956.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $13,525.20
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_72000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_72000_Above:
  definition result.reduced_taxable_base equals $72,000.01
  definition result.theoretical_taxable_base equals $72,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $7,956.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $13,525.20
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_80000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_80000_Below:
  definition result.reduced_taxable_base equals $79,999.99
  definition result.theoretical_taxable_base equals $79,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $9,180.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $15,606.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_80000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_80000_At:
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $9,180.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $15,606.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_80000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_80000_Above:
  definition result.reduced_taxable_base equals $80,000.01
  definition result.theoretical_taxable_base equals $80,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $9,180.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $15,606.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_120000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_120000_Below:
  definition result.reduced_taxable_base equals $119,999.99
  definition result.theoretical_taxable_base equals $119,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $15,640.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $26,588.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_120000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_120000_At:
  definition result.reduced_taxable_base equals $120,000.00
  definition result.theoretical_taxable_base equals $120,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $15,640.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $26,588.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_120000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_120000_Above:
  definition result.reduced_taxable_base equals $120,000.01
  definition result.theoretical_taxable_base equals $120,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $15,640.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $26,588.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_160000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_160000_Below:
  definition result.reduced_taxable_base equals $159,999.99
  definition result.theoretical_taxable_base equals $159,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $23,120.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $39,304.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_160000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_160000_At:
  definition result.reduced_taxable_base equals $160,000.00
  definition result.theoretical_taxable_base equals $160,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $23,120.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $39,304.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_160000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_160000_Above:
  definition result.reduced_taxable_base equals $160,000.01
  definition result.theoretical_taxable_base equals $160,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $23,120.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $39,304.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_240000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_240000_Below:
  definition result.reduced_taxable_base equals $239,999.99
  definition result.theoretical_taxable_base equals $239,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $40,120.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $68,204.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_240000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_240000_At:
  definition result.reduced_taxable_base equals $240,000.00
  definition result.theoretical_taxable_base equals $240,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $40,120.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $68,204.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_240000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_240000_Above:
  definition result.reduced_taxable_base equals $240,000.01
  definition result.theoretical_taxable_base equals $240,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $40,120.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $68,204.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_400000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_400000_Below:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.theoretical_taxable_base equals $399,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $80,920.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $137,564.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_400000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_400000_At:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $80,920.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $137,564.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_400000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_400000_Above:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.theoretical_taxable_base equals $400,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $80,920.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $137,564.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_800000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_800000_Below:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.theoretical_taxable_base equals $799,999.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $199,920.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $339,864.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_800000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_800000_At:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.theoretical_taxable_base equals $800,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $199,920.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $339,864.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_General_800000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_General_800000_Above:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.theoretical_taxable_base equals $800,000.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $199,920.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $339,864.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_0_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_0_Below:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_0_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_0_At:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_0_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_0_Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_700000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_700000_Below:
  definition result.reduced_taxable_base equals $699,999.99
  definition result.theoretical_taxable_base equals $699,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $7,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_700000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_700000_At:
  definition result.reduced_taxable_base equals $700,000.00
  definition result.theoretical_taxable_base equals $700,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $7,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_700000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_700000_Above:
  definition result.reduced_taxable_base equals $700,000.01
  definition result.theoretical_taxable_base equals $700,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $7,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_1000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_1000000_Below:
  definition result.reduced_taxable_base equals $999,999.99
  definition result.theoretical_taxable_base equals $999,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $31,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $31,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_1000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_1000000_At:
  definition result.reduced_taxable_base equals $1,000,000.00
  definition result.theoretical_taxable_base equals $1,000,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $31,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $31,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_1000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_1000000_Above:
  definition result.reduced_taxable_base equals $1,000,000.01
  definition result.theoretical_taxable_base equals $1,000,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $31,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $31,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_2000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_2000000_Below:
  definition result.reduced_taxable_base equals $1,999,999.99
  definition result.theoretical_taxable_base equals $1,999,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $141,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $141,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_2000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_2000000_At:
  definition result.reduced_taxable_base equals $2,000,000.00
  definition result.theoretical_taxable_base equals $2,000,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $141,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $141,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_2000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_2000000_Above:
  definition result.reduced_taxable_base equals $2,000,000.01
  definition result.theoretical_taxable_base equals $2,000,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $141,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $141,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_3000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_3000000_Below:
  definition result.reduced_taxable_base equals $2,999,999.99
  definition result.theoretical_taxable_base equals $2,999,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $291,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $291,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_3000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_3000000_At:
  definition result.reduced_taxable_base equals $3,000,000.00
  definition result.theoretical_taxable_base equals $3,000,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $291,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $291,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Family_3000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Family_3000000_Above:
  definition result.reduced_taxable_base equals $3,000,000.01
  definition result.theoretical_taxable_base equals $3,000,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $291,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $291,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupI_Zero:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupI_Zero:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $10,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupI_400000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupI_400000_Below:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $10,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupI_400000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupI_400000_At:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $10,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupI_400000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupI_400000_Above:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $499.99
  assertion result.tax_liability = $10,000.01
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupI_2000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupI_2000000_Below:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $10,500.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupI_2000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupI_2000000_At:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $10,500.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupI_2000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupI_2000000_Above:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.10
  assertion result.excess_reduction = $499.99
  assertion result.tax_liability = $10,500.01
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupI_4000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupI_4000000_Below:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.10
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $11,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupI_4000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupI_4000000_At:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.10
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $11,000.00
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupI_4000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupI_4000000_Above:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.20
  assertion result.excess_reduction = $999.99
  assertion result.tax_liability = $11,000.01
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Zero:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Zero:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.2706
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $777.61
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_400000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_400000_Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.2706
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $777.61
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_400000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_400000_At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.2706
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $777.61
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_400000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_400000_Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.3341
  assertion result.excess_reduction = $38.85
  assertion result.tax_liability = $777.62
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_2000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_2000000_Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.3341
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $816.47
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_2000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_2000000_At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.3341
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $816.47
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_2000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_2000000_Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.3977
  assertion result.excess_reduction = $38.91
  assertion result.tax_liability = $816.48
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_4000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_4000000_Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.3977
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $855.39
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_4000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_4000000_At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.3977
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $855.39
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_4000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_4000000_Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.5247
  assertion result.excess_reduction = $77.71
  assertion result.tax_liability = $855.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Affinity_Zero:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Affinity_Zero:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.6575
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,014.39
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Affinity_400000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Affinity_400000_Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.6575
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,014.39
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Affinity_400000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Affinity_400000_At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.6575
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,014.39
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Affinity_400000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Affinity_400000_Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7000
  assertion result.excess_reduction = $26.00
  assertion result.tax_liability = $1,014.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Affinity_2000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Affinity_2000000_Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7000
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,040.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Affinity_2000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Affinity_2000000_At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7000
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,040.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Affinity_2000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Affinity_2000000_Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7850
  assertion result.excess_reduction = $52.01
  assertion result.tax_liability = $1,040.41
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Affinity_4000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Affinity_4000000_Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7850
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,092.42
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Affinity_4000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Affinity_4000000_At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7850
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,092.42
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIII_Affinity_4000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIII_Affinity_4000000_Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.9550
  assertion result.excess_reduction = $104.03
  assertion result.tax_liability = $1,092.43
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIV_Zero:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIV_Zero:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7000
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,040.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIV_400000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIV_400000_Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7000
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,040.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIV_400000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIV_400000_At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7000
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,040.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIV_400000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIV_400000_Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7850
  assertion result.excess_reduction = $52.01
  assertion result.tax_liability = $1,040.41
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIV_2000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIV_2000000_Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7850
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,092.42
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIV_2000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIV_2000000_At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7850
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,092.42
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIV_2000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIV_2000000_Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.8700
  assertion result.excess_reduction = $52.01
  assertion result.tax_liability = $1,092.43
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIV_4000000_Below:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIV_4000000_Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.8700
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,144.44
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIV_4000000_At:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIV_4000000_At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.8700
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,144.44
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GroupIV_4000000_Above:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GroupIV_4000000_Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.0400
  assertion result.excess_reduction = $104.03
  assertion result.tax_liability = $1,144.45
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_Provisional:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_Provisional:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals true
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.04
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,248.48
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_GiftsExcluded:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_GiftsExcluded:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $420,000.00
  definition result.prior_taxed_gifts equals $20,000.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,040.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_MaritalShare:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_MaritalShare:
  definition result.reduced_taxable_base equals $737,500.00
  definition result.theoretical_taxable_base equals $737,500.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $399,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $1,000.01
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $499.99
  assertion result.tax_liability = $10,000.01
  assertion (number of result.applicable_scale) = 5
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_JumpAbsorbed:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_JumpAbsorbed:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $401,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.785
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,092.42
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_JumpEqualsWealthExcess:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_JumpEqualsWealthExcess:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $400,052.02
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.785
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,092.42
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_PartialJump:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_PartialJump:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $400,052.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.785
  assertion result.excess_reduction = $0.01
  assertion result.tax_liability = $1,092.41
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_ZeroDenominator:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_ZeroDenominator:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_ZeroCurrent:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_ZeroCurrent:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_HalfAfterJump:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_HalfAfterJump:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.785
  assertion result.excess_reduction = $52.01
  assertion result.tax_liability = $520.21
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_SingleRounding:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_SingleRounding:
  definition result.reduced_taxable_base equals $2,666.67
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.2706
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $259.20
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_RoundingBeforeProration:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_RoundingBeforeProration:
  definition result.reduced_taxable_base equals $13.22
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.2706
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1.28
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_LastBand:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_LastBand:
  definition result.reduced_taxable_base equals $900,000.00
  definition result.theoretical_taxable_base equals $900,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $233,920.00
  assertion result.multiplier_coefficient = 1.7
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $397,664.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope Test_W8IB13_Coder_LastFamilyBand:
  output result scope Isd_illes_balears_inheritance_tariff.BalearicIslandsIsdInheritanceTariff

scope Test_W8IB13_Coder_LastFamilyBand:
  definition result.reduced_taxable_base equals $3,100,000.00
  definition result.theoretical_taxable_base equals $3,100,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  definition result.unknown_heirs equals false
  definition result.marital_property_received equals $0.00
  assertion result.gross_tax = $311,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $373,200.00
  assertion (number of result.applicable_scale) = 5
```
