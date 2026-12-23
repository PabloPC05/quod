> Module Madrid_scale_2022
> Using Fiscal_math

## Artículo 1. Escala autonómica.

La escala autonómica en el impuesto sobre la renta de las personas físicas es la siguiente:

| Base liquidable – Hasta euros | Cuota Íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.960,45 | 8,50 |
| 12.960,45 | 1.101,64 | 5.472,75 | 10,70 |
| 18.433,20 | 1.687,22 | 15.927,30 | 12,80 |
| 34.360,50 | 3.725,91 | 21.236,40 | 17,40 |
| 55.596,90 | 7.421,04 | En adelante | 20,50 |

```catala-metadata
declaration scope MadridGeneralScale2022:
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
scope MadridGeneralScale2022:
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,960.45 -- applicable_rate: 8.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,960.45 -- bracket_width: Present content $5,472.75 -- applicable_rate: 10.7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $18,433.20 -- bracket_width: Present content $15,927.30 -- applicable_rate: 12.8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $34,360.50 -- bracket_width: Present content $21,236.40 -- applicable_rate: 17.4% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $55,596.90 -- bracket_width: Absent -- applicable_rate: 20.5% }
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
