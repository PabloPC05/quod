> Module Ip_murcia
> Using Fiscal_math

# W7-IPC-15 · Ip_murcia · 2026

`sources/ccaa/2026/murcia/BOE-A-2011-10542.md`

###### Artículo 13. Tipo de gravamen.

Con efectos desde el 1 de enero de 2025, la cuota íntegra del impuesto regulada en el artículo 30 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se obtendrá aplicando a la base liquidable los tipos que se indican en la siguiente escala:

| Base liquidable – Hasta euros | Cuota – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 167.129,45 | 0,2 |
| 167.129,45 | 334,26 | 167.123,43 | 0,3 |
| 334.252,88 | 835,63 | 334.246,87 | 0,5 |
| 668.499,75 | 2.506,86 | 668.499,76 | 0,9 |
| 1.336.999,51 | 8.523,36 | 1.336.999,50 | 1,3 |
| 2.673.999,01 | 25.904,35 | 2.673.999,02 | 1,7 |
| 5.347.998,03 | 71.362,33 | 5.347.998,03 | 2,1 |
| 10.695.996,06 | 183.670,29 | En adelante | 3,5 |

###### Artículo 13 Bis. Deducción por aportaciones a proyectos de excepcional interés público regional.

De acuerdo con lo previsto en el artículo 47.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece una deducción en la cuota íntegra del impuesto del 100% del importe en dinero destinado durante el año posterior a la fecha de devengo a proyectos de excepcional interés público regional.

Esta deducción se aplicará con posterioridad a las deducciones y bonificaciones reguladas por la normativa del Estado.

El Consejo de Gobierno determinará los proyectos que serán considerados de excepcional interés público regional a los efectos de la presente deducción, así como la duración de los citados proyectos y las líneas básicas de las actuaciones que den derecho a la presente deducción.

Para la aplicación del beneficio fiscal se exigirá la acreditación de las aportaciones deducibles, que se justificarán mediante certificación expedida por la entidad beneficiaria.

###### Disposición transitoria segunda. Bonificación en el Impuesto sobre el Patrimonio.

Mientras esté vigente el Impuesto Temporal de Solidaridad de las Grandes Fortunas, el contribuyente podrá aplicar una bonificación autonómica determinada por la diferencia, si la hubiere, entre la total cuota íntegra del impuesto sobre el patrimonio, una vez aplicado el límite conjunto establecido en el artículo 31 de la Ley 19/1991, de 6 de junio, y la total cuota íntegra correspondiente al Impuesto Temporal de Solidaridad de las Grandes Fortunas, una vez aplicado el límite conjunto establecido en el artículo 3.doce de la Ley 38/2022, de 27 de diciembre.

```catala-metadata
declaration scope IpMurciaParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpMurciaRegionalGrossTax:
  input liquidable_base content money
  output regional_gross_tax content money

declaration scope IpMurciaProjectContribution:
  input project_contribution content money
  input contribution_date content date
  input accrual_date content date
  output eligible_project_contribution content money

declaration scope IpMurciaRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  input itsgf_net_gross_tax content money
  input claims_difference_bonus content boolean
  input project_contributions content money
  output regional_deduction_amount content money
  output regional_bonus_amount content money
  output deductions_and_bonuses_amount content money
```

```catala
scope IpMurciaParameters:
  definition regional_minimum_approved equals false
  definition regional_minimum_amount equals $0.00
  definition regional_scale_approved equals true
  definition regional_scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }
  ]

scope IpMurciaRegionalGrossTax:
  # ADR 080 §2
  definition regional_gross_tax equals
    let base_amount equals Money.positive of liquidable_base in
    money of (
      if base_amount >= $10,695,996.06 then
        (decimal of $183,670.29) + (decimal of (base_amount - $10,695,996.06)) * 3.5%
      else if base_amount >= $5,347,998.03 then
        (decimal of $71,362.33) + (decimal of (base_amount - $5,347,998.03)) * 2.1%
      else if base_amount >= $2,673,999.01 then
        (decimal of $25,904.35) + (decimal of (base_amount - $2,673,999.01)) * 1.7%
      else if base_amount >= $1,336,999.51 then
        (decimal of $8,523.36) + (decimal of (base_amount - $1,336,999.51)) * 1.3%
      else if base_amount >= $668,499.75 then
        (decimal of $2,506.86) + (decimal of (base_amount - $668,499.75)) * 0.9%
      else if base_amount >= $334,252.88 then
        (decimal of $835.63) + (decimal of (base_amount - $334,252.88)) * 0.5%
      else if base_amount >= $167,129.45 then
        (decimal of $334.26) + (decimal of (base_amount - $167,129.45)) * 0.3%
      else (decimal of base_amount) * 0.2%)

declaration available_tax content money
  depends on gross content money, foreign_deduction content money, ceuta_bonus content money
  equals Money.positive of (gross - (Money.positive of foreign_deduction) - (Money.positive of ceuta_bonus))

scope IpMurciaProjectContribution:
  definition eligible_project_contribution equals
    if (Date.get_year of contribution_date) = (Date.get_year of accrual_date) + 1
    then Money.positive of project_contribution
    else $0.00

scope IpMurciaRelief:
  definition regional_deduction_amount equals
    Money.min of (Money.positive of project_contributions),
      (available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus)

  label unclaimed_bonus
  definition regional_bonus_amount equals $0.00
  exception unclaimed_bonus
  definition regional_bonus_amount
    under condition claims_difference_bonus
    consequence equals
      let balance equals available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus in
      Money.min of (balance - regional_deduction_amount),
        (Money.positive of (net_gross_tax - (Money.positive of itsgf_net_gross_tax)))

  definition deductions_and_bonuses_amount equals
    let balance equals available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus in
    (Money.positive of net_gross_tax) - balance + regional_deduction_amount + regional_bonus_amount
```
