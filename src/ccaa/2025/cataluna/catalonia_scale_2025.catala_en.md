> Module Catalonia_scale_2025
> Using Fiscal_math

# Catalonia 2025 — escala autonómica y cuota íntegra general

###### Artículo 611-1. Escala autonómica.

La escala autonómica del impuesto sobre la renta de las personas físicas es la siguiente:

| Base liquidable Hasta (euros) | Cuota íntegra (Euros) | Resto base liquidable Hasta (euros) | Tipo aplicable porcentaje (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.500,00 | 9,50 |
| 12.500,00 | 1.187,50 | 9.500,00 | 12,50 |
| 22.000,00 | 2.375,00 | 11.000,00 | 16,00 |
| 33.000,00 | 4.135,00 | 20.000,00 | 19,00 |
| 53.000,00 | 7.935,00 | 37.000,00 | 21,50 |
| 90.000,00 | 15.890,00 | 30.000,00 | 23,50 |
| 120.000,00 | 22.940,00 | 55.000,00 | 24,50 |
| 175.000,00 | 36.415,00 | En adelante | 25,50 |

```catala-metadata
declaration scope CataloniaGeneralScale2025:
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
scope CataloniaGeneralScale2025:
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,500.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,500.00 -- bracket_width: Present content $9,500.00 -- applicable_rate: 12.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $22,000.00 -- bracket_width: Present content $11,000.00 -- applicable_rate: 16% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $33,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $53,000.00 -- bracket_width: Present content $37,000.00 -- applicable_rate: 21.5% };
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
