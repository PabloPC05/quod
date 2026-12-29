> Module Isd_illes_balears_inheritance_tariff
> Using Isd_state_tariff_and_tax
> Using Fiscal_math

# W8-IB-13 · ISD 2026 · Illes Balears · Sucesiones · escala y cuota corregida

El grupo ya incorpora las equiparaciones y el parentesco pertinente del seguro.
`marital_property_received` y `prior_taxed_gifts` son ajustes al patrimonio
de partida. La íntegra teórica del art. 33 es una magnitud legal. La corrección
del art. 34 y la imputación de la cuota conservan la precisión decimal hasta
cada salida (ADR 003 §3 y ADR 084 §1).

```catala-metadata
declaration scope BalearicIslandsIsdInheritanceTariff:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  input prior_taxed_gifts content money
  input collateral_by_affinity content boolean
  input unknown_heirs content boolean
  input marital_property_received content money
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output gross_tax content money
  output multiplier_coefficient content decimal
  output excess_reduction content money
  output tax_liability content money
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1497-1529`

###### Artículo 33. Tarifa.

1\. Con carácter general, la cuota íntegra en las adquisiciones por causa de muerte del impuesto sobre sucesiones y donaciones se obtendrá aplicando a la base liquidable la siguiente escala:

| Base liquidable desde (euros) | Cuota íntegra (euros) | Resto de base liquidable hasta (euros) | Tipo aplicable (100%) |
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

