> Module Galicia_scale_2023
> Using Fiscal_math

# Galicia 2023 — escala autonómica y cuota íntegra general

## Artículo 4. Escala autonómica o complementaria del impuesto sobre la renta de las personas físicas.

La escala autonómica aplicable a la base liquidable general del impuesto sobre la renta de las personas físicas será la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.985,35 | 9,00 % |
| 12.985,35 | 1.168,68 | 8.083,25 | 11,65 % |
| 21.068,60 | 2.110,38 | 14.131,40 | 14,90 % |
| 35.200,00 | 4.215,96 | 24.800,00 | 18,40 % |
| 60.000,00 | 8.779,16 | En adelante | 22,50 % |

```catala-metadata
declaration scope GaliciaGeneralScale2023:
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
scope GaliciaGeneralScale2023:
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,985.35 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,985.35 -- bracket_width: Present content $8,083.25 -- applicable_rate: 11.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $21,068.60 -- bracket_width: Present content $14,131.40 -- applicable_rate: 14.9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18.4% };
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
