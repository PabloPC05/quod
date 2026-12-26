> Using Isd_madrid_tariff_and_coefficient
> Using Isd_state_tariff_and_tax

# Tests (Oracle) — W5-ISD-MD-04 Tarifa y coeficiente multiplicador madrileños de los arts. 23 y 24

```catala
#[test]
declaration scope Test_IsdMadridTariff_001_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_001_Oracle:
  # Art. 23 frontera 0.00 below: el importe del tramo fija cuota $0.00.
  definition result.taxable_base equals -$0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_002_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_002_Oracle:
  # Art. 23 frontera 0.00 at: el importe del tramo fija cuota $0.00.
  definition result.taxable_base equals $0.00
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_003_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_003_Oracle:
  # Art. 23 frontera 0.00 above: el importe del tramo fija cuota $0.00.
  definition result.taxable_base equals $0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_004_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_004_Oracle:
  # Art. 23 frontera 8,313.20 below: el importe del tramo fija cuota $635.96.
  definition result.taxable_base equals $8,313.19
  assertion result.gross_tax = $635.96
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_005_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_005_Oracle:
  # Art. 23 frontera 8,313.20 at: el importe del tramo fija cuota $635.96.
  definition result.taxable_base equals $8,313.20
  assertion result.gross_tax = $635.96
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_006_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_006_Oracle:
  # Art. 23 frontera 8,313.20 above: el importe del tramo fija cuota $635.96.
  definition result.taxable_base equals $8,313.21
  assertion result.gross_tax = $635.96
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_007_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_007_Oracle:
  # Art. 23 frontera 16,001.35 below: el importe del tramo fija cuota $1,289.45.
  definition result.taxable_base equals $16,001.34
  assertion result.gross_tax = $1,289.45
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_008_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_008_Oracle:
  # Art. 23 frontera 16,001.35 at: el importe del tramo fija cuota $1,289.45.
  definition result.taxable_base equals $16,001.35
  assertion result.gross_tax = $1,289.45
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_009_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_009_Oracle:
  # Art. 23 frontera 16,001.35 above: el importe del tramo fija cuota $1,289.45.
  definition result.taxable_base equals $16,001.36
  assertion result.gross_tax = $1,289.45
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_010_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_010_Oracle:
  # Art. 23 frontera 24,002.01 below: el importe del tramo fija cuota $2,037.51.
  definition result.taxable_base equals $24,002.00
  assertion result.gross_tax = $2,037.51
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_011_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_011_Oracle:
  # Art. 23 frontera 24,002.01 at: el importe del tramo fija cuota $2,037.51.
  definition result.taxable_base equals $24,002.01
  assertion result.gross_tax = $2,037.51
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_012_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_012_Oracle:
  # Art. 23 frontera 24,002.01 above: el importe del tramo fija cuota $2,037.51.
  definition result.taxable_base equals $24,002.02
  assertion result.gross_tax = $2,037.51
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_013_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_013_Oracle:
  # Art. 23 frontera 32,002.70 below: el importe del tramo fija cuota $2,853.58.
  definition result.taxable_base equals $32,002.69
  assertion result.gross_tax = $2,853.58
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_014_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_014_Oracle:
  # Art. 23 frontera 32,002.70 at: el importe del tramo fija cuota $2,853.58.
  definition result.taxable_base equals $32,002.70
  assertion result.gross_tax = $2,853.58
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_015_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_015_Oracle:
  # Art. 23 frontera 32,002.70 above: el importe del tramo fija cuota $2,853.58.
  definition result.taxable_base equals $32,002.71
  assertion result.gross_tax = $2,853.58
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_016_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_016_Oracle:
  # Art. 23 frontera 40,003.36 below: cuota de $2,853.58 más el 11,05 % del resto.
  definition result.taxable_base equals $40,003.35
  assertion result.gross_tax = $3,737.65
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_017_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_017_Oracle:
  # Art. 23 frontera 40,003.36 at: el importe del tramo fija cuota $3,737.66.
  definition result.taxable_base equals $40,003.36
  assertion result.gross_tax = $3,737.66
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_018_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_018_Oracle:
  # Art. 23 frontera 40,003.36 above: el importe del tramo fija cuota $3,737.66.
  definition result.taxable_base equals $40,003.37
  assertion result.gross_tax = $3,737.66
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_019_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_019_Oracle:
  # Art. 23 frontera 48,004.04 below: el importe del tramo fija cuota $4,689.74.
  definition result.taxable_base equals $48,004.03
  assertion result.gross_tax = $4,689.74
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_020_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_020_Oracle:
  # Art. 23 frontera 48,004.04 at: el importe del tramo fija cuota $4,689.74.
  definition result.taxable_base equals $48,004.04
  assertion result.gross_tax = $4,689.74
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_021_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_021_Oracle:
  # Art. 23 frontera 48,004.04 above: el importe del tramo fija cuota $4,689.74.
  definition result.taxable_base equals $48,004.05
  assertion result.gross_tax = $4,689.74
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_022_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_022_Oracle:
  # Art. 23 frontera 56,004.71 below: el importe del tramo fija cuota $5,709.82.
  definition result.taxable_base equals $56,004.70
  assertion result.gross_tax = $5,709.82
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_023_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_023_Oracle:
  # Art. 23 frontera 56,004.71 at: el importe del tramo fija cuota $5,709.82.
  definition result.taxable_base equals $56,004.71
  assertion result.gross_tax = $5,709.82
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_024_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_024_Oracle:
  # Art. 23 frontera 56,004.71 above: el importe del tramo fija cuota $5,709.82.
  definition result.taxable_base equals $56,004.72
  assertion result.gross_tax = $5,709.82
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_025_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_025_Oracle:
  # Art. 23 frontera 64,005.39 below: cuota de $5,709.82 más el 13,60 % del resto.
  definition result.taxable_base equals $64,005.38
  assertion result.gross_tax = $6,797.91
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_026_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_026_Oracle:
  # Art. 23 frontera 64,005.39 at: cuota íntegra publicada de $6,797.92.
  definition result.taxable_base equals $64,005.39
  assertion result.gross_tax = $6,797.92
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_027_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_027_Oracle:
  # Art. 23 frontera 64,005.39 above: cuota publicada más 0,01 euros al tipo del 14,45 %.
  definition result.taxable_base equals $64,005.40
  assertion result.gross_tax = $6,797.92
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_028_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_028_Oracle:
  # Art. 23 frontera 72,006.05 below: el importe del tramo fija cuota $7,954.01.
  definition result.taxable_base equals $72,006.04
  assertion result.gross_tax = $7,954.01
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_029_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_029_Oracle:
  # Art. 23 frontera 72,006.05 at: el importe del tramo fija cuota $7,954.01.
  definition result.taxable_base equals $72,006.05
  assertion result.gross_tax = $7,954.01
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_030_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_030_Oracle:
  # Art. 23 frontera 72,006.05 above: el importe del tramo fija cuota $7,954.01.
  definition result.taxable_base equals $72,006.06
  assertion result.gross_tax = $7,954.01
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_031_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_031_Oracle:
  # Art. 23 frontera 80,006.73 below: cuota de $7,954.01 más el 15,30 % del resto.
  definition result.taxable_base equals $80,006.72
  assertion result.gross_tax = $9,178.11
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_032_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_032_Oracle:
  # Art. 23 frontera 80,006.73 at: cuota íntegra publicada de $9,178.12.
  definition result.taxable_base equals $80,006.73
  assertion result.gross_tax = $9,178.12
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_033_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_033_Oracle:
  # Art. 23 frontera 80,006.73 above: cuota publicada más 0,01 euros al tipo del 16,15 %.
  definition result.taxable_base equals $80,006.74
  assertion result.gross_tax = $9,178.12
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_034_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_034_Oracle:
  # Art. 23 frontera 119,947.58 below: cuota de $9,178.12 más el 16,15 % del resto.
  definition result.taxable_base equals $119,947.57
  assertion result.gross_tax = $15,628.57
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_035_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_035_Oracle:
  # Art. 23 frontera 119,947.58 at: cuota de $9,178.12 más el 16,15 % del resto.
  definition result.taxable_base equals $119,947.58
  assertion result.gross_tax = $15,628.56
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_036_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_036_Oracle:
  # Art. 23 frontera 119,947.58 above: cuota de $9,178.12 más el 16,15 % del resto.
  definition result.taxable_base equals $119,947.59
  assertion result.gross_tax = $15,628.56
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_037_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_037_Oracle:
  # Art. 23 frontera 159,888.45 below: cuota de $15,628.56 más el 18,70 % del resto.
  definition result.taxable_base equals $159,888.44
  assertion result.gross_tax = $23,097.50
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_038_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_038_Oracle:
  # Art. 23 frontera 159,888.45 at: cuota de $15,628.56 más el 18,70 % del resto.
  definition result.taxable_base equals $159,888.45
  assertion result.gross_tax = $23,097.51
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_039_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_039_Oracle:
  # Art. 23 frontera 159,888.45 above: cuota de $15,628.56 más el 18,70 % del resto.
  definition result.taxable_base equals $159,888.46
  assertion result.gross_tax = $23,097.51
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_040_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_040_Oracle:
  # Art. 23 frontera 239,770.16 below: el importe del tramo fija cuota $40,072.37.
  definition result.taxable_base equals $239,770.15
  assertion result.gross_tax = $40,072.37
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_041_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_041_Oracle:
  # Art. 23 frontera 239,770.16 at: el importe del tramo fija cuota $40,072.37.
  definition result.taxable_base equals $239,770.16
  assertion result.gross_tax = $40,072.37
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_042_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_042_Oracle:
  # Art. 23 frontera 239,770.16 above: el importe del tramo fija cuota $40,072.37.
  definition result.taxable_base equals $239,770.17
  assertion result.gross_tax = $40,072.37
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_043_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_043_Oracle:
  # Art. 23 frontera 399,408.59 below: el importe del tramo fija cuota $80,780.17.
  definition result.taxable_base equals $399,408.58
  assertion result.gross_tax = $80,780.17
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_044_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_044_Oracle:
  # Art. 23 frontera 399,408.59 at: el importe del tramo fija cuota $80,780.17.
  definition result.taxable_base equals $399,408.59
  assertion result.gross_tax = $80,780.17
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_045_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_045_Oracle:
  # Art. 23 frontera 399,408.59 above: el importe del tramo fija cuota $80,780.17.
  definition result.taxable_base equals $399,408.60
  assertion result.gross_tax = $80,780.17
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_046_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_046_Oracle:
  # Art. 23 frontera 798,817.20 below: el importe del tramo fija cuota $199,604.23.
  definition result.taxable_base equals $798,817.19
  assertion result.gross_tax = $199,604.23
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_047_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_047_Oracle:
  # Art. 23 frontera 798,817.20 at: el importe del tramo fija cuota $199,604.23.
  definition result.taxable_base equals $798,817.20
  assertion result.gross_tax = $199,604.23
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_048_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_048_Oracle:
  # Art. 23 frontera 798,817.20 above: el importe del tramo fija cuota $199,604.23.
  definition result.taxable_base equals $798,817.21
  assertion result.gross_tax = $199,604.23
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_049_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_049_Oracle:
  # Art. 24 grupo GroupI en patrimonio 402,999.99 (below); coeficiente 1.00, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,999.99
  assertion result.multiplier_coefficient = 1.00
  assertion result.tax_with_multiplier = $100,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $100,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_050_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_050_Oracle:
  # Art. 24 grupo GroupI en patrimonio 403,000.00 (at); coeficiente 1.00, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $403,000.00
  assertion result.multiplier_coefficient = 1.00
  assertion result.tax_with_multiplier = $100,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $100,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_051_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_051_Oracle:
  # Art. 24 grupo GroupI en patrimonio 403,000.01 (above); coeficiente 1.05, la regla del exceso da 4,999.99.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $403,000.01
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $105,000.00
  assertion result.excess_reduction = $4,999.99
  assertion result.tax_liability = $100,000.01
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_052_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_052_Oracle:
  # Art. 24 grupo GroupI en patrimonio 2,007,999.99 (below); coeficiente 1.05, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,999.99
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $105,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $105,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_053_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_053_Oracle:
  # Art. 24 grupo GroupI en patrimonio 2,008,000.00 (at); coeficiente 1.05, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,008,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $105,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $105,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_054_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_054_Oracle:
  # Art. 24 grupo GroupI en patrimonio 2,008,000.01 (above); coeficiente 1.10, la regla del exceso da 4,999.99.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,008,000.01
  assertion result.multiplier_coefficient = 1.10
  assertion result.tax_with_multiplier = $110,000.00
  assertion result.excess_reduction = $4,999.99
  assertion result.tax_liability = $105,000.01
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_055_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_055_Oracle:
  # Art. 24 grupo GroupI en patrimonio 4,020,999.99 (below); coeficiente 1.10, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,999.99
  assertion result.multiplier_coefficient = 1.10
  assertion result.tax_with_multiplier = $110,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $110,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_056_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_056_Oracle:
  # Art. 24 grupo GroupI en patrimonio 4,021,000.00 (at); coeficiente 1.10, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,021,000.00
  assertion result.multiplier_coefficient = 1.10
  assertion result.tax_with_multiplier = $110,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $110,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_057_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_057_Oracle:
  # Art. 24 grupo GroupI en patrimonio 4,021,000.01 (above); coeficiente 1.20, la regla del exceso da 9,999.99.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,021,000.01
  assertion result.multiplier_coefficient = 1.20
  assertion result.tax_with_multiplier = $120,000.00
  assertion result.excess_reduction = $9,999.99
  assertion result.tax_liability = $110,000.01
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_058_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_058_Oracle:
  # Art. 24 grupo GroupIII en patrimonio 402,999.99 (below); coeficiente 1.5882, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,999.99
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $158,820.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $158,820.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_059_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_059_Oracle:
  # Art. 24 grupo GroupIII en patrimonio 403,000.00 (at); coeficiente 1.5882, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $158,820.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $158,820.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_060_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_060_Oracle:
  # Art. 24 grupo GroupIII en patrimonio 403,000.01 (above); coeficiente 1.6676, la regla del exceso da 7,939.99.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,000.01
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $166,760.00
  assertion result.excess_reduction = $7,939.99
  assertion result.tax_liability = $158,820.01
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_061_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_061_Oracle:
  # Art. 24 grupo GroupIII en patrimonio 2,007,999.99 (below); coeficiente 1.6676, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,999.99
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $166,760.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $166,760.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_062_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_062_Oracle:
  # Art. 24 grupo GroupIII en patrimonio 2,008,000.00 (at); coeficiente 1.6676, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,008,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $166,760.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $166,760.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_063_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_063_Oracle:
  # Art. 24 grupo GroupIII en patrimonio 2,008,000.01 (above); coeficiente 1.7471, la regla del exceso da 7,949.99.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,008,000.01
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $174,710.00
  assertion result.excess_reduction = $7,949.99
  assertion result.tax_liability = $166,760.01
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_064_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_064_Oracle:
  # Art. 24 grupo GroupIII en patrimonio 4,020,999.99 (below); coeficiente 1.7471, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,999.99
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $174,710.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $174,710.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_065_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_065_Oracle:
  # Art. 24 grupo GroupIII en patrimonio 4,021,000.00 (at); coeficiente 1.7471, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,021,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $174,710.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $174,710.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_066_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_066_Oracle:
  # Art. 24 grupo GroupIII en patrimonio 4,021,000.01 (above); coeficiente 1.9059, la regla del exceso da 15,879.99.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,021,000.01
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_with_multiplier = $190,590.00
  assertion result.excess_reduction = $15,879.99
  assertion result.tax_liability = $174,710.01
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_067_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_067_Oracle:
  # Art. 24 grupo GroupIV en patrimonio 402,999.99 (below); coeficiente 2.00, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,999.99
  assertion result.multiplier_coefficient = 2.00
  assertion result.tax_with_multiplier = $200,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $200,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_068_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_068_Oracle:
  # Art. 24 grupo GroupIV en patrimonio 403,000.00 (at); coeficiente 2.00, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $403,000.00
  assertion result.multiplier_coefficient = 2.00
  assertion result.tax_with_multiplier = $200,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $200,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_069_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_069_Oracle:
  # Art. 24 grupo GroupIV en patrimonio 403,000.01 (above); coeficiente 2.10, la regla del exceso da 9,999.99.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $403,000.01
  assertion result.multiplier_coefficient = 2.10
  assertion result.tax_with_multiplier = $210,000.00
  assertion result.excess_reduction = $9,999.99
  assertion result.tax_liability = $200,000.01
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_070_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_070_Oracle:
  # Art. 24 grupo GroupIV en patrimonio 2,007,999.99 (below); coeficiente 2.10, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,999.99
  assertion result.multiplier_coefficient = 2.10
  assertion result.tax_with_multiplier = $210,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $210,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_071_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_071_Oracle:
  # Art. 24 grupo GroupIV en patrimonio 2,008,000.00 (at); coeficiente 2.10, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,008,000.00
  assertion result.multiplier_coefficient = 2.10
  assertion result.tax_with_multiplier = $210,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $210,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_072_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_072_Oracle:
  # Art. 24 grupo GroupIV en patrimonio 2,008,000.01 (above); coeficiente 2.20, la regla del exceso da 9,999.99.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,008,000.01
  assertion result.multiplier_coefficient = 2.20
  assertion result.tax_with_multiplier = $220,000.00
  assertion result.excess_reduction = $9,999.99
  assertion result.tax_liability = $210,000.01
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_073_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_073_Oracle:
  # Art. 24 grupo GroupIV en patrimonio 4,020,999.99 (below); coeficiente 2.20, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,999.99
  assertion result.multiplier_coefficient = 2.20
  assertion result.tax_with_multiplier = $220,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $220,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_074_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_074_Oracle:
  # Art. 24 grupo GroupIV en patrimonio 4,021,000.00 (at); coeficiente 2.20, la regla del exceso da 0.00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,021,000.00
  assertion result.multiplier_coefficient = 2.20
  assertion result.tax_with_multiplier = $220,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $220,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridMultiplierCoefficient_075_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridMultiplierCoefficient
scope Test_IsdMadridMultiplierCoefficient_075_Oracle:
  # Art. 24 grupo GroupIV en patrimonio 4,021,000.01 (above); coeficiente 2.40, la regla del exceso da 19,999.99.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,021,000.01
  assertion result.multiplier_coefficient = 2.40
  assertion result.tax_with_multiplier = $240,000.00
  assertion result.excess_reduction = $19,999.99
  assertion result.tax_liability = $220,000.01
```

```catala
#[test]
declaration scope Test_IsdMadridTariff_076_Oracle:
  output result scope Isd_madrid_tariff_and_coefficient.IsdMadridTariff
scope Test_IsdMadridTariff_076_Oracle:
  # Base negativa en clase negative_money: el exceso base sobre cero no produce cuota.
  definition result.taxable_base equals -$0.01
  assertion result.gross_tax = $0.00
```
