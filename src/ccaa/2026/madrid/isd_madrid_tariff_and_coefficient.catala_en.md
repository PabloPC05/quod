> Module Isd_madrid_tariff_and_coefficient
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

```catala-metadata
# Arts. 23 y 24 del Decreto Legislativo 1/2010 (Madrid): tarifa del impuesto y coeficiente
# multiplicador del patrimonio preexistente. Madrid ejerce la competencia del art. 21.1 de la
# Ley 29/1987 con una escala propia de dieciséis tramos —la histórica del impuesto, del 7,65 al
# 34 por cien— y la del art. 22.1 con una tabla de coeficientes cuyos tramos de patrimonio
# preexistente están expresados en euros redondos (403.000, 2.008.000 y 4.021.000) y difieren de
# los del art. 22.2 estatal (402.678,11, 2.007.380,43 y 4.020.770,98).
declaration scope IsdMadridTariff:
  # Art. 23: «La tarifa prevista en el artículo 21.1 de la Ley 29/1987 [...] será la siguiente».
  # La base liquidable llega del cierre de las reducciones del art. 20 de la Ley 29/1987.
  input taxable_base content money
  scale_scope scope Fiscal_math.ProgressiveScale
  internal nonnegative_taxable_base content money
  internal unrounded_gross_tax content decimal
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output gross_tax content money

declaration scope IsdMadridMultiplierCoefficient:
  # Art. 24.1: «La cuota tributaria prevista en el artículo 22.1 de la Ley 29/1987 [...] se
  # obtendrá aplicando a la cuota íntegra el coeficiente multiplicador en función de la cuantía del
  # patrimonio preexistente y de los grupos de parentesco siguientes».
  input gross_tax content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  internal applicable_coefficient content decimal
  internal lower_coefficient content decimal
  # Art. 24.2: «el importe máximo del tramo del patrimonio preexistente que motivaría la
  # aplicación del citado coeficiente multiplicador inferior»; en el primer tramo no hay
  # coeficiente inferior y no hay máximo que comparar.
  internal lower_band_maximum content optional of money
  internal tax_with_lower_coefficient content money
  output multiplier_coefficient content decimal
  output tax_with_multiplier content money
  # Art. 24.2: «Cuando la diferencia entre la cuota tributaria obtenida por aplicación del
  # coeficiente multiplicador que corresponda y la que resultaría de aplicar a la misma cuota
  # íntegra el coeficiente multiplicador inmediato inferior sea mayor que la que exista entre el
  # importe del patrimonio preexistente tenido en cuenta para la liquidación y el importe máximo
  # del tramo [...] aquella se reducirá en el importe del exceso».
  output excess_reduction content money
  output tax_liability content money
```

## Texto legal literal

###### Artículo 23. Tarifa del Impuesto.

La tarifa prevista en el artículo 21.1 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, será la siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable (hasta euros) | Cuota íntegra (euros) | Resto base liquidable (hasta euros) | Tipo aplicable (porcentaje) |
| 0,00 | 0,00 | 8.313,20 | 7,65 |
| 8.313,20 | 635,96 | 7.688,15 | 8,50 |
| 16.001,35 | 1.289,45 | 8.000,66 | 9,35 |
| 24.002,01 | 2.037,51 | 8.000,69 | 10,20 |
| 32.002,70 | 2.853,58 | 8.000,66 | 11,05 |
| 40.003,36 | 3.737,66 | 8.000,68 | 11,90 |
| 48.004,04 | 4.689,74 | 8.000,67 | 12,75 |
| 56.004,71 | 5.709,82 | 8.000,68 | 13,60 |
| 64.005,39 | 6.797,92 | 8.000,66 | 14,45 |
| 72.006,05 | 7.954,01 | 8.000,68 | 15,30 |
| 80.006,73 | 9.178,12 | 39.940,85 | 16,15 |
| 119.947,58 | 15.628,56 | 39.940,87 | 18,70 |
| 159.888,45 | 23.097,51 | 79.881,71 | 21,25 |
| 239.770,16 | 40.072,37 | 159.638,43 | 25,50 |
| 399.408,59 | 80.780,17 | 399.408,61 | 29,75 |
| 798.817,20 | 199.604,23 | En adelante | 34,00 |

###### Artículo 24. Cuota tributaria.

1\. La cuota tributaria prevista en el artículo 22.1 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se obtendrá aplicando a la cuota íntegra el coeficiente multiplicador en función de la cuantía del patrimonio preexistente y de los grupos de parentesco siguientes:

