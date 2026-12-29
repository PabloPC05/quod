> Module Isd_illes_balears_donation_tariff
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-IB-25 · ISD 2026 · Illes Balears · Donaciones · escala y cuota corregida

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1853-1874`

###### Artículo 51. Tarifa.

La cuota íntegra en las adquisiciones lucrativas entre vivos del impuesto sobre sucesiones y donaciones se obtendrá aplicando a la base liquidable, la siguiente escala:

| Base liquidable desde (euros) | Cuota íntegra (euros) | Resto de base liquidable hasta (euros) | Tipo aplicable (%) |
| --- | --- | --- | --- |
| 0 | 0 | 8.000 | 7,65 |
| 8.000 | 612 | 8.000 | 8,50 |
| 16.000 | 1.292 | 8.000 | 9,35 |
| 24.000 | 2.040 | 8.000 | 10,20 |
| 32.000 | 2.856 | 8.000 | 11,05 |
| 40.000 | 3.740 | 8.000 | 11,90 |
| 48.000 | 4.692 | 8.000 | 12,75 |
| 56.000 | 5.712 | 8.000 | 13,60 |
| 64.000 | 6.800 | 8.000 | 14,45 |
| 72.000 | 7.956 | 8.000 | 15,30 |
| 80.000 | 9.180 | 40.000 | 16,15 |
| 120.000 | 15.640 | 40.000 | 18,70 |
| 160.000 | 23.120 | 80.000 | 21,25 |
| 240.000 | 40.120 | 160.000 | 25,50 |
| 400.000 | 80.920 | 400.000 | 29,75 |
| 800.000 | 199.920 | En adelante | 34,00 |

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1876-1893`

###### Artículo 52. Cuota íntegra corregida.

1\. La cuota íntegra corregida se obtendrá aplicando a la cuota íntegra el coeficiente multiplicador que corresponda de los que se indican a continuación en función de la cuantía del patrimonio preexistente del sujeto pasivo y de su parentesco con el transmitente, de acuerdo con las cuantías y los grupos siguientes:

| Patrimonio preexistente (euros) | Grupos I y II | Grupo III. Colaterales de segundo y tercer grado por consanguinidad, ascendientes y descendientes por afinidad | Grupo III. Colaterales de segundo y tercer grado por afinidad | Grupo IV |
| --- | --- | --- | --- | --- |
| Desde 0 y hasta 400.000. | 1,0000 | 1,5882 | 1,9500 | 2,0000 |
| A partir de 400.000 y hasta 2.000.000. | 1,0500 | 1,6676 | 2,0000 | 2,1000 |
| A partir de 2.000.000 y hasta 4.000.000. | 1,1000 | 1,7471 | 2,1000 | 2,2000 |
| Más de 4.000.000. | 1,2000 | 1,9059 | 2,3000 | 2,4000 |

2\. Cuando la diferencia entre la cuota íntegra corregida obtenida por aplicación del coeficiente multiplicador que corresponda y la que resultaría de aplicar a la misma cuota íntegra el coeficiente multiplicador inmediato inferior sea mayor que la que exista entre el importe del patrimonio preexistente tenido en cuenta para la liquidación y el importe máximo del tramo del patrimonio preexistente que motivaría la aplicación del citado coeficiente multiplicador inferior, la cuota íntegra corregida se reducirá en el importe del exceso.

3\. En la valoración del patrimonio preexistente del contribuyente se aplicarán las siguientes reglas:

a) La valoración se realizará conforme a las reglas del impuesto sobre el patrimonio.

b) Cuando se trate de acumulación de donaciones, se excluirá el valor de los bienes y derechos por cuya adquisición se haya satisfecho el impuesto como consecuencia de una donación anterior realizada por el causante.

## `sources/isd_29_1987/2026/BOE-A-1987-28141.md:641-647`

###### Artículo 30. Acumulación de donaciones y contratos y pactos sucesorios.

1\. Las donaciones y demás transmisiones ''inter vivos'' equiparables que se otorguen por un mismo donante a un mismo donatario, así como las adquisiciones producidas en vida del causante como consecuencia de contratos y pactos sucesorios formalizados entre las mismas personas, todas ellas dentro del plazo de tres años, a contar desde la fecha de cada una, se considerarán como una sola transmisión a los efectos de la liquidación del impuesto. Para determinar la cuota tributaria se aplicará, a la base liquidable de la actual adquisición, el tipo medio correspondiente a la base liquidable teórica del total de las adquisiciones acumuladas.

2\. Lo dispuesto en el apartado anterior, a efectos de la determinación de la cuota tributaria, será igualmente aplicable a las donaciones y demás transmisiones ''inter vivos'' equiparables y a las adquisiciones producidas en vida del causante como consecuencia de contratos y pactos sucesorios acumulables a la sucesión que se cause por el donante o causante a favor del donatario o sucesor «mortis causa», siempre que el plazo que medie entre ésta y aquéllas no exceda de cuatro años.

