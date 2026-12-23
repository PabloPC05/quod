> Using Isd_madrid_tariff_and_coefficient
> Using Isd_state_tariff_and_tax
> Using Fiscal_math

# Tests (Coder) — W5-ISD-MD-04

```catala
#[test]
declaration scope MadridTariffZero:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope MadridTariffZero:
  definition result.taxable_base equals $0.00
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Coefficient_GroupI_403_000_00:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupI_403_000_00:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $403,000.00
  assertion result.multiplier_coefficient = 1.0000
```

```catala
#[test]
declaration scope Coefficient_GroupI_403_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupI_403_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $403,000.01
  assertion result.multiplier_coefficient = 1.0500
```

```catala
#[test]
declaration scope Coefficient_GroupI_2_008_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupI_2_008_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,008,000.01
  assertion result.multiplier_coefficient = 1.1000
```

```catala
#[test]
declaration scope Coefficient_GroupI_4_021_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupI_4_021_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,021,000.01
  assertion result.multiplier_coefficient = 1.2000
```

```catala
#[test]
declaration scope Coefficient_GroupII_403_000_00:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupII_403_000_00:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,000.00
  assertion result.multiplier_coefficient = 1.0000
```

```catala
#[test]
declaration scope Coefficient_GroupII_403_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupII_403_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,000.01
  assertion result.multiplier_coefficient = 1.0500
```

```catala
#[test]
declaration scope Coefficient_GroupII_2_008_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupII_2_008_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,008,000.01
  assertion result.multiplier_coefficient = 1.1000
```

```catala
#[test]
declaration scope Coefficient_GroupII_4_021_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupII_4_021_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,021,000.01
  assertion result.multiplier_coefficient = 1.2000
```

```catala
#[test]
declaration scope Coefficient_GroupIII_403_000_00:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupIII_403_000_00:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,000.00
  assertion result.multiplier_coefficient = 1.5882
```

```catala
#[test]
declaration scope Coefficient_GroupIII_403_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupIII_403_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,000.01
  assertion result.multiplier_coefficient = 1.6676
```

```catala
#[test]
declaration scope Coefficient_GroupIII_2_008_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupIII_2_008_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,008,000.01
  assertion result.multiplier_coefficient = 1.7471
```

```catala
#[test]
declaration scope Coefficient_GroupIII_4_021_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupIII_4_021_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,021,000.01
  assertion result.multiplier_coefficient = 1.9059
```

```catala
#[test]
declaration scope Coefficient_GroupIV_403_000_00:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupIV_403_000_00:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $403,000.00
  assertion result.multiplier_coefficient = 2.0000
```

```catala
#[test]
declaration scope Coefficient_GroupIV_403_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupIV_403_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $403,000.01
  assertion result.multiplier_coefficient = 2.1000
```

```catala
#[test]
declaration scope Coefficient_GroupIV_2_008_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupIV_2_008_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,008,000.01
  assertion result.multiplier_coefficient = 2.2000
```

```catala
#[test]
declaration scope Coefficient_GroupIV_4_021_000_01:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Coefficient_GroupIV_4_021_000_01:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,021,000.01
  assertion result.multiplier_coefficient = 2.4000
```

