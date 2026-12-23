> Module Andalucia_scale_2024
> Using Fiscal_math

# Andalucía 2024 — escala autonómica y cuota íntegra general

###### Artículo 23. Escala autonómica.

La escala autonómica aplicable a la base liquidable general será la siguiente:

| Base liquidable –  Hasta euros | Cuota íntegra –  Euros | Resto base liquidable –  Hasta euros | Tipo aplicable –  Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 13.000,00 | 9,50% |
| 13.000,00 | 1.235,00 | 8.100,00 | 12,00% |
| 21.100,00 | 2.207,00 | 14.100,00 | 15,00% |
| 35.200,00 | 4.322,00 | 24.800,00 | 18,50% |
| 60.000,00 | 8.910,00 | En adelante | 22,50% |

```catala-metadata
declaration scope AndaluciaGeneralScale2024:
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
scope AndaluciaGeneralScale2024:
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $13,000.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $13,000.00 -- bracket_width: Present content $8,100.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $21,100.00 -- bracket_width: Present content $14,100.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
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
