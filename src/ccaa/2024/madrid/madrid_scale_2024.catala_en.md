> Module Madrid_scale_2024
> Using Fiscal_math

# Madrid 2024 — escala autonómica y cuota íntegra general

## Artículo 1. Escala autonómica.

La escala autonómica en el impuesto sobre la renta de las personas físicas es la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto Base Liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 13.362,22 | 8,50 |
| 13.362,22 | 1.135,79 | 5.642,41 | 10,70 |
| 19.004,63 | 1.739,53 | 16.421,05 | 12,80 |
| 35.425,68 | 3.841,42 | 21.894,72 | 17,40 |
| 57.320,40 | 7.651,10 | en adelante | 20,50 |

```catala-metadata
declaration scope MadridGeneralScale2024:
  input general_taxable_base content money
  input minimum_in_general_base content money
  internal regional_general_scale content list of Fiscal_math.ScaleBracket
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  output base_scale_tax content money
  output minimum_scale_tax content money
  output regional_general_gross_tax content money
```

```catala
scope MadridGeneralScale2024:
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $13,362.22 -- applicable_rate: 8.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $13,362.22 -- bracket_width: Present content $5,642.41 -- applicable_rate: 10.7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $19,004.63 -- bracket_width: Present content $16,421.05 -- applicable_rate: 12.8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,425.68 -- bracket_width: Present content $21,894.72 -- applicable_rate: 17.4% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $57,320.40 -- bracket_width: Absent -- applicable_rate: 20.5% }
  ]
  definition base_scale.scale_brackets equals regional_general_scale
  definition base_scale.base_amount equals general_taxable_base
  definition minimum_scale.scale_brackets equals regional_general_scale
  definition minimum_scale.base_amount equals minimum_in_general_base
  definition base_scale_tax equals base_scale.scale_gross_tax
  definition minimum_scale_tax equals minimum_scale.scale_gross_tax
  definition regional_general_gross_tax equals
    Money.max of $0, (base_scale_tax - minimum_scale_tax)
```
