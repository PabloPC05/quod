> Module Valencia_scale_2024
> Using Fiscal_math

# Comunitat Valenciana 2024 — escala autonómica y cuota íntegra general

###### Artículo 2. Escala autonómica.

1\. La escala autonómica del tipo de gravamen aplicable a la base liquidable general es la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.000 | 9,00 |
| 12.000 | 1.080,00 | 10.000 | 12,00 |
| 22.000 | 2.280,00 | 10.000 | 15,00 |
| 32.000 | 3.780,00 | 10.000 | 17,50 |
| 42.000 | 5.530,00 | 10.000 | 20,00 |
| 52.000 | 7.530,00 | 10.000 | 22,50 |
| 62.000 | 9.780,00 | 10.000 | 25,00 |
| 72.000 | 12.280,00 | 28.000 | 26,50 |
| 100.000 | 19.700,00 | 50.000 | 27,50 |
| 150.000 | 33.450,00 | 50.000 | 28,50 |
| 200.000 | 47.700,00 | En adelante | 29,50. |

2\. Dicha escala, de conformidad con lo establecido en la normativa estatal reguladora del impuesto, se aplicará a la base liquidable general, y la cuantía resultante se minorará en el importe derivado de aplicar la misma escala a la parte de la base liquidable general correspondiente al mínimo personal y familiar.

```catala-metadata
declaration scope ValenciaGeneralScale2024:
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
scope ValenciaGeneralScale2024:
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,000.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $22,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $32,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 17.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $42,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $52,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 22.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $62,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $72,000.00 -- bracket_width: Present content $28,000.00 -- applicable_rate: 26.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $100,000.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 27.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $150,000.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 28.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Absent -- applicable_rate: 29.5% }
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
