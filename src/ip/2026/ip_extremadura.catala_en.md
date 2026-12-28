> Module Ip_extremadura
> Using Fiscal_math

# W7-IPC-11 · Ip_extremadura · 2026

`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md`

###### Artículo 14. Mínimo exento general y para personas con discapacidad.

1\. En el supuesto de obligación personal, con carácter general, la base imponible se reducirá, en concepto de mínimo exento, en el importe de 500.000 euros.

2\. No obstante, para los contribuyentes que tengan la consideración legal de personas con discapacidad, ese mínimo exento será el siguiente:

a) 600.000 euros, si el grado de discapacidad fuera igual o superior al 33 % e inferior al 50 %.

b) 700.000 euros, si el grado de discapacidad fuera igual o superior al 50 % e inferior al 65 %.

c) 800.000 euros, si el grado de discapacidad fuera igual o superior al 65 %.

3\. Para aplicar el mínimo exento señalado en el apartado anterior, el contribuyente deberá tener reconocida una incapacidad permanente, estar judicialmente incapacitado, que se haya establecido la curatela representativa del contribuyente o que tenga reconocido alguno de los grados de discapacidad que en él se indican.

A estos efectos, el grado de discapacidad o la incapacitación serán reconocidas o declaradas por el órgano administrativo o judicial competente, de acuerdo con la normativa aplicable.

###### Artículo 15. Tipo de gravamen.

La cuota íntegra del impuesto regulada en el artículo 30 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se obtendrá aplicando a la base liquidable los tipos que se indican en la siguiente escala:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0 | 167.129,45 | 0,30 |
| 167.129,45 | 501,39 | 167.123,43 | 0,45 |
| 334.252,88 | 1.253,44 | 334.246,87 | 0,75 |
| 668.499,75 | 3.760,30 | 668.499,76 | 1,35 |
| 1.336.999,01 | 12.785,04 | 1.336.999,50 | 1,95 |
| 2.673.999,01 | 38.856,53 | 2.673.999,02 | 2,55 |
| 5.347.998,03 | 107.043,51 | 5.347.998,03 | 3,15 |
| 10.695.996,06 | 275.505,45 | En adelante. | 3,75 |

###### Artículo 15 bis. Bonificación general.

Con posterioridad a las deducciones y bonificaciones reguladas por la normativa del Estado se aplicará, sobre la cuota resultante, una bonificación autonómica del 100 por 100 de dicha cuota si esta es positiva.

```catala-metadata
declaration scope IpExtremaduraParameters:
  input disability_percentage content decimal
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpExtremaduraRegionalGrossTax:
  input liquidable_base content money
  output regional_gross_tax content money

declaration scope IpExtremaduraRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  output regional_bonus_amount content money
  output deductions_and_bonuses_amount content money
```

```catala
scope IpExtremaduraParameters:
  definition regional_minimum_approved equals true
  label general_minimum
  definition regional_minimum_amount equals $500,000.00
  exception general_minimum
  definition regional_minimum_amount
    under condition disability_percentage >= 33%
    consequence equals
      if disability_percentage >= 65% then $800,000.00
      else if disability_percentage >= 50% then $700,000.00
      else $600,000.00
  definition regional_scale_approved equals true
  definition regional_scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.01 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.95% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.55% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 3.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.75% }
  ]

scope IpExtremaduraRegionalGrossTax:
  # ADR 080 §2
  definition regional_gross_tax equals
    let base_amount equals Money.positive of liquidable_base in
    money of (
      if base_amount >= $10,695,996.06 then
        (decimal of $275,505.45) + (decimal of (base_amount - $10,695,996.06)) * 3.75%
      else if base_amount >= $5,347,998.03 then
        (decimal of $107,043.51) + (decimal of (base_amount - $5,347,998.03)) * 3.15%
      else if base_amount >= $2,673,999.01 then
        (decimal of $38,856.53) + (decimal of (base_amount - $2,673,999.01)) * 2.55%
      else if base_amount >= $1,336,999.01 then
        (decimal of $12,785.04) + (decimal of (base_amount - $1,336,999.01)) * 1.95%
      else if base_amount >= $668,499.75 then
        (decimal of $3,760.30) + (decimal of (base_amount - $668,499.75)) * 1.35%
      else if base_amount >= $334,252.88 then
        (decimal of $1,253.44) + (decimal of (base_amount - $334,252.88)) * 0.75%
      else if base_amount >= $167,129.45 then
        (decimal of $501.39) + (decimal of (base_amount - $167,129.45)) * 0.45%
      else (decimal of base_amount) * 0.30%)

declaration available_tax content money
  depends on gross content money, foreign_deduction content money, ceuta_bonus content money
  equals Money.positive of (gross - (Money.positive of foreign_deduction) - (Money.positive of ceuta_bonus))

scope IpExtremaduraRelief:
  definition regional_bonus_amount equals
    available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus

  definition deductions_and_bonuses_amount equals Money.positive of net_gross_tax
```
