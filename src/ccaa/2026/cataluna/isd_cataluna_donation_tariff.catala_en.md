> Module Isd_cataluna_donation_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-34 — ISD 2026 · Cataluña · Donaciones · tarifa y coeficiente

```catala-metadata
declaration scope CataloniaIsdDonationTariff:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  input judicial_ruling content boolean
  input public_deed content boolean
  input deed_required_for_validity content boolean
  input delivery_or_contract_date content date
  input deed_date content optional of date
  input excluded_insurance content boolean
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output gross_tax content money
  output multiplier_coefficient content decimal
  output tax_liability content money
```

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1385-1395`

###### Artículo 633-1. Tarifa general.

La cuota íntegra del impuesto sobre sucesiones y donaciones se obtiene como resultado de aplicar a la base liquidable la siguiente escala:

| Base liquidable Hasta (euros) | Cuota íntegra (euros) | Resto base liquidable Hasta (euros) | Tipo aplicable (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 50.000,00 | 7 |
| 50.000,00 | 3.500,00 | 150.000,00 | 11 |
| 150.000,00 | 14.500,00 | 400.000,00 | 17 |
| 400.000,00 | 57.000,00 | 800.000,00 | 24 |
| 800.000,00 | 153.000,00 | En adelante | 32 |

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1397-1413`

###### Artículo 633-2. Tarifa reducida.

1\. La cuota íntegra del impuesto sobre sucesiones y donaciones en las transmisiones lucrativas entre vivos a favor de contribuyentes de los grupos I y II que define el artículo 631-2 se obtiene como resultado de aplicar a la base liquidable la siguiente escala:

| Base liquidable Hasta (euros) | Cuota íntegra (euros) | Resto base liquidable Hasta (euros) | Tipo aplicable (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 200.000,00 | 5 |
| 200.000,00 | 10.000,00 | 600.000,00 | 7 |
| 600.000,00 | 38.000,00 | En adelante | 9 |

2\. Para poder aplicar la tarifa que establece el apartado 1, la donación entre vivos, o el negocio jurídico equiparable, debe haberse formalizado en escritura pública o sentencia judicial. Si la escritura no es requisito de validez, es necesario que el otorgante u otorgantes la eleven a pública:

a) En el plazo de un mes, a contar desde la fecha de entrega del bien.

b) En el caso del negocio jurídico equiparable, en el plazo de un mes, a contar desde la celebración del negocio.

