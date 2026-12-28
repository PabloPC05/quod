> Module Ip_comunitat_valenciana
> Using Fiscal_math

# W7-IPC-10 · Ip_comunitat_valenciana · 2026

`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`

###### Artículo 8. Mínimo exento.

La base imponible de los sujetos pasivos por obligación personal del impuesto que residan habitualmente en la Comunitat Valenciana se reduce, en concepto de mínimo exento, en 2.000.000 euros.

###### Artículo 9. Escala del impuesto.

La base liquidable resultante de la aplicación de lo dispuesto en el artículo anterior se graba a los tipos de la escala siguiente:

| Base liquidable hasta euros | Cuota euros | Resto base liquidable hasta euros | Tipo aplicable porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0 | 167.129,45 | 0,25 |
| 167.129,45 | 417,82 | 167.123,43 | 0,37 |
| 334.252,88 | 1.036,18 | 334.246,87 | 0,62 |
| 668.499,75 | 3.108,51 | 668.499,76 | 1,12 |
| 1.336.999,51 | 10.595,71 | 1.336.999,50 | 1,62 |
| 2.673.999,01 | 32.255,10 | 2.673.999,02 | 2,12 |
| 5.347.998,03 | 88.943,88 | 5.347.998,03 | 2,62 |
| 10.695.996,06 | 229.061,43 | En adelante | 3,5 |

###### Artículo 9 bis. Deducciones.

Será de aplicación una deducción del 100 % de la parte de la cuota íntegra del impuesto que, de forma proporcional, corresponda al valor de las acciones o participaciones en Empresas Emergentes de la Comunitat Valenciana, así como al valor de los préstamos concedidos a favor de estas.

Las acciones deberán permanecer en el patrimonio de las personas contribuyentes durante un período mínimo de tres años.

En el caso de operaciones de financiación, el plazo de vencimiento del préstamo deberá ser igual o superior a tres años, y no podrá amortizarse más del 40 % anual del importe del principal.

```catala-metadata
declaration scope IpComunitatValencianaParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpComunitatValencianaRegionalGrossTax:
  input liquidable_base content money
  output regional_gross_tax content money

declaration scope IpComunitatValencianaStartupInvestment:
  input investment_value content money
  input is_loan content boolean
  input term_in_years content integer
  input maximum_annual_principal_repayment_rate content decimal
  output eligible_investment_value content money

declaration scope IpComunitatValencianaRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  input net_wealth content money
  input eligible_startup_shares_value content money
  input eligible_startup_loans_value content money
  output regional_deduction_amount content money
  output deductions_and_bonuses_amount content money
```

```catala
scope IpComunitatValencianaParameters:
  definition regional_minimum_approved equals true
  definition regional_minimum_amount equals $2,000,000.00
  definition regional_scale_approved equals true
  definition regional_scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.37% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.62% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.62% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.62% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }
  ]

scope IpComunitatValencianaRegionalGrossTax:
  # ADR 080 §2
  definition regional_gross_tax equals
    let base_amount equals Money.positive of liquidable_base in
    money of (
      if base_amount >= $10,695,996.06 then
        (decimal of $229,061.43) + (decimal of (base_amount - $10,695,996.06)) * 3.5%
      else if base_amount >= $5,347,998.03 then
        (decimal of $88,943.88) + (decimal of (base_amount - $5,347,998.03)) * 2.62%
      else if base_amount >= $2,673,999.01 then
        (decimal of $32,255.10) + (decimal of (base_amount - $2,673,999.01)) * 2.12%
      else if base_amount >= $1,336,999.51 then
        (decimal of $10,595.71) + (decimal of (base_amount - $1,336,999.51)) * 1.62%
      else if base_amount >= $668,499.75 then
        (decimal of $3,108.51) + (decimal of (base_amount - $668,499.75)) * 1.12%
      else if base_amount >= $334,252.88 then
        (decimal of $1,036.18) + (decimal of (base_amount - $334,252.88)) * 0.62%
      else if base_amount >= $167,129.45 then
        (decimal of $417.82) + (decimal of (base_amount - $167,129.45)) * 0.37%
      else (decimal of base_amount) * 0.25%)

declaration available_tax content money
  depends on gross content money, foreign_deduction content money, ceuta_bonus content money
  equals Money.positive of (gross - (Money.positive of foreign_deduction) - (Money.positive of ceuta_bonus))

declaration asset_share content decimal
  depends on asset_value content money, wealth content money
  equals
    if wealth <= $0.00 then 0.0
    else (decimal of (Money.min of wealth, (Money.positive of asset_value))) / (decimal of wealth)

scope IpComunitatValencianaStartupInvestment:
  label holding_period
  definition eligible_investment_value equals
    if term_in_years >= 3 then Money.positive of investment_value else $0.00
  exception holding_period
  definition eligible_investment_value
    under condition is_loan and maximum_annual_principal_repayment_rate > 40%
    consequence equals $0.00

scope IpComunitatValencianaRelief:
  definition regional_deduction_amount equals
    let balance equals available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus in
    let investment equals (Money.positive of eligible_startup_shares_value)
      + (Money.positive of eligible_startup_loans_value) in
    money of ((decimal of balance) * (asset_share of investment, net_wealth))

  definition deductions_and_bonuses_amount equals
    let balance equals available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus in
    (Money.positive of net_gross_tax) - balance + regional_deduction_amount
```
