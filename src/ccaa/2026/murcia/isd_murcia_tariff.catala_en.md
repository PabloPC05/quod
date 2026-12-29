> Module Isd_murcia_tariff
> Using Fiscal_math

# W8-MU-05 · ISD 2026 · Región de Murcia · tarifa y selección de base

## `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:1021-1043`

###### Artículo 5. Tarifa del Impuesto de Sucesiones y Donaciones.

La tarifa aplicable al Impuesto de Sucesiones y Donaciones vigente al 1 de enero de 2013 será la siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable aplicable hasta – Euros | Cuota íntegra – Euros | Resto base liquidable hasta – Euros | Tipo porcentaje aplicable |
| 0,00 | 0,00 | 7.993,46 | 7,65 |
| 7.993,46 | 611,50 | 7.987,45 | 8,50 |
| 15.980,91 | 1.290,43 | 7.987,45 | 9,35 |
| 23.968,36 | 2.037,26 | 7.987,45 | 10,20 |
| 31.955,81 | 2.851,98 | 7.987,45 | 11,05 |
| 39.943,26 | 3.734,59 | 7.987,46 | 11,90 |
| 47.930,72 | 4.685,10 | 7.987,45 | 12,75 |
| 55.918,17 | 5.703,50 | 7.987,45 | 13,60 |
| 63.905,62 | 6.789,79 | 7.987,45 | 14,45 |
| 71.893,07 | 7.943,98 | 7.987,45 | 15,30 |
| 79.880,52 | 9.166,06 | 39.877,15 | 16,15 |
| 119.757,67 | 15.606,22 | 39.877,16 | 18,70 |
| 159.634,83 | 23.063,25 | 79.754,30 | 21,25 |
| 239.389,13 | 40.011,04 | 159.388,41 | 25,50 |
| 398.777,54 | 80.655,08 | 398.777,54 | 31,75 |
| 797.555,08 | 207.266,95 | En adelante | 36,50 |

```catala-metadata
declaration scope IsdMurciaTariff:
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

```catala
scope IsdMurciaTariff:
  assertion if is_inheritance then donation_base = $0 and donation_theoretical_base = $0
            else inheritance_base = $0 and inheritance_theoretical_base = $0

  definition reduced_taxable_base equals
    Money.positive of (if is_inheritance then inheritance_base else donation_base)
  definition theoretical_taxable_base equals
    Money.positive of (if is_inheritance then inheritance_theoretical_base else donation_theoretical_base)

  # ADR 082 §1.5. La cuota fija de cada fila se toma de la segunda columna.

  definition applicable_scale equals [
      Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,993.46 -- applicable_rate: 7.65% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $7,993.46 -- bracket_width: Present content $7,987.45 -- applicable_rate: 8.50% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $15,980.91 -- bracket_width: Present content $7,987.45 -- applicable_rate: 9.35% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $23,968.36 -- bracket_width: Present content $7,987.45 -- applicable_rate: 10.20% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $31,955.81 -- bracket_width: Present content $7,987.45 -- applicable_rate: 11.05% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $39,943.26 -- bracket_width: Present content $7,987.46 -- applicable_rate: 11.90% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $47,930.72 -- bracket_width: Present content $7,987.45 -- applicable_rate: 12.75% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $55,918.17 -- bracket_width: Present content $7,987.45 -- applicable_rate: 13.60% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $63,905.62 -- bracket_width: Present content $7,987.45 -- applicable_rate: 14.45% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $71,893.07 -- bracket_width: Present content $7,987.45 -- applicable_rate: 15.30% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $79,880.52 -- bracket_width: Present content $39,877.15 -- applicable_rate: 16.15% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $119,757.67 -- bracket_width: Present content $39,877.16 -- applicable_rate: 18.70% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $159,634.83 -- bracket_width: Present content $79,754.30 -- applicable_rate: 21.25% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $239,389.13 -- bracket_width: Present content $159,388.41 -- applicable_rate: 25.50% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $398,777.54 -- bracket_width: Present content $398,777.54 -- applicable_rate: 31.75% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $797,555.08 -- bracket_width: Absent -- applicable_rate: 36.50% }
    ]

  definition gross_tax equals
    let base_amount equals decimal of theoretical_taxable_base in
    money of (
      if base_amount < 7993.46 then 0.00 + (base_amount - 0.00) * 7.65%
      else if base_amount < 15980.91 then 611.50 + (base_amount - 7993.46) * 8.50%
      else if base_amount < 23968.36 then 1290.43 + (base_amount - 15980.91) * 9.35%
      else if base_amount < 31955.81 then 2037.26 + (base_amount - 23968.36) * 10.20%
      else if base_amount < 39943.26 then 2851.98 + (base_amount - 31955.81) * 11.05%
      else if base_amount < 47930.72 then 3734.59 + (base_amount - 39943.26) * 11.90%
      else if base_amount < 55918.17 then 4685.10 + (base_amount - 47930.72) * 12.75%
      else if base_amount < 63905.62 then 5703.50 + (base_amount - 55918.17) * 13.60%
      else if base_amount < 71893.07 then 6789.79 + (base_amount - 63905.62) * 14.45%
      else if base_amount < 79880.52 then 7943.98 + (base_amount - 71893.07) * 15.30%
      else if base_amount < 119757.67 then 9166.06 + (base_amount - 79880.52) * 16.15%
      else if base_amount < 159634.83 then 15606.22 + (base_amount - 119757.67) * 18.70%
      else if base_amount < 239389.13 then 23063.25 + (base_amount - 159634.83) * 21.25%
      else if base_amount < 398777.54 then 40011.04 + (base_amount - 239389.13) * 25.50%
      else if base_amount < 797555.08 then 80655.08 + (base_amount - 398777.54) * 31.75%
      else 207266.95 + (base_amount - 797555.08) * 36.50%)
```
