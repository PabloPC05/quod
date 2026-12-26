> Module Navarre_scale
> Using Fiscal_math

# Decreto Foral Legislativo 4/2008 — Cuota íntegra: escalas general y del ahorro, y anualidades por alimentos (arts. 58, 59 y 60)

Texto literal copiado sin modificar de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.

###### Artículo 58. Cuota íntegra.

La cuota íntegra del impuesto se obtendrá por la suma de las cuotas resultantes de la aplicación de lo dispuesto en los artículos 59 y 60 de esta Ley Foral.

###### Artículo 59. Gravamen de la base liquidable general.

1\. La base liquidable general será gravada a los tipos que se indican en la siguiente escala:

| Base liquidable hasta (euros) | Cuota íntegra (euros) | Resto base hasta (euros) | Tipo aplicable (porcentaje) |
| --- | --- | --- | --- |
|  |  | 4.458 | 13,00 |
| 4.458 | 579,54 | 5.572 | 22,00 |
| 10.030 | 1.805,38 | 11.145 | 25,00 |
| 21.175 | 4.591,63 | 14.488 | 28,00 |
| 35.663 | 8.648,27 | 15.603 | 36,50 |
| 51.266 | 14.343,37 | 15.603 | 41,50 |
| 66.869 | 20.818,61 | 22.290 | 44,00 |
| 89.159 | 30.626,21 | 50.151 | 47,00 |
| 139.310 | 54.197,18 | 55.724 | 49,00 |
| 195.034 | 81.501,94 | 139.310 | 50,50 |
| 334.344 | 151.853,49 | resto de base | 52,00 |

2\. Se entenderá por tipo medio de gravamen el resultado de multiplicar por 100 el cociente obtenido de dividir la cuota resultante de la aplicación de la escala por la base liquidable general. El tipo medio de gravamen se expresará con dos decimales.

3\. Los sujetos pasivos que satisfagan anualidades por alimentos a sus hijos por decisión judicial o escritura notarial, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el apartado 1 separadamente al importe total de las anualidades por alimentos satisfechas y al resto de la base liquidable general.

Lo previsto en el párrafo anterior no será de aplicación en los casos de custodia compartida.

A efectos de la aplicación de la escala de forma separada, el importe total de la anualidad por alimentos tendrá un límite anual de 6.000 euros por hijo. Dicho límite será de 8.000 euros en el caso de hijos discapacitados con un grado de discapacidad igual o superior al 33 por 100.

Para aplicar lo establecido en este apartado se tendrán en cuenta únicamente las cantidades satisfechas que se justifiquen mediante documento bancario.












###### Artículo 60. Gravamen de la base liquidable especial del ahorro.

La base liquidable especial del ahorro se gravará a los tipos que se indican en la siguiente escala:

| Base liquidable hasta (Euros) | Cuota íntegra (Euros) | Resto base hasta (Euros) | Tipo aplicable (Porcentaje) |
| --- | --- | --- | --- |
|  |  | 6.000 | 20 |
| 6.000 | 1.200 | 4.000 | 22 |
| 10.000 | 2.080 | 5.000 | 24 |
| 15.000 | 3.280 | 185.000 | 26 |
| 200.000 | 51.380 | 100.000 | 27 |
| 300.000 | 78.380 | Resto | 28 |









## Metadata congelada

```catala-metadata
declaration scope NavarreGeneralScale:
  # Art. 59.1: escala general de once tramos, de 4.458 a 334.344 euros.
  input general_taxable_base content money
  # Art. 59.3: anualidades por alimentos a los hijos por decisión judicial o escritura notarial,
  # con la escala aplicada separadamente y el límite de 6.000 euros por hijo (8.000 si el hijo
  # tiene una discapacidad igual o superior al 33 por 100).
  input alimentary_annuities_to_children content money
  input shared_custody content boolean
  input child_has_disability_at_least_33 content boolean
  input annuity_justified_by_bank_document content boolean
  base_scale scope Fiscal_math.ProgressiveScale
  annuities_scale scope Fiscal_math.ProgressiveScale
  remaining_base_scale scope Fiscal_math.ProgressiveScale
  internal annuities_limit content decimal
  output general_scale_brackets content list of Fiscal_math.ScaleBracket
  output general_gross_tax content money
  # Art. 59.2: tipo medio de gravamen, como fracción y con dos decimales de porcentaje.
  output general_average_tax_rate content optional of decimal

declaration scope NavarreSavingsScale:
  # Art. 60: escala del ahorro de seis tramos, de 6.000 a 300.000 euros.
  input savings_taxable_base content money
  savings_scale scope Fiscal_math.ProgressiveScale
  output savings_scale_brackets content list of Fiscal_math.ScaleBracket
  output savings_gross_tax content money

declaration scope NavarreGrossTax:
  # Art. 59: entradas de la escala general y del cálculo separado de anualidades por alimentos.
  input general_taxable_base content money
  input alimentary_annuities_to_children content money
  input shared_custody content boolean
  input child_has_disability_at_least_33 content boolean
  input annuity_justified_by_bank_document content boolean
  # Art. 60: base liquidable especial del ahorro.
  input savings_taxable_base content money
  # Art. 58: la cuota íntegra es la suma de las cuotas de los arts. 59 y 60.
  general_scope scope NavarreGeneralScale
  savings_scope scope NavarreSavingsScale
  output gross_tax content money
```