|  |  |  |  |
| --- | --- | --- | --- |
| Patrimonio Preexistente en euros | Grupos del artículo 20 | Grupos del artículo 20 | Grupos del artículo 20 |
| Patrimonio Preexistente en euros | I y II | III | IV |
| De 0 a 403.000 | 1,00 | 1,5882 | 2,00 |
| De más de 403.000 a 2.008.000 | 1,05 | 1,6676 | 2,1 |
| De más de 2.008.000 a 4.021.000 | 1,10 | 1,7471 | 2,2 |
| De más de 4.021.000 | 1,20 | 1,9059 | 2,4 |

2\. Cuando la diferencia entre la cuota tributaria obtenida por aplicación del coeficiente multiplicador que corresponda y la que resultaría de aplicar a la misma cuota íntegra el coeficiente multiplicador inmediato inferior sea mayor que la que exista entre el importe del patrimonio preexistente tenido en cuenta para la liquidación y el importe máximo del tramo del patrimonio preexistente que motivaría la aplicación del citado coeficiente multiplicador inferior, aquella se reducirá en el importe del exceso.

3\. En los casos de seguros sobre la vida se aplicará el coeficiente que corresponda al patrimonio preexistente del beneficiario y al grupo en que por su parentesco con el contratante estuviese encuadrado. En los seguros colectivos o contratados por las empresas en favor de sus empleados se estará al coeficiente que corresponda al patrimonio preexistente del beneficiario y al grado de parentesco entre este y el asegurado.

4\. Si no fuesen conocidos los causahabientes en una sucesión, se aplicará el coeficiente establecido para los colaterales de cuarto grado y extraños cuando el patrimonio preexistente exceda de 4.021.000 euros, sin perjuicio de la devolución que proceda una vez que aquéllos fuesen conocidos.

#### Sección 3ª. Bonificaciones de la cuota

