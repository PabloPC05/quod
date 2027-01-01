> Module Ip_asturias
> Using Fiscal_types
> Using Fiscal_math

# W7-IPC — Patrimonio autonómico 2026 · Asturias

Fuente fijada: `sources/ccaa/2026/asturias/` y `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

### CCAA_ASTURIAS 15

###### Artículo 15. Escala aplicable a la base liquidable.

La cuota íntegra del impuesto regulada en el artículo 30 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se obtendrá aplicando a la base liquidable los tipos que se indican en la siguiente escala:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0,00 |  | 167.129,45 | 0,22 |
| 167.129,45 | 367,68 | 167.123,43 | 0,33 |
| 334.252,88 | 919,19 | 334.246,87 | 0,56 |
| 668.499,75 | 2.790,97 | 668.499,76 | 1,02 |
| 1.336.999,51 | 9.609,67 | 1.336.999,50 | 1,48 |
| 2.673.999,01 | 29.397,26 | 2.673.999,02 | 1,97 |
| 5.347.998,03 | 82.075,05 | 5.347.998,03 | 2,48 |
| 10.695.996,06 | 214.705,40 | en adelante | 3,00 |

### CCAA_ASTURIAS 16

###### Artículo 16. Bonificación de los patrimonios especialmente protegidos de contribuyentes con discapacidad.

Si entre los bienes o derechos de contenido económico computados para la determinación de la base imponible se incluyen aquéllos que forman parte del patrimonio especialmente protegido del contribuyente constituido al amparo de la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria con esta finalidad, podrá aplicarse una bonificación del 99 por ciento en la parte de la cuota que proporcionalmente corresponda a dichos bienes o derechos.

```catala-metadata
declaration scope IpAsturiasParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpAsturiasRegionalGrossTax:
  input liquidable_base content money
  output regional_gross_tax content money

declaration scope IpAsturiasRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  input net_wealth content money
  input protected_assets_value content money
  output regional_bonus_amount content money
  output deductions_and_bonuses_amount content money
```

```catala
scope IpAsturiasParameters:
  definition regional_minimum_approved equals false
  definition regional_minimum_amount equals $0.00
  definition regional_scale_approved equals true
  definition regional_scale_brackets equals
    [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.22% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.33% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.56% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.02% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.48% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.97% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.48% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.00% }]
scope IpAsturiasRegionalGrossTax:
  definition regional_gross_tax equals if liquidable_base < $167,129.45 then money of ((decimal of $0.00) + (((decimal of (Money.max of $0.00, liquidable_base)) - (decimal of $0.00)) * 0.22%)) else (if liquidable_base < $334,252.88 then money of ((decimal of $367.68) + (((decimal of (Money.max of $167,129.45, liquidable_base)) - (decimal of $167,129.45)) * 0.33%)) else (if liquidable_base < $668,499.75 then money of ((decimal of $919.19) + (((decimal of (Money.max of $334,252.88, liquidable_base)) - (decimal of $334,252.88)) * 0.56%)) else (if liquidable_base < $1,336,999.51 then money of ((decimal of $2,790.97) + (((decimal of (Money.max of $668,499.75, liquidable_base)) - (decimal of $668,499.75)) * 1.02%)) else (if liquidable_base < $2,673,999.01 then money of ((decimal of $9,609.67) + (((decimal of (Money.max of $1,336,999.51, liquidable_base)) - (decimal of $1,336,999.51)) * 1.48%)) else (if liquidable_base < $5,347,998.03 then money of ((decimal of $29,397.26) + (((decimal of (Money.max of $2,673,999.01, liquidable_base)) - (decimal of $2,673,999.01)) * 1.97%)) else (if liquidable_base < $10,695,996.06 then money of ((decimal of $82,075.05) + (((decimal of (Money.max of $5,347,998.03, liquidable_base)) - (decimal of $5,347,998.03)) * 2.48%)) else (money of ((decimal of $214,705.40) + (((decimal of (Money.max of $10,695,996.06, liquidable_base)) - (decimal of $10,695,996.06)) * 3.00%)))))))))

scope IpAsturiasRelief:
  definition regional_bonus_amount equals
    money of
      (((decimal of (Money.max of $0, net_gross_tax))
        - (decimal of (Money.min of (Money.max of $0, net_gross_tax),
            ((Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus)))))
        * (if net_wealth <= $0 then 0.0
          else if (decimal of (Money.max of $0, protected_assets_value)) >= (decimal of net_wealth) then 1.0
          else (decimal of (Money.max of $0, protected_assets_value)) / (decimal of net_wealth))
        * 99%)
  definition deductions_and_bonuses_amount equals
    Money.min of (Money.max of $0, net_gross_tax),
      ((Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus)
        + regional_bonus_amount)
```
