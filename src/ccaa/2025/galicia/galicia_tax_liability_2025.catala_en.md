> Module Galicia_tax_liability_2025
> Using Fiscal_math
> Using Galicia_scale_2025

# Galicia 2025 — cuota íntegra y cuota líquida autonómicas

## Artículo 76 LIRPF. Tipo de gravamen del ahorro.

La parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, la escala prevista en el número 1.º anterior.

```catala-metadata
declaration scope GaliciaTaxLiability2025:
  input general_taxable_base content money
  input savings_taxable_base content money
  input regional_personal_and_family_allowance content money
  input article_68_2_to_68_5_deductions content money
  input regional_deductions content list of money
  internal regional_savings_scale content list of Fiscal_math.ScaleBracket
  general_scale scope Galicia_scale_2025.GaliciaGeneralScale2025
  savings_base_scale scope Fiscal_math.ProgressiveScale
  savings_minimum_scale scope Fiscal_math.ProgressiveScale
  output minimum_in_general_base content money
  output minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  output regional_net_tax_liability content money
```

```catala
scope GaliciaTaxLiability2025:
  definition minimum_in_general_base equals
    Money.min of (Money.max of $0, regional_personal_and_family_allowance), (Money.max of $0, general_taxable_base)
  definition minimum_in_savings_base equals
    Money.min of (Money.max of $0, (regional_personal_and_family_allowance - minimum_in_general_base)),
      (Money.max of $0, savings_taxable_base)
  definition general_scale.general_taxable_base equals general_taxable_base
  definition general_scale.minimum_in_general_base equals minimum_in_general_base
  definition regional_general_gross_tax equals general_scale.regional_general_gross_tax
  definition regional_savings_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0 -- bracket_width: Present content $6,000 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000 -- bracket_width: Present content $44,000 -- applicable_rate: 10.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000 -- bracket_width: Present content $150,000 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000 -- bracket_width: Present content $100,000 -- applicable_rate: 13.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000 -- bracket_width: Absent -- applicable_rate: 15% }
  ]
  definition savings_base_scale.scale_brackets equals regional_savings_scale
  definition savings_base_scale.base_amount equals savings_taxable_base
  definition savings_minimum_scale.scale_brackets equals regional_savings_scale
  definition savings_minimum_scale.base_amount equals minimum_in_savings_base
  definition regional_savings_gross_tax equals Money.max of $0,
    (savings_base_scale.scale_gross_tax - savings_minimum_scale.scale_gross_tax)
  definition regional_gross_tax equals regional_general_gross_tax + regional_savings_gross_tax
  definition regional_net_tax_liability equals Money.max of $0,
    ($1.00 * ((decimal of regional_gross_tax)
      - ((decimal of (Money.max of $0, article_68_2_to_68_5_deductions)) * 50%)
      - (decimal of (Money.sum of (map each amount among regional_deductions to
          (Money.max of $0, amount))))))
```