```catala
scope IsdMadridTariff:
  definition applicable_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $8,313.20 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $8,313.20 -- bracket_width: Present content $7,688.15 -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $16,001.35 -- bracket_width: Present content $8,000.66 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $24,002.01 -- bracket_width: Present content $8,000.69 -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $32,002.70 -- bracket_width: Present content $8,000.66 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $40,003.36 -- bracket_width: Present content $8,000.68 -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,004.04 -- bracket_width: Present content $8,000.67 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $56,004.71 -- bracket_width: Present content $8,000.68 -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $64,005.39 -- bracket_width: Present content $8,000.66 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $72,006.05 -- bracket_width: Present content $8,000.68 -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $80,006.73 -- bracket_width: Present content $39,940.85 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $119,947.58 -- bracket_width: Present content $39,940.87 -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $159,888.45 -- bracket_width: Present content $79,881.71 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $239,770.16 -- bracket_width: Present content $159,638.43 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $399,408.59 -- bracket_width: Present content $399,408.61 -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $798,817.20 -- bracket_width: Absent -- applicable_rate: 34.00% }
  ]
  definition scale_scope.scale_brackets equals applicable_scale
  definition nonnegative_taxable_base equals Money.max of $0.00, taxable_base
  # Art. 23 publishes a cumulative quota for each bracket. Use that amount as the
  # bracket's base quota, then add the marginal rate on the remainder. Keep the
  # product and addition in decimal and round once at the final conversion to money.
  definition unrounded_gross_tax equals
    let base_amount equals decimal of nonnegative_taxable_base in
    if nonnegative_taxable_base < $8,313.20 then
      base_amount * 7.65%
    else if nonnegative_taxable_base < $16,001.35 then
      635.96 + ((base_amount - 8313.20) * 8.50%)
    else if nonnegative_taxable_base < $24,002.01 then
      1289.45 + ((base_amount - 16001.35) * 9.35%)
    else if nonnegative_taxable_base < $32,002.70 then
      2037.51 + ((base_amount - 24002.01) * 10.20%)
    else if nonnegative_taxable_base < $40,003.36 then
      2853.58 + ((base_amount - 32002.70) * 11.05%)
    else if nonnegative_taxable_base < $48,004.04 then
      3737.66 + ((base_amount - 40003.36) * 11.90%)
    else if nonnegative_taxable_base < $56,004.71 then
      4689.74 + ((base_amount - 48004.04) * 12.75%)
    else if nonnegative_taxable_base < $64,005.39 then
      5709.82 + ((base_amount - 56004.71) * 13.60%)
    else if nonnegative_taxable_base < $72,006.05 then
      6797.92 + ((base_amount - 64005.39) * 14.45%)
    else if nonnegative_taxable_base < $80,006.73 then
      7954.01 + ((base_amount - 72006.05) * 15.30%)
    else if nonnegative_taxable_base < $119,947.58 then
      9178.12 + ((base_amount - 80006.73) * 16.15%)
    else if nonnegative_taxable_base < $159,888.45 then
      15628.56 + ((base_amount - 119947.58) * 18.70%)
    else if nonnegative_taxable_base < $239,770.16 then
      23097.51 + ((base_amount - 159888.45) * 21.25%)
    else if nonnegative_taxable_base < $399,408.59 then
      40072.37 + ((base_amount - 239770.16) * 25.50%)
    else if nonnegative_taxable_base < $798,817.20 then
      80780.17 + ((base_amount - 399408.59) * 29.75%)
    else
      199604.23 + ((base_amount - 798817.20) * 34.00%)
  definition scale_scope.base_amount equals nonnegative_taxable_base
  definition gross_tax equals $1.00 * unrounded_gross_tax

scope IsdMadridMultiplierCoefficient:
  definition applicable_coefficient equals
    match relationship_group with pattern
    -- GroupI: (if preexisting_wealth <= $403,000.00 then 1.0000 else if preexisting_wealth <= $2,008,000.00 then 1.0500 else if preexisting_wealth <= $4,021,000.00 then 1.1000 else 1.2000)
    -- GroupII: (if preexisting_wealth <= $403,000.00 then 1.0000 else if preexisting_wealth <= $2,008,000.00 then 1.0500 else if preexisting_wealth <= $4,021,000.00 then 1.1000 else 1.2000)
    -- GroupIII: (if preexisting_wealth <= $403,000.00 then 1.5882 else if preexisting_wealth <= $2,008,000.00 then 1.6676 else if preexisting_wealth <= $4,021,000.00 then 1.7471 else 1.9059)
    -- GroupIV: (if preexisting_wealth <= $403,000.00 then 2.0000 else if preexisting_wealth <= $2,008,000.00 then 2.1000 else if preexisting_wealth <= $4,021,000.00 then 2.2000 else 2.4000)
  definition lower_coefficient equals
    match relationship_group with pattern
    -- GroupI: (if preexisting_wealth <= $403,000.00 then 1.0000 else if preexisting_wealth <= $2,008,000.00 then 1.0000 else if preexisting_wealth <= $4,021,000.00 then 1.0500 else 1.1000)
    -- GroupII: (if preexisting_wealth <= $403,000.00 then 1.0000 else if preexisting_wealth <= $2,008,000.00 then 1.0000 else if preexisting_wealth <= $4,021,000.00 then 1.0500 else 1.1000)
    -- GroupIII: (if preexisting_wealth <= $403,000.00 then 1.5882 else if preexisting_wealth <= $2,008,000.00 then 1.5882 else if preexisting_wealth <= $4,021,000.00 then 1.6676 else 1.7471)
    -- GroupIV: (if preexisting_wealth <= $403,000.00 then 2.0000 else if preexisting_wealth <= $2,008,000.00 then 2.0000 else if preexisting_wealth <= $4,021,000.00 then 2.1000 else 2.2000)
  definition lower_band_maximum equals
    if preexisting_wealth <= $403,000.00 then Absent
    else if preexisting_wealth <= $2,008,000.00 then Present content $403,000.00
    else if preexisting_wealth <= $4,021,000.00 then Present content $2,008,000.00
    else Present content $4,021,000.00
  definition tax_with_lower_coefficient equals $1.00 * (decimal of (Money.max of $0.00, gross_tax) * lower_coefficient)
  definition multiplier_coefficient equals applicable_coefficient
  definition tax_with_multiplier equals $1.00 * (decimal of (Money.max of $0.00, gross_tax) * multiplier_coefficient)
  definition excess_reduction equals
    match lower_band_maximum with pattern
    -- Absent: $0.00
    -- Present content band_maximum:
      Money.max of $0.00,
        ($1.00 * (Decimal.max of 0.00,
          ((decimal of (tax_with_multiplier - tax_with_lower_coefficient))
          - (decimal of ((Money.max of $0.00, preexisting_wealth) - band_maximum)))))
  definition tax_liability equals Money.max of $0.00, (tax_with_multiplier - excess_reduction)
```