2\. No obstante, para los sujetos pasivos incluidos en los grupos I y II del artículo 21 del presente texto refundido, la cuota íntegra se obtendrá aplicando a la base liquidable la siguiente escala:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable desde (euros) | Cuota íntegra (euros) | Resto de base liquidable hasta (euros) | Tipo aplicable (%) |
| 0 | 0 | 700.000 | 1 |
| 700.000 | 7.000 | 300.000 | 8 |
| 1.000.000 | 31.000 | 1.000.000 | 11 |
| 2.000.000 | 141.000 | 1.000.000 | 15 |
| 3.000.000 | 291.000 | En adelante | 20 |

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1533-1557`

###### Artículo 34. Cuota íntegra corregida.

1\. La cuota íntegra corregida se obtendrá aplicando a la cuota íntegra el coeficiente multiplicativo que corresponda de los que se indican a continuación, en función de la cuantía del patrimonio preexistente del sujeto pasivo y del parentesco con el transmitente, de acuerdo con las siguientes cuantías y grupos:

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Patrimonio preexistente (euros) | Grupos I y II | Grupo III. Colaterales de segundo y tercer grado por consanguinidad, ascendientes y descendientes por afinidad | Grupo III. Colaterales de segundo y tercer grado por afinidad | Grupo IV |
| Desde 0 y hasta 400.000. | 1,0000 | 1,2706 | 1,6575 | 1,7000 |
| A partir de 400.000 y hasta 2.000.000. | 1,0500 | 1,3341 | 1,7000 | 1,7850 |
| A partir de 2.000.000 y hasta 4.000.000. | 1,1000 | 1,3977 | 1,7850 | 1,8700 |
| Más de 4.000.000. | 1,2000 | 1,5247 | 1,9550 | 2,0400 |

2\. Cuando la diferencia entre la cuota íntegra corregida obtenida por aplicación del coeficiente multiplicador que corresponda y la que resultaría de aplicar a la misma cuota íntegra el coeficiente multiplicador inmediato inferior sea mayor que la que exista entre el importe del patrimonio preexistente tenido en cuenta para la liquidación y el importe máximo del tramo del patrimonio preexistente que motivaría la aplicación del citado coeficiente multiplicador inferior, la cuota íntegra corregida se reducirá en el importe del exceso.

3\. En los casos de seguros sobre la vida se aplicará el coeficiente que corresponda al patrimonio preexistente del beneficiario y al grupo en que, por su parentesco con el contratante, esté encuadrado. En los seguros colectivos o contratados por las empresas a favor de sus empleados se aplicará el coeficiente que corresponda al patrimonio preexistente del beneficiario y al grado de parentesco entre este y el asegurado.

4\. Si no fuesen conocidos los causahabientes en una sucesión, se aplicará el mayor coeficiente de los establecidos para el grupo IV, sin perjuicio de la devolución que proceda una vez que aquellos sean conocidos.

5\. En la valoración del patrimonio preexistente del contribuyente se aplicarán las siguientes reglas:

a) La valoración se realizará conforme a las reglas del impuesto sobre el patrimonio.

b) Cuando se trate de adquisiciones por causa de muerte, se excluirá el valor de los bienes y derechos por cuya adquisición se haya satisfecho el impuesto como consecuencia de una donación anterior realizada por el causante. La misma regla se aplicará en caso de acumulación de donaciones.

c) En el patrimonio preexistente del cónyuge que hereda se incluirá el valor de los bienes y derechos que reciba como consecuencia de la disolución de la sociedad conyugal.

Fuente `sources/isd_29_1987/2026/BOE-A-1987-28141.md:641-647`

###### Artículo 30. Acumulación de donaciones y contratos y pactos sucesorios.

1\. Las donaciones y demás transmisiones ''inter vivos'' equiparables que se otorguen por un mismo donante a un mismo donatario, así como las adquisiciones producidas en vida del causante como consecuencia de contratos y pactos sucesorios formalizados entre las mismas personas, todas ellas dentro del plazo de tres años, a contar desde la fecha de cada una, se considerarán como una sola transmisión a los efectos de la liquidación del impuesto. Para determinar la cuota tributaria se aplicará, a la base liquidable de la actual adquisición, el tipo medio correspondiente a la base liquidable teórica del total de las adquisiciones acumuladas.

2\. Lo dispuesto en el apartado anterior, a efectos de la determinación de la cuota tributaria, será igualmente aplicable a las donaciones y demás transmisiones ''inter vivos'' equiparables y a las adquisiciones producidas en vida del causante como consecuencia de contratos y pactos sucesorios acumulables a la sucesión que se cause por el donante o causante a favor del donatario o sucesor «mortis causa», siempre que el plazo que medie entre ésta y aquéllas no exceda de cuatro años.

3\. A estos efectos se entenderá por base liquidable teórica del total de las adquisiciones acumuladas la suma de las bases liquidables de las donaciones y demás transmisiones ''inter vivos'' equiparables anteriores, de las herencias, legados o cualesquier otros títulos sucesorios y la de la adquisición actual.

## Cálculo

```catala
declaration general_scale content list of Fiscal_math.ScaleBracket
  equals [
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

declaration adjusted_wealth content decimal
  depends on wealth content money, marital_share content money, gifts content money
  equals (decimal of wealth) + (decimal of marital_share) - (decimal of gifts)

declaration coefficient content decimal
  depends on kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup,
    affinity content boolean, wealth content decimal
  equals
    if kinship = GroupIV then
      (if wealth <= 400000.0 then 1.7000 else if wealth <= 2000000.0 then 1.7850
       else if wealth <= 4000000.0 then 1.8700 else 2.0400)
    else if kinship = GroupIII and affinity then
      (if wealth <= 400000.0 then 1.6575 else if wealth <= 2000000.0 then 1.7000
       else if wealth <= 4000000.0 then 1.7850 else 1.9550)
    else if kinship = GroupIII then
      (if wealth <= 400000.0 then 1.2706 else if wealth <= 2000000.0 then 1.3341
       else if wealth <= 4000000.0 then 1.3977 else 1.5247)
    else
      (if wealth <= 400000.0 then 1.0000 else if wealth <= 2000000.0 then 1.0500
       else if wealth <= 4000000.0 then 1.1000 else 1.2000)

declaration band_excess content decimal
  depends on gross content money, multiplier content decimal,
    kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup,
    affinity content boolean, provisional content boolean, wealth content decimal
  equals
    if provisional or wealth <= 400000.0 then 0.0
    else
      let limit equals
        if wealth <= 2000000.0 then 400000.0
        else if wealth <= 4000000.0 then 2000000.0
        else 4000000.0
      in
      let previous equals coefficient of kinship, affinity, limit in
      Decimal.max of 0.0, ((decimal of gross) * (multiplier - previous) - (wealth - limit))

scope BalearicIslandsIsdInheritanceTariff:
  label general_tariff
  definition applicable_scale equals general_scale

  label family_tariff
  exception general_tariff
  definition applicable_scale
  under condition relationship_group = GroupI or relationship_group = GroupII
  consequence equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0 -- bracket_width: Present content $700,000 -- applicable_rate: 1% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $700,000 -- bracket_width: Present content $300,000 -- applicable_rate: 8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $1,000,000 -- bracket_width: Present content $1,000,000 -- applicable_rate: 11% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $2,000,000 -- bracket_width: Present content $1,000,000 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000 -- bracket_width: Absent -- applicable_rate: 20% }
  ]

  exception family_tariff
  definition applicable_scale
  under condition unknown_heirs
  consequence equals general_scale

  definition gross_tax equals
    money of (Decimal.sum of (map each bracket among applicable_scale to
      let excess equals Decimal.max of 0.0,
        ((decimal of theoretical_taxable_base) - (decimal of bracket.bracket_floor)) in
      let portion equals
        match bracket.bracket_width with pattern
        -- Absent: excess
        -- Present content width: Decimal.min of excess, (decimal of width)
      in
      portion * bracket.applicable_rate))

  label known_heirs
  definition multiplier_coefficient equals
    coefficient of relationship_group, collateral_by_affinity,
      (adjusted_wealth of preexisting_wealth, marital_property_received, prior_taxed_gifts)

  exception known_heirs
  definition multiplier_coefficient
  under condition unknown_heirs
  consequence equals 2.0400

  definition excess_reduction equals
    money of (band_excess of gross_tax, multiplier_coefficient, relationship_group,
      collateral_by_affinity, unknown_heirs,
      (adjusted_wealth of preexisting_wealth, marital_property_received, prior_taxed_gifts))

  definition tax_liability equals
    let relief equals band_excess of gross_tax, multiplier_coefficient, relationship_group,
      collateral_by_affinity, unknown_heirs,
      (adjusted_wealth of preexisting_wealth, marital_property_received, prior_taxed_gifts) in
    let corrected equals (decimal of gross_tax) * multiplier_coefficient - relief in
    if theoretical_taxable_base > $0 and reduced_taxable_base > $0
    then money of (corrected * (decimal of reduced_taxable_base) / (decimal of theoretical_taxable_base))
    else $0
```
