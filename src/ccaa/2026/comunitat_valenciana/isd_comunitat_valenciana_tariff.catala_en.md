> Module Isd_comunitat_valenciana_tariff
> Using Fiscal_math

# W8-CV-07 · ISD 2026 · Comunitat Valenciana · tarifa y selección de base

```catala-metadata
declaration scope IsdComunitatValencianaTariff:
  input is_inheritance content boolean
  input inheritance_base content money
  input donation_base content money
  input inheritance_theoretical_base content money
  input donation_theoretical_base content money
  output reduced_taxable_base content money
  output theoretical_taxable_base content money
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output gross_tax content money
```

## CCAA_COMUNITAT_VALENCIANA 11 · sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:1275-1296

###### Artículo 11. Tarifa.

La cuota íntegra se obtendrá aplicando a la base liquidable la siguiente escala:

| Base liquidable hasta – Euros | Cuota integra – Euros | Resto base liquidable – Euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| - | - | 7.993,46 | 7,65 |
| 7.993,46 | 611,50 | 7.668,91 | 8,50 |
| 15.662,38 | 1.263,36 | 7.831,19 | 9,35 |
| 23.493,56 | 1.995,58 | 7.831,19 | 10,20 |
| 31.324,75 | 2.794,36 | 7.831,19 | 11,05 |
| 39.155,94 | 3.659,70 | 7.831,19 | 11,90 |
| 46.987,13 | 4.591,61 | 7.831,19 | 12,75 |
| 54.818,31 | 5.590,09 | 7.831,19 | 13,60 |
| 62.649,50 | 6.655,13 | 7.831,19 | 14,45 |
| 70.480,69 | 7.786,74 | 7.831,19 | 15,30 |
| 78.311,88 | 8.984,91 | 39.095,84 | 16,15 |
| 117.407,71 | 15.298,89 | 39.095,84 | 18,70 |
| 156.503,55 | 22.609,81 | 78.191,67 | 21,25 |
| 234.695,23 | 39.225,54 | 156.263,15 | 25,50 |
| 390.958,37 | 79.072,64 | 390.958,37 | 29,75 |
| 781.916,75 | 195.382,76 | En adelante | 34,00 |

## W8-CV-07 · ADR 082

```catala
scope IsdComunitatValencianaTariff:
  assertion (if is_inheritance then donation_base = $0.00 and donation_theoretical_base = $0.00
    else inheritance_base = $0.00 and inheritance_theoretical_base = $0.00)
  definition reduced_taxable_base equals
    Money.max of $0.00, (if is_inheritance then inheritance_base else donation_base)
  definition theoretical_taxable_base equals
    Money.max of $0.00, (if is_inheritance then inheritance_theoretical_base else donation_theoretical_base)
  assertion theoretical_taxable_base >= reduced_taxable_base

  # Anchuras entre suelos consecutivos, incluso donde difieren de la tercera columna.
  definition applicable_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,993.46 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $7,993.46 -- bracket_width: Present content $7,668.92 -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,662.38 -- bracket_width: Present content $7,831.18 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $23,493.56 -- bracket_width: Present content $7,831.19 -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $31,324.75 -- bracket_width: Present content $7,831.19 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $39,155.94 -- bracket_width: Present content $7,831.19 -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $46,987.13 -- bracket_width: Present content $7,831.18 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $54,818.31 -- bracket_width: Present content $7,831.19 -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $62,649.50 -- bracket_width: Present content $7,831.19 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $70,480.69 -- bracket_width: Present content $7,831.19 -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $78,311.88 -- bracket_width: Present content $39,095.83 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $117,407.71 -- bracket_width: Present content $39,095.84 -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $156,503.55 -- bracket_width: Present content $78,191.68 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $234,695.23 -- bracket_width: Present content $156,263.14 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $390,958.37 -- bracket_width: Present content $390,958.38 -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $781,916.75 -- bracket_width: Absent -- applicable_rate: 34.00% }
  ]

  # La cuota fija de cada fila es independiente de los tramos anteriores.
  definition gross_tax equals
    let base_amount equals decimal of theoretical_taxable_base in
    $1 * (if theoretical_taxable_base >= $781,916.75 then
      195382.76 + (base_amount - 781916.75) * 34.00%
    else if theoretical_taxable_base >= $390,958.37 then
      79072.64 + (base_amount - 390958.37) * 29.75%
    else if theoretical_taxable_base >= $234,695.23 then
      39225.54 + (base_amount - 234695.23) * 25.50%
    else if theoretical_taxable_base >= $156,503.55 then
      22609.81 + (base_amount - 156503.55) * 21.25%
    else if theoretical_taxable_base >= $117,407.71 then
      15298.89 + (base_amount - 117407.71) * 18.70%
    else if theoretical_taxable_base >= $78,311.88 then
      8984.91 + (base_amount - 78311.88) * 16.15%
    else if theoretical_taxable_base >= $70,480.69 then
      7786.74 + (base_amount - 70480.69) * 15.30%
    else if theoretical_taxable_base >= $62,649.50 then
      6655.13 + (base_amount - 62649.50) * 14.45%
    else if theoretical_taxable_base >= $54,818.31 then
      5590.09 + (base_amount - 54818.31) * 13.60%
    else if theoretical_taxable_base >= $46,987.13 then
      4591.61 + (base_amount - 46987.13) * 12.75%
    else if theoretical_taxable_base >= $39,155.94 then
      3659.70 + (base_amount - 39155.94) * 11.90%
    else if theoretical_taxable_base >= $31,324.75 then
      2794.36 + (base_amount - 31324.75) * 11.05%
    else if theoretical_taxable_base >= $23,493.56 then
      1995.58 + (base_amount - 23493.56) * 10.20%
    else if theoretical_taxable_base >= $15,662.38 then
      1263.36 + (base_amount - 15662.38) * 9.35%
    else if theoretical_taxable_base >= $7,993.46 then
      611.50 + (base_amount - 7993.46) * 8.50%
    else 0.00 + (base_amount - 0.00) * 7.65%)
```
