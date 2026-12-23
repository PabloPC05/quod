> Module Itsgf_gross_tax
> Using Fiscal_math
> Using Fiscal_types

# W5-IP-23 — Devengo, mínimo exento y escala estatal del ITSGF

La tarifa se representa con `Fiscal_math.ProgressiveScale`. Cada tramo contiene su límite inferior, amplitud y tipo marginal; la última amplitud es ausente.

Nueve. Base liquidable. La base imponible se reducirá, en concepto de mínimo exento, en 700.000 euros.

Diez. Devengo. El impuesto se devengará el 31 de diciembre de cada año y afectará al patrimonio neto del cual sea titular el sujeto pasivo en dicha fecha.

Once. Cuota íntegra. La base liquidable del impuesto será gravada a los tipos de la siguiente escala:

| Base liquidable – Hasta euros | Cuota – Euros | Resto Base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 3.000.000,00 | 0,00 |
| 3.000.000,00 | 0,00 | 2.347.998,03 | 1,7 |
| 5.347.998,03 | 39.915,97 | 5.347.998,03 | 2,1 |
| 10.695.996,06 | 152.223,93 | En adelante | 3,5 |

```catala-metadata
# Art. 3, apartados Nueve a Once, de la Ley 38/2022: base liquidable del Impuesto Temporal de
# Solidaridad de las Grandes Fortunas (mínimo exento de 700.000 euros), devengo el 31 de diciembre y
# escala de cuatro tramos, con un primer tramo al 0 por 100 hasta 3.000.000 de euros. El impuesto no
# es cedible, así que la escala es única y estatal.
declaration scope ItsgfAccrual:
  # Art. 3.Diez L38/2022: «El impuesto se devengará el 31 de diciembre de cada año y afectará al
  # patrimonio neto del cual sea titular el sujeto pasivo en dicha fecha».
  input tax_year content integer
  output accrual_date content date

declaration scope ItsgfLiquidableBase:
  # Art. 3.Nueve L38/2022: «La base imponible se reducirá, en concepto de mínimo exento, en 700.000
  # euros». A diferencia del art. 28.uno LIP, la cifra no la puede variar una Comunidad Autónoma.
  input taxable_base content money
  output liquidable_base content money

declaration scope ItsgfStateScale:
  # Art. 3.Once L38/2022: la tabla de cuatro tramos del precepto, sin escala autonómica porque el
  # art. 3.Dos.2 L38/2022 dice que «El impuesto no podrá ser objeto de cesión a las Comunidades
  # Autónomas».
  output scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope ItsgfGrossTax:
  # Art. 3.Once L38/2022: «La base liquidable del impuesto será gravada a los tipos de la siguiente
  # escala».
  input liquidable_base content money
  input scale_brackets content list of Fiscal_math.ScaleBracket
  output gross_tax content money
```

```catala
scope ItsgfAccrual:
  definition accrual_date equals
    (output of Fiscal_types.TaxPeriod with {
      -- tax_year: tax_year
      -- deceased_on: Absent
    }).accrual_date

scope ItsgfLiquidableBase:
  definition liquidable_base equals Money.max of (taxable_base - $700,000.00), $0.00

scope ItsgfStateScale:
  definition scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $3,000,000.00 -- applicable_rate: 0% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Present content $2,347,998.03 -- applicable_rate: 1.7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }
  ]

scope ItsgfGrossTax:
  definition gross_tax equals
    (output of Fiscal_math.ProgressiveScale with {
      -- scale_brackets: scale_brackets
      -- base_amount: liquidable_base
    }).scale_gross_tax
```
