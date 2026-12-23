> Module Catalonia_scale_2024
> Using Fiscal_math

# Cataluña 2024 — escala autonómica y cuota íntegra general

###### Artículo 611-1. Escala autonómica.

La escala autonómica del impuesto sobre la renta de las personas físicas es la siguiente:

| Base liquidable Hasta (euros) | Cuota íntegra (euros) | Resto base liquidable Hasta (euros) | Tipo aplicable (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 10,50 |
| 12.450,00 | 1.307,25 | 5.257,20 | 12,00 |
| 17.707,20 | 1.938,11 | 3.292,80 | 14,00 |
| 21.000,00 | 2.399,10 | 12.007,20 | 15,00 |
| 33.007,20 | 4.200,18 | 20.400,00 | 18,80 |
| 53.407,20 | 8.035,38 | 36.592,80 | 21,50 |
| 90.000,00 | 15.902,83 | 30.000,00 | 23,50 |
| 120.000,00 | 22.952,83 | 55.000,00 | 24,50 |
| 175.000,00 | 36.427,83 | En adelante | 25,50 |

```catala-metadata
declaration scope CataloniaGeneralScale2024:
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
scope CataloniaGeneralScale2024:
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 10.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $5,257.20 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $17,707.20 -- bracket_width: Present content $3,292.80 -- applicable_rate: 14% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $21,000.00 -- bracket_width: Present content $12,007.20 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $33,007.20 -- bracket_width: Present content $20,400.00 -- applicable_rate: 18.8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $53,407.20 -- bracket_width: Present content $36,592.80 -- applicable_rate: 21.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 23.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $55,000.00 -- applicable_rate: 24.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $175,000.00 -- bracket_width: Absent -- applicable_rate: 25.5% }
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
