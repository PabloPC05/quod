> Module Ip_illes_balears
> Using Fiscal_types
> Using Fiscal_math

# W7-IPC — Patrimonio autonómico 2026 · Illes Balears

Fuente fijada: `sources/ccaa/2026/illes_balears/` y `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

### CCAA_ILLES_BALEARS 8

###### Artículo 8. Mínimo exento.

La base imponible de los sujetos pasivos por obligación personal de contribuir que residen habitualmente en las Illes Balears se reducirá, en concepto de mínimo exento, en el importe de 3.000.000 de euros.

### CCAA_ILLES_BALEARS 9

###### Artículo 9. Tipo de gravamen.

La base liquidable del impuesto se grava de acuerdo con la escala siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable desde (euros) | Cuota íntegra (euros) | Resto de base liquidable hasta (euros) | Tipo aplicable (%) |
| 0 | 0 | 170.472,04 | 0,28 |
| 170.472,04 | 477,32 | 170.465 | 0,41 |
| 340.937,04 | 1.176,23 | 340.932,71 | 0,69 |
| 681.869,75 | 3.528,67 | 654.869,76 | 1,24 |
| 1.336.739,51 | 11.649,06 | 1.390.739,49 | 1,79 |
| 2.727.479 | 36.543,30 | 2.727.479 | 2,35 |
| 5.454.958 | 100.639,06 | 5.454.957,99 | 2,90 |
| 10.909.915,99 | 258.832,84 | En adelante | 3,45 |

### CCAA_ILLES_BALEARS 9 bis

###### Artículo 9 bis. Bonificación para los bienes de consumo cultural.

Se establece una bonificación autonómica del 90 % de la parte proporcional de la cuota que corresponda a la titularidad de pleno dominio de los bienes de consumo cultural a los cuales hace referencia al artículo 5 de la Ley 3/2015, de 23 de marzo, por la que la que se regula el consumo cultural y el mecenazgo cultural, científico y de desarrollo tecnológico, y se establecen medidas tributarias.

```catala-metadata
declaration scope IpIllesBalearsParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpIllesBalearsRegionalGrossTax:
  input liquidable_base content money
  output regional_gross_tax content money

declaration scope IpIllesBalearsRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  input net_wealth content money
  input cultural_assets_value content money
  output regional_bonus_amount content money
  output deductions_and_bonuses_amount content money
```

```catala
scope IpIllesBalearsParameters:
  definition regional_minimum_approved equals true
  definition regional_minimum_amount equals $3,000,000.00
  definition regional_scale_approved equals true
  definition regional_scale_brackets equals
    [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $170,472.04 -- applicable_rate: 0.28% }; Fiscal_math.ScaleBracket { -- bracket_floor: $170,472.04 -- bracket_width: Present content $170,465.00 -- applicable_rate: 0.41% }; Fiscal_math.ScaleBracket { -- bracket_floor: $340,937.04 -- bracket_width: Present content $340,932.71 -- applicable_rate: 0.69% }; Fiscal_math.ScaleBracket { -- bracket_floor: $681,869.75 -- bracket_width: Present content $654,869.76 -- applicable_rate: 1.24% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,739.51 -- bracket_width: Present content $1,390,739.49 -- applicable_rate: 1.79% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,727,479.00 -- bracket_width: Present content $2,727,479.00 -- applicable_rate: 2.35% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,454,958.00 -- bracket_width: Present content $5,454,957.99 -- applicable_rate: 2.90% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,909,915.99 -- bracket_width: Absent -- applicable_rate: 3.45% }]
scope IpIllesBalearsRegionalGrossTax:
  definition regional_gross_tax equals if liquidable_base < $170,472.04 then money of ((decimal of $0.00) + (((decimal of (Money.max of $0.00, liquidable_base)) - (decimal of $0.00)) * 0.28%)) else (if liquidable_base < $340,937.04 then money of ((decimal of $477.32) + (((decimal of (Money.max of $170,472.04, liquidable_base)) - (decimal of $170,472.04)) * 0.41%)) else (if liquidable_base < $681,869.75 then money of ((decimal of $1,176.23) + (((decimal of (Money.max of $340,937.04, liquidable_base)) - (decimal of $340,937.04)) * 0.69%)) else (if liquidable_base < $1,336,739.51 then money of ((decimal of $3,528.67) + (((decimal of (Money.max of $681,869.75, liquidable_base)) - (decimal of $681,869.75)) * 1.24%)) else (if liquidable_base < $2,727,479.00 then money of ((decimal of $11,649.06) + (((decimal of (Money.max of $1,336,739.51, liquidable_base)) - (decimal of $1,336,739.51)) * 1.79%)) else (if liquidable_base < $5,454,958.00 then money of ((decimal of $36,543.30) + (((decimal of (Money.max of $2,727,479.00, liquidable_base)) - (decimal of $2,727,479.00)) * 2.35%)) else (if liquidable_base < $10,909,915.99 then money of ((decimal of $100,639.06) + (((decimal of (Money.max of $5,454,958.00, liquidable_base)) - (decimal of $5,454,958.00)) * 2.90%)) else (money of ((decimal of $258,832.84) + (((decimal of (Money.max of $10,909,915.99, liquidable_base)) - (decimal of $10,909,915.99)) * 3.45%)))))))))

scope IpIllesBalearsRelief:
  definition regional_bonus_amount equals
    money of
      (((decimal of (Money.max of $0, net_gross_tax))
        - (decimal of (Money.min of (Money.max of $0, net_gross_tax),
            ((Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus)))))
        * (if net_wealth <= $0 then 0.0
          else if (decimal of (Money.max of $0, cultural_assets_value)) >= (decimal of net_wealth) then 1.0
          else (decimal of (Money.max of $0, cultural_assets_value)) / (decimal of net_wealth))
        * 90%)
  definition deductions_and_bonuses_amount equals
    Money.min of (Money.max of $0, net_gross_tax),
      ((Money.max of $0, foreign_tax_deduction) + (Money.max of $0, ceuta_melilla_bonus)
        + regional_bonus_amount)
```