3\. A estos efectos se entenderá por base liquidable teórica del total de las adquisiciones acumuladas la suma de las bases liquidables de las donaciones y demás transmisiones ''inter vivos'' equiparables anteriores, de las herencias, legados o cualesquier otros títulos sucesorios y la de la adquisición actual.

```catala-metadata
declaration scope BalearicIslandsIsdDonationTariff:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  input prior_taxed_gifts content money
  input collateral_by_affinity content boolean
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output gross_tax content money
  output multiplier_coefficient content decimal
  output excess_reduction content money
  output tax_liability content money
```

```catala
declaration gross content decimal
  depends on scale content list of Fiscal_math.ScaleBracket, base content money
  equals
    Decimal.sum of (map each bracket among scale to
      let excess equals Decimal.max of 0.0, ((decimal of base) - (decimal of bracket.bracket_floor)) in
      let portion equals
        match bracket.bracket_width with pattern
        -- Absent: excess
        -- Present content width: Decimal.min of excess, (decimal of width)
      in
      portion * bracket.applicable_rate)

declaration coefficient content decimal
  depends on kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup,
    affinity content boolean, wealth content decimal
  equals
    if kinship = GroupIII then
      (if affinity then
        (if wealth <= 400000.0 then 1.9500 else if wealth <= 2000000.0 then 2.0000
         else if wealth <= 4000000.0 then 2.1000 else 2.3000)
       else
        (if wealth <= 400000.0 then 1.5882 else if wealth <= 2000000.0 then 1.6676
         else if wealth <= 4000000.0 then 1.7471 else 1.9059))
    else if kinship = GroupIV then
      (if wealth <= 400000.0 then 2.0000 else if wealth <= 2000000.0 then 2.1000
       else if wealth <= 4000000.0 then 2.2000 else 2.4000)
    else
      (if wealth <= 400000.0 then 1.0000 else if wealth <= 2000000.0 then 1.0500
       else if wealth <= 4000000.0 then 1.1000 else 1.2000)

declaration correction content decimal
  depends on amount content decimal, current content decimal,
    kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup,
    affinity content boolean, wealth content decimal
  equals
    let ceiling equals
      if wealth <= 2000000.0 then 400000.0
      else if wealth <= 4000000.0 then 2000000.0 else 4000000.0 in
    let previous equals coefficient of kinship, affinity, ceiling in
    if wealth <= 400000.0 then 0.0
    else Decimal.max of 0.0, (amount * (current - previous) - (wealth - ceiling))

scope BalearicIslandsIsdDonationTariff:
  definition applicable_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0 -- bracket_width: Present content $8,000 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $8,000 -- bracket_width: Present content $8,000 -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $16,000 -- bracket_width: Present content $8,000 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $24,000 -- bracket_width: Present content $8,000 -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $32,000 -- bracket_width: Present content $8,000 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $40,000 -- bracket_width: Present content $8,000 -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,000 -- bracket_width: Present content $8,000 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $56,000 -- bracket_width: Present content $8,000 -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $64,000 -- bracket_width: Present content $8,000 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $72,000 -- bracket_width: Present content $8,000 -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $80,000 -- bracket_width: Present content $40,000 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000 -- bracket_width: Present content $40,000 -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $160,000 -- bracket_width: Present content $80,000 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $240,000 -- bracket_width: Present content $160,000 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $400,000 -- bracket_width: Present content $400,000 -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000 -- bracket_width: Absent -- applicable_rate: 34.00% }
  ]

  definition gross_tax equals money of (gross of applicable_scale, theoretical_taxable_base)

  definition multiplier_coefficient equals
    coefficient of relationship_group, collateral_by_affinity,
      ((decimal of preexisting_wealth) - (decimal of prior_taxed_gifts))

  definition excess_reduction equals
    money of (correction of (gross of applicable_scale, theoretical_taxable_base),
      multiplier_coefficient, relationship_group, collateral_by_affinity,
      ((decimal of preexisting_wealth) - (decimal of prior_taxed_gifts)))

  definition tax_liability equals
    let amount equals gross of applicable_scale, theoretical_taxable_base in
    let excess equals correction of amount, multiplier_coefficient, relationship_group,
      collateral_by_affinity, ((decimal of preexisting_wealth) - (decimal of prior_taxed_gifts)) in
    if theoretical_taxable_base > $0 and reduced_taxable_base > $0
    then money of ((amount * multiplier_coefficient - excess)
      * (decimal of reduced_taxable_base) / (decimal of theoretical_taxable_base))
    else $0
```
