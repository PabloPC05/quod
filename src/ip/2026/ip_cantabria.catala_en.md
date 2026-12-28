> Module Ip_cantabria
> Using Fiscal_types
> Using Fiscal_math

# W7-IPC — Patrimonio autonómico 2026 · Cantabria

Fuente fijada: `sources/ccaa/2026/cantabria/` y `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

### CCAA_CANTABRIA 3

###### Artículo 3. Mínimo exento del Impuesto sobre el Patrimonio.

De acuerdo con lo previsto en el artículo 47.1.a de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, el mínimo exento en el Impuesto sobre el Patrimonio se fija con carácter general en 700.000 euros.

### CCAA_CANTABRIA 4

###### Artículo 4. Tipo de gravamen del Impuesto sobre el Patrimonio.

De acuerdo con lo previsto en el artículo 47.1.b) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, la base liquidable del Impuesto será gravada conforme a la siguiente escala:

| Base liquidable (Hasta euros) | Cuota íntegra (Euros) | Resto Base liquidable (Hasta euros) | Tipo aplicable (Por ciento) |
| --- | --- | --- | --- |
| 0 | 0 | 167.129,45 | 0,24 |
| 167.129,45 | 401,11 | 167.123,43 | 0,36 |
| 334.252,88 | 1.002,75 | 334.246,87 | 0,61 |
| 668.499,75 | 3.041,66 | 668.499,76 | 1,09 |
| 1.336.999,51 | 10.328,31 | 1.336.999,50 | 1,57 |
| 2.673.999,01 | 31.319,20 | 2.673.999,02 | 2,06 |
| 5.347.998,03 | 86.403,58 | 5.347.998,03 | 2,54 |
| 10.695.996,06 | 222.242,73 | En adelante. | 3,03 |

```catala-metadata
declaration scope IpCantabriaParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpCantabriaRegionalGrossTax:
  input liquidable_base content money
  output regional_gross_tax content money
```

```catala
scope IpCantabriaParameters:
  definition regional_minimum_approved equals true
  definition regional_minimum_amount equals $700,000.00
  definition regional_scale_approved equals true
  definition regional_scale_brackets equals
    [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.24% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.36% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.61% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.09% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.57% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.06% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.54% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.03% }]
scope IpCantabriaRegionalGrossTax:
  definition regional_gross_tax equals if liquidable_base < $167,129.45 then money of ((decimal of $0.00) + (((decimal of (Money.max of $0.00, liquidable_base)) - (decimal of $0.00)) * 0.24%)) else (if liquidable_base < $334,252.88 then money of ((decimal of $401.11) + (((decimal of (Money.max of $167,129.45, liquidable_base)) - (decimal of $167,129.45)) * 0.36%)) else (if liquidable_base < $668,499.75 then money of ((decimal of $1,002.75) + (((decimal of (Money.max of $334,252.88, liquidable_base)) - (decimal of $334,252.88)) * 0.61%)) else (if liquidable_base < $1,336,999.51 then money of ((decimal of $3,041.66) + (((decimal of (Money.max of $668,499.75, liquidable_base)) - (decimal of $668,499.75)) * 1.09%)) else (if liquidable_base < $2,673,999.01 then money of ((decimal of $10,328.31) + (((decimal of (Money.max of $1,336,999.51, liquidable_base)) - (decimal of $1,336,999.51)) * 1.57%)) else (if liquidable_base < $5,347,998.03 then money of ((decimal of $31,319.20) + (((decimal of (Money.max of $2,673,999.01, liquidable_base)) - (decimal of $2,673,999.01)) * 2.06%)) else (if liquidable_base < $10,695,996.06 then money of ((decimal of $86,403.58) + (((decimal of (Money.max of $5,347,998.03, liquidable_base)) - (decimal of $5,347,998.03)) * 2.54%)) else (money of ((decimal of $222,242.73) + (((decimal of (Money.max of $10,695,996.06, liquidable_base)) - (decimal of $10,695,996.06)) * 3.03%)))))))))

```
