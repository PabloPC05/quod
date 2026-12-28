> Module Ip_cataluna
> Using Fiscal_math

# W7-IPC-09 · Ip_cataluna · 2026

`sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md`

###### Artículo 621-1. Mínimo exento.

El importe del mínimo exento se fija en 500.000 euros.

###### Artículo 621-2. Tarifa.

La base liquidable del impuesto se grava con los tipos de la siguiente escala:

| Base liquidable hasta (euros) | Cuota (euros) | Resto de base liquidable hasta (euros) | Tipo de gravamen (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 167.129,45 | 0,210 |
| 167.129,45 | 350,97 | 167.123,43 | 0,315 |
| 334.252,88 | 877,41 | 334.246,87 | 0,525 |
| 668.499,75 | 2.632,21 | 668.500,00 | 0,945 |
| 1.336.999,75 | 8.949,54 | 1.336.999,26 | 1,365 |
| 2.673.999,01 | 27.199,58 | 2.673.999,02 | 1,785 |
| 5.347.998,03 | 74.930,46 | 5.347.998,03 | 2,205 |
| 10.695.996,06 | 192.853,82 | En adelante | 2,750 |

###### Disposición transitoria primera. Tarifa del impuesto sobre el patrimonio.

La siguiente tarifa del impuesto sobre el patrimonio es aplicable mientras se mantenga vigente el impuesto temporal de solidaridad de las grandes fortunas.

| Base liquidable Hasta (euros) | Cuota (euros) | Resto de base liquidable Hasta (euros) | Tipo aplicable (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 167.129,45 | 0,210 |
| 167.129,45 | 350,97 | 167.123,43 | 0,315 |
| 334.252,88 | 877,41 | 334.246,87 | 0,525 |
| 668.499,75 | 2.632,21 | 668.500,00 | 0,945 |
| 1.336.999,75 | 8.949,54 | 1.336.999,26 | 1,365 |
| 2.673.999,01 | 27.199,58 | 2.673.999,02 | 1,785 |
| 5.347.998,03 | 74.930,46 | 5.347.998,03 | 2,205 |
| 10.695.996,06 | 192.853,82 | 9.304.003,94 | 2,750 |
| 20.000.000,00 | 448.713,93 | en adelante | 3,480 |

```catala-metadata
declaration scope IpCatalunaParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpCatalunaRegionalGrossTax:
  input liquidable_base content money
  output regional_gross_tax content money
```

```catala
scope IpCatalunaParameters:
  definition regional_minimum_approved equals true
  definition regional_minimum_amount equals $500,000.00
  definition regional_scale_approved equals true
  definition regional_scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.210% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.315% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.525% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,500.00 -- applicable_rate: 0.945% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.75 -- bracket_width: Present content $1,336,999.26 -- applicable_rate: 1.365% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.785% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.205% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Present content $9,304,003.94 -- applicable_rate: 2.750% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,000,000.00 -- bracket_width: Absent -- applicable_rate: 3.480% }
  ]

scope IpCatalunaRegionalGrossTax:
  # ADR 080 §2
  definition regional_gross_tax equals
    let base_amount equals Money.positive of liquidable_base in
    money of (
      if base_amount >= $20,000,000.00 then
        (decimal of $448,713.93) + (decimal of (base_amount - $20,000,000.00)) * 3.480%
      else if base_amount >= $10,695,996.06 then
        (decimal of $192,853.82) + (decimal of (base_amount - $10,695,996.06)) * 2.750%
      else if base_amount >= $5,347,998.03 then
        (decimal of $74,930.46) + (decimal of (base_amount - $5,347,998.03)) * 2.205%
      else if base_amount >= $2,673,999.01 then
        (decimal of $27,199.58) + (decimal of (base_amount - $2,673,999.01)) * 1.785%
      else if base_amount >= $1,336,999.75 then
        (decimal of $8,949.54) + (decimal of (base_amount - $1,336,999.75)) * 1.365%
      else if base_amount >= $668,499.75 then
        (decimal of $2,632.21) + (decimal of (base_amount - $668,499.75)) * 0.945%
      else if base_amount >= $334,252.88 then
        (decimal of $877.41) + (decimal of (base_amount - $334,252.88)) * 0.525%
      else if base_amount >= $167,129.45 then
        (decimal of $350.97) + (decimal of (base_amount - $167,129.45)) * 0.315%
      else (decimal of base_amount) * 0.210%)
```