La tarifa establecida por el apartado 1 no es aplicable a los negocios jurídicos a los que se refiere la letra *e* del artículo 12 del Real decreto 1629/1991, de 8 de noviembre, por el que se aprueba el Reglamento del impuesto sobre sucesiones y donaciones.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1415-1425`

###### Artículo 633-3. Cuota tributaria.

La cuota tributaria por el impuesto sobre sucesiones y donaciones se obtiene aplicando a la cuota íntegra el coeficiente multiplicador que corresponda de los que se indican a continuación, establecidos en función del patrimonio preexistente del contribuyente y del grupo, según el grado de parentesco señalado en el artículo 631-2:

| Patrimonio preexistente (euros) | I y II | III | IV |
| --- | --- | --- | --- |
| Patrimonio preexistente (euros) | Grupos de parentesco | Grupos de parentesco | Grupos de parentesco |
| De 0 a 500.000. | 1,0000 | 1,5882 | 2,0000 |
| De 500.000,01 a 2.000.000,00. | 1,1000 | 1,5882 | 2,0000 |
| De 2.000.000,01 a 4.000.000,00. | 1,1500 | 1,5882 | 2,0000 |
| Más de 4.000.000,00. | 1,2000 | 1,5882 | 2,0000 |

## `sources/isd_29_1987/2026/BOE-A-1987-28141.md:641-647`

###### Artículo 30. Acumulación de donaciones y contratos y pactos sucesorios.

1\. Las donaciones y demás transmisiones ''inter vivos'' equiparables que se otorguen por un mismo donante a un mismo donatario, así como las adquisiciones producidas en vida del causante como consecuencia de contratos y pactos sucesorios formalizados entre las mismas personas, todas ellas dentro del plazo de tres años, a contar desde la fecha de cada una, se considerarán como una sola transmisión a los efectos de la liquidación del impuesto. Para determinar la cuota tributaria se aplicará, a la base liquidable de la actual adquisición, el tipo medio correspondiente a la base liquidable teórica del total de las adquisiciones acumuladas.

2\. Lo dispuesto en el apartado anterior, a efectos de la determinación de la cuota tributaria, será igualmente aplicable a las donaciones y demás transmisiones ''inter vivos'' equiparables y a las adquisiciones producidas en vida del causante como consecuencia de contratos y pactos sucesorios acumulables a la sucesión que se cause por el donante o causante a favor del donatario o sucesor «mortis causa», siempre que el plazo que medie entre ésta y aquéllas no exceda de cuatro años.

3\. A estos efectos se entenderá por base liquidable teórica del total de las adquisiciones acumuladas la suma de las bases liquidables de las donaciones y demás transmisiones ''inter vivos'' equiparables anteriores, de las herencias, legados o cualesquier otros títulos sucesorios y la de la adquisición actual.

```catala
declaration unrounded_gross_tax content decimal
  depends on base_amount content money, scale_brackets content list of Fiscal_math.ScaleBracket
  equals
    let base equals decimal of base_amount in
    Decimal.sum of (map each bracket among scale_brackets to
      let excess equals Decimal.max of 0.0, (base - (decimal of bracket.bracket_floor)) in
      let portion equals
        match bracket.bracket_width with pattern
        -- Absent: excess
        -- Present content width: Decimal.min of excess, (decimal of width)
      in
      portion * bracket.applicable_rate)

scope CataloniaIsdDonationTariff:
  label general_tariff
  definition applicable_scale equals
    [
      Fiscal_math.ScaleBracket { -- bracket_floor: $0 -- bracket_width: Present content $50,000 -- applicable_rate: 7% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $50,000 -- bracket_width: Present content $100,000 -- applicable_rate: 11% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $150,000 -- bracket_width: Present content $250,000 -- applicable_rate: 17% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $400,000 -- bracket_width: Present content $400,000 -- applicable_rate: 24% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $800,000 -- bracket_width: Absent -- applicable_rate: 32% }
    ]

  exception general_tariff
  definition applicable_scale
  under condition
    (relationship_group = GroupI or relationship_group = GroupII)
    and excluded_insurance = false
    and (judicial_ruling or
      (public_deed and (deed_required_for_validity or
        (match deed_date with pattern
         -- Absent: false
         -- Present content signed:
           signed >= delivery_or_contract_date and
           signed <= (Date.add_round_down of delivery_or_contract_date, 1 month)))))
  consequence equals
    [
      Fiscal_math.ScaleBracket { -- bracket_floor: $0 -- bracket_width: Present content $200,000 -- applicable_rate: 5% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $200,000 -- bracket_width: Present content $400,000 -- applicable_rate: 7% };
      Fiscal_math.ScaleBracket { -- bracket_floor: $600,000 -- bracket_width: Absent -- applicable_rate: 9% }
    ]

  definition gross_tax equals
    money of (unrounded_gross_tax of theoretical_taxable_base, applicable_scale)

  definition multiplier_coefficient equals
    let close_family_rate equals
      if preexisting_wealth <= $500,000 then 1.0
      else if preexisting_wealth <= $2,000,000 then 1.10
      else if preexisting_wealth <= $4,000,000 then 1.15
      else 1.20
    in
    match relationship_group with pattern
    -- GroupI: close_family_rate
    -- GroupII: close_family_rate
    -- GroupIII: 1.5882
    -- GroupIV: 2.0

  definition tax_liability equals
    if theoretical_taxable_base > $0 and reduced_taxable_base > $0
    then
      let gross equals unrounded_gross_tax of theoretical_taxable_base, applicable_scale in
      money of (gross * multiplier_coefficient
                * (decimal of reduced_taxable_base) / (decimal of theoretical_taxable_base))
    else $0
```