```catala
#[test]
declaration scope Tariff_8_313_20_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_8_313_20_below:
  definition result.taxable_base equals $8,313.19
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_8_313_20_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_8_313_20_at:
  definition result.taxable_base equals $8,313.20
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_8_313_20_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_8_313_20_above:
  definition result.taxable_base equals $8,313.21
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_16_001_35_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_16_001_35_below:
  definition result.taxable_base equals $16,001.34
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_16_001_35_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_16_001_35_at:
  definition result.taxable_base equals $16,001.35
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_16_001_35_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_16_001_35_above:
  definition result.taxable_base equals $16,001.36
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_24_002_01_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_24_002_01_below:
  definition result.taxable_base equals $24,002.00
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_24_002_01_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_24_002_01_at:
  definition result.taxable_base equals $24,002.01
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_24_002_01_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_24_002_01_above:
  definition result.taxable_base equals $24,002.02
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_32_002_70_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_32_002_70_below:
  definition result.taxable_base equals $32,002.69
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_32_002_70_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_32_002_70_at:
  definition result.taxable_base equals $32,002.70
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_32_002_70_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_32_002_70_above:
  definition result.taxable_base equals $32,002.71
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_40_003_36_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_40_003_36_below:
  definition result.taxable_base equals $40,003.35
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_40_003_36_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_40_003_36_at:
  definition result.taxable_base equals $40,003.36
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_40_003_36_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_40_003_36_above:
  definition result.taxable_base equals $40,003.37
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_48_004_04_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_48_004_04_below:
  definition result.taxable_base equals $48,004.03
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_48_004_04_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_48_004_04_at:
  definition result.taxable_base equals $48,004.04
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_48_004_04_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_48_004_04_above:
  definition result.taxable_base equals $48,004.05
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_56_004_71_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_56_004_71_below:
  definition result.taxable_base equals $56,004.70
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_56_004_71_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_56_004_71_at:
  definition result.taxable_base equals $56,004.71
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_56_004_71_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_56_004_71_above:
  definition result.taxable_base equals $56,004.72
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_64_005_39_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_64_005_39_below:
  definition result.taxable_base equals $64,005.38
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_64_005_39_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_64_005_39_at:
  definition result.taxable_base equals $64,005.39
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_64_005_39_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_64_005_39_above:
  definition result.taxable_base equals $64,005.40
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_72_006_05_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_72_006_05_below:
  definition result.taxable_base equals $72,006.04
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_72_006_05_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_72_006_05_at:
  definition result.taxable_base equals $72,006.05
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_72_006_05_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_72_006_05_above:
  definition result.taxable_base equals $72,006.06
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_80_006_73_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_80_006_73_below:
  definition result.taxable_base equals $80,006.72
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_80_006_73_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_80_006_73_at:
  definition result.taxable_base equals $80,006.73
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_80_006_73_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_80_006_73_above:
  definition result.taxable_base equals $80,006.74
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_119_947_58_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_119_947_58_below:
  definition result.taxable_base equals $119,947.57
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_119_947_58_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_119_947_58_at:
  definition result.taxable_base equals $119,947.58
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_119_947_58_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_119_947_58_above:
  definition result.taxable_base equals $119,947.59
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_159_888_45_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_159_888_45_below:
  definition result.taxable_base equals $159,888.44
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_159_888_45_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_159_888_45_at:
  definition result.taxable_base equals $159,888.45
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_159_888_45_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_159_888_45_above:
  definition result.taxable_base equals $159,888.46
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_239_770_16_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_239_770_16_below:
  definition result.taxable_base equals $239,770.15
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_239_770_16_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_239_770_16_at:
  definition result.taxable_base equals $239,770.16
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_239_770_16_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_239_770_16_above:
  definition result.taxable_base equals $239,770.17
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_399_408_59_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_399_408_59_below:
  definition result.taxable_base equals $399,408.58
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_399_408_59_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_399_408_59_at:
  definition result.taxable_base equals $399,408.59
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_399_408_59_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_399_408_59_above:
  definition result.taxable_base equals $399,408.60
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_798_817_20_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_798_817_20_below:
  definition result.taxable_base equals $798,817.19
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_798_817_20_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_798_817_20_at:
  definition result.taxable_base equals $798,817.20
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Tariff_798_817_20_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope Tariff_798_817_20_above:
  definition result.taxable_base equals $798,817.21
  assertion result.gross_tax >= $0.00
```

```catala
#[test]
declaration scope Wealth_403_000_00_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Wealth_403_000_00_below:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,999.99
  assertion result.multiplier_coefficient >= 1.00
```

```catala
#[test]
declaration scope Wealth_403_000_00_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Wealth_403_000_00_at:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,000.00
  assertion result.multiplier_coefficient >= 1.00
```

```catala
#[test]
declaration scope Wealth_403_000_00_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Wealth_403_000_00_above:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,000.01
  assertion result.multiplier_coefficient >= 1.00
```

```catala
#[test]
declaration scope Wealth_2_008_000_00_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Wealth_2_008_000_00_below:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,999.99
  assertion result.multiplier_coefficient >= 1.00
```

```catala
#[test]
declaration scope Wealth_2_008_000_00_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Wealth_2_008_000_00_at:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,008,000.00
  assertion result.multiplier_coefficient >= 1.00
```

```catala
#[test]
declaration scope Wealth_2_008_000_00_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Wealth_2_008_000_00_above:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,008,000.01
  assertion result.multiplier_coefficient >= 1.00
```

```catala
#[test]
declaration scope Wealth_4_021_000_00_below:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Wealth_4_021_000_00_below:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,999.99
  assertion result.multiplier_coefficient >= 1.00
```

```catala
#[test]
declaration scope Wealth_4_021_000_00_at:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Wealth_4_021_000_00_at:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,021,000.00
  assertion result.multiplier_coefficient >= 1.00
```

```catala
#[test]
declaration scope Wealth_4_021_000_00_above:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient

scope Wealth_4_021_000_00_above:
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,021,000.01
  assertion result.multiplier_coefficient >= 1.00
```

```catala
#[test]
declaration scope MadridTariffOneCent:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope MadridTariffOneCent:
  definition result.taxable_base equals $0.01
  assertion result.gross_tax >= $0.00
```
```catala
#[test]
declaration scope MadridTariffNegativeBase:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff

scope MadridTariffNegativeBase:
  definition result.taxable_base equals -$1.00
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope MadridProgressiveScaleEmptyList:
  output result scope Fiscal_math.ProgressiveScale

scope MadridProgressiveScaleEmptyList:
  definition result.scale_brackets equals []
  definition result.base_amount equals $1.00
  assertion result.scale_gross_tax = $0.00
```

```catala
#[test]
declaration scope MadridProgressiveScaleSingletonList:
  output result scope Fiscal_math.ProgressiveScale

scope MadridProgressiveScaleSingletonList:
  definition result.scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 10% }]
  definition result.base_amount equals $1.00
  assertion result.scale_gross_tax = $0.10
```