## Implementación

```catala
scope NavarreGeneralScale:
  definition general_scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $4,458.00 -- applicable_rate: 13% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $4,458.00 -- bracket_width: Present content $5,572.00 -- applicable_rate: 22% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,030.00 -- bracket_width: Present content $11,145.00 -- applicable_rate: 25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $21,175.00 -- bracket_width: Present content $14,488.00 -- applicable_rate: 28% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,663.00 -- bracket_width: Present content $15,603.00 -- applicable_rate: 36.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $51,266.00 -- bracket_width: Present content $15,603.00 -- applicable_rate: 41.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $66,869.00 -- bracket_width: Present content $22,290.00 -- applicable_rate: 44% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $89,159.00 -- bracket_width: Present content $50,151.00 -- applicable_rate: 47% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $139,310.00 -- bracket_width: Present content $55,724.00 -- applicable_rate: 49% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $195,034.00 -- bracket_width: Present content $139,310.00 -- applicable_rate: 50.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $334,344.00 -- bracket_width: Absent -- applicable_rate: 52% }
  ]
  definition annuities_limit equals if child_has_disability_at_least_33 then 8000.0 else 6000.0
  definition base_scale.scale_brackets equals general_scale_brackets
  definition base_scale.base_amount equals Money.max of $0.00, general_taxable_base
  definition annuities_scale.scale_brackets equals general_scale_brackets
  definition annuities_scale.base_amount equals $1.00 * (Decimal.min of annuities_limit, (Decimal.max of 0.0, (decimal of alimentary_annuities_to_children)))
  definition remaining_base_scale.scale_brackets equals general_scale_brackets
  definition remaining_base_scale.base_amount equals Money.max of $0.00, general_taxable_base - ($1.00 * (Decimal.min of annuities_limit, (Decimal.max of 0.0, (decimal of alimentary_annuities_to_children))))
  definition general_gross_tax equals
    # Art. 59.1 publica la cuota acumulada de cada tramo. Desde 66.869 euros sus valores quedan
    # un céntimo por debajo de sumar los productos marginales redondeados; prevalece la tabla.
    if alimentary_annuities_to_children > $0.00 and alimentary_annuities_to_children < general_taxable_base and not shared_custody and annuity_justified_by_bank_document
    then annuities_scale.scale_gross_tax +
      (if general_taxable_base - ($1.00 * (Decimal.min of annuities_limit, (Decimal.max of 0.0, (decimal of alimentary_annuities_to_children)))) >= $66,869.00
       then remaining_base_scale.scale_gross_tax - $0.01
       else remaining_base_scale.scale_gross_tax)
    else if general_taxable_base >= $66,869.00
      then base_scale.scale_gross_tax - $0.01
      else base_scale.scale_gross_tax
  definition general_average_tax_rate equals
    if general_taxable_base <= $0.00 then Absent
    else Present content
      (Decimal.round_to_decimal of ((decimal of general_gross_tax) / (decimal of general_taxable_base)), 4)
scope NavarreSavingsScale:
  definition savings_scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $4,000.00 -- applicable_rate: 22% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,000.00 -- bracket_width: Present content $5,000.00 -- applicable_rate: 24% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,000.00 -- bracket_width: Present content $185,000.00 -- applicable_rate: 26% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 27% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 28% }
  ]
  definition savings_scale.scale_brackets equals savings_scale_brackets
  definition savings_scale.base_amount equals Money.max of $0.00, savings_taxable_base
  definition savings_gross_tax equals savings_scale.scale_gross_tax
scope NavarreGrossTax:
  definition general_scope.general_taxable_base equals general_taxable_base
  definition general_scope.alimentary_annuities_to_children equals alimentary_annuities_to_children
  definition general_scope.shared_custody equals shared_custody
  definition general_scope.child_has_disability_at_least_33 equals child_has_disability_at_least_33
  definition general_scope.annuity_justified_by_bank_document equals annuity_justified_by_bank_document
  definition savings_scope.savings_taxable_base equals savings_taxable_base
  definition gross_tax equals general_scope.general_gross_tax + savings_scope.savings_gross_tax
```
