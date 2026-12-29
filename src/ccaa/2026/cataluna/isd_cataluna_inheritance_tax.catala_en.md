> Module Isd_cataluna_inheritance_tax
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-20 — ISD 2026 · Cataluña · Sucesiones · bonificación

```catala-metadata
declaration scope CataloniaIsdInheritanceTax:
  input taxable_base content money
  input tax_liability content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input spouse content boolean
  input equivalent_spouse content boolean
  input blood_direct_relative content boolean
  input fatal_gender_violence_proven content boolean
  input split_ownership content boolean
  input theoretical_gross_base content money
  input incompatible_last_election content boolean
  input state_bonuses content money
  input state_deductions content money
  input payments_on_account content money
  input bonus_claimed content boolean
  output bonus_rate content decimal
  output regional_bonus_amount content money
  output net_tax content money
  output tax_payable content money
```

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1427-1483`

###### Artículo 633-4. Bonificación de la cuota tributaria.

1\. Los cónyuges pueden aplicar una bonificación del 99 % de la cuota tributaria del impuesto sobre sucesiones en las adquisiciones por causa de muerte, incluidas las cantidades percibidas por las personas beneficiarias de seguros de vida que se acumulan al resto de bienes y derechos que integran su porción hereditaria.

1 bis. Los descendientes y los ascendientes consanguíneos pueden aplicar una bonificación del 99 % de la cuota tributaria del impuesto sobre sucesiones en las adquisiciones por causa de muerte, de una causante víctima de violencia machista, que haya muerto como consecuencia de actos derivados de esta violencia, incluidas las cantidades derivadas de seguros de vida que se acumulan a la porción hereditaria.

La condición de víctima de violencia machista se acredita por alguno de los medios de prueba establecidos en la Ley 5/2008, de 24 de abril, del derecho de las mujeres a erradicar la violencia machista.

2\. El resto de contribuyentes de los grupos I y II pueden aplicar la bonificación en el porcentaje medio ponderado que resulte de la aplicación para cada tramo de base imponible de los siguientes porcentajes:

a) Para los contribuyentes del grupo I:

| Base imponible Hasta (euros) | Bonificación (%) | Resto base imponible Hasta (euros) | Bonificación marginal (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 100.000,00 | 99,00 |
| 100.000,00 | 99,00 | 100.000,00 | 97,00 |
| 200.000,00 | 98,00 | 100.000,00 | 95,00 |
| 300.000,00 | 97,00 | 200.000,00 | 90,00 |
| 500.000,00 | 94,20 | 250.000,00 | 80,00 |
| 750.000,00 | 89,47 | 250.000,00 | 70,00 |
| 1.000.000,00 | 84,60 | 500.000,00 | 60,00 |
| 1.500.000,00 | 76,40 | 500.000,00 | 50,00 |
| 2.000.000,00 | 69,80 | 500.000,00 | 40,00 |
| 2.500.000,00 | 63,84 | 500.000,00 | 25,00 |
| 3.000.000,00 | 57,37 | En adelante | 20,00 |

b) Para el resto de contribuyentes del grupo II:

| Base imponible Hasta (euros) | Bonificación(%) | Resto base imponible Hasta (euros) | Bonificación marginal (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 100.000,00 | 60,00 |
| 100.000,00 | 60,00 | 100.000,00 | 55,00 |
| 200.000,00 | 57,50 | 100.000,00 | 50,00 |
| 300.000,00 | 55,00 | 200.000,00 | 45,00 |
| 500.000,00 | 51,00 | 250.000,00 | 40,00 |
| 750.000,00 | 47,33 | 250.000,00 | 35,00 |
| 1.000.000,00 | 44,25 | 500.000,00 | 30,00 |
| 1.500.000,00 | 39,50 | 500.000,00 | 25,00 |
| 2.000.000,00 | 35,88 | 500.000,00 | 20,00 |
| 2.500.000,00 | 32,70 | 500.000,00 | 10,00 |
| 3.000.000,00 | 28,92 | En adelante | 0,00 |

3\. En caso de desmembramiento del dominio, la base imponible a la que se refiere el apartado 2 es la base imponible teórica.

4\. Los contribuyentes de los grupos I y II a los que se refiere el apartado 2 no tienen derecho a la bonificación en caso de que opten por aplicar cualquiera de las siguientes reducciones y exenciones:

a) Las reducciones establecidas por las subsecciones de tercera a décima, salvo la reducción por vivienda habitual establecida por la subsección sexta, que es aplicable en todos los casos.

b) Las exenciones y reducciones reguladas por la Ley 19/1995, de 4 de julio, de modernización de las explotaciones agrarias.

c) Cualquier otra reducción de la base imponible o exención que requiera que el contribuyente la solicite y que dependa de la concurrencia de determinados requisitos cuyo cumplimiento corresponda exclusivamente a la voluntad del contribuyente.

5\. El porcentaje medio ponderado resultante debe tener solo dos decimales, de modo que se aproximan las milésimas a la centésima más próxima: si la milésima es igual o inferior a 5, se mantiene la centésima; si es superior a 5, se aproxima a la centésima superior.

6\. La opción a la que se refiere el apartado 4 se entiende ejercida con la presentación de la autoliquidación. Si durante el plazo voluntario de presentación de la autoliquidación el contribuyente manifiesta opciones distintas, se entiende que vale la opción manifestada en último lugar.

El derecho de opción no se rehabilita si, como resultado de la comprobación administrativa, se constata que no se pueden aplicar una o más de una de las reducciones o exenciones que especifica el apartado 4. Tampoco se rehabilita si se incumplen las reglas de mantenimiento a las que queda condicionado el disfrute definitivo de las reducciones o exenciones mencionadas.

```catala
scope CataloniaIsdInheritanceTax:
  label weighted
  definition bonus_rate equals
    let base equals decimal of (if split_ownership then theoretical_gross_base else taxable_base) in
    let first_group equals relationship_group = GroupI in
    let brackets equals [
      Fiscal_math.ScaleBracket { -- bracket_floor: $0 -- bracket_width: Present content $100,000 -- applicable_rate: (if first_group then 99% else 60%) };
      Fiscal_math.ScaleBracket { -- bracket_floor: $100,000 -- bracket_width: Present content $100,000 -- applicable_rate: (if first_group then 97% else 55%) };
      Fiscal_math.ScaleBracket { -- bracket_floor: $200,000 -- bracket_width: Present content $100,000 -- applicable_rate: (if first_group then 95% else 50%) };
      Fiscal_math.ScaleBracket { -- bracket_floor: $300,000 -- bracket_width: Present content $200,000 -- applicable_rate: (if first_group then 90% else 45%) };
      Fiscal_math.ScaleBracket { -- bracket_floor: $500,000 -- bracket_width: Present content $250,000 -- applicable_rate: (if first_group then 80% else 40%) };
      Fiscal_math.ScaleBracket { -- bracket_floor: $750,000 -- bracket_width: Present content $250,000 -- applicable_rate: (if first_group then 70% else 35%) };
      Fiscal_math.ScaleBracket { -- bracket_floor: $1,000,000 -- bracket_width: Present content $500,000 -- applicable_rate: (if first_group then 60% else 30%) };
      Fiscal_math.ScaleBracket { -- bracket_floor: $1,500,000 -- bracket_width: Present content $500,000 -- applicable_rate: (if first_group then 50% else 25%) };
      Fiscal_math.ScaleBracket { -- bracket_floor: $2,000,000 -- bracket_width: Present content $500,000 -- applicable_rate: (if first_group then 40% else 20%) };
      Fiscal_math.ScaleBracket { -- bracket_floor: $2,500,000 -- bracket_width: Present content $500,000 -- applicable_rate: (if first_group then 25% else 10%) };
      Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000 -- bracket_width: Absent -- applicable_rate: (if first_group then 20% else 0%) }
    ] in
    if bonus_claimed and not incompatible_last_election and base > 0.0
       and (first_group or relationship_group = GroupII)
    then
      let weighted_sum equals Decimal.sum of (map each bracket among brackets to
      let excess equals Decimal.max of 0.0, (base - (decimal of bracket.bracket_floor)) in
      let portion equals
        match bracket.bracket_width with pattern
        -- Absent: excess
        -- Present content width: Decimal.min of excess, (decimal of width)
      in
      portion * bracket.applicable_rate) in
      # 633-4.5: truncar después de desplazar el corte a seis milésimas de punto.
      let units equals integer of (weighted_sum * 10000.0 / base + 0.4) in
      (decimal of units) / 10000.0
    else 0.0

  exception weighted
  definition bonus_rate
  under condition bonus_claimed and (spouse or equivalent_spouse or
    (blood_direct_relative and fatal_gender_violence_proven))
  consequence equals 99%

  definition regional_bonus_amount equals
    let liability equals decimal of tax_liability in
    let balance equals liability - (Decimal.max of 0.0, (decimal of state_bonuses)) in
    money of (Decimal.max of 0.0, (Decimal.min of balance, (liability * bonus_rate)))

  definition net_tax equals
    money of (Decimal.max of 0.0, ((decimal of tax_liability)
      - (Decimal.max of 0.0, (decimal of state_bonuses))
      - (decimal of regional_bonus_amount)
      - (Decimal.max of 0.0, (decimal of state_deductions))))

  definition tax_payable equals net_tax - payments_on_account
```
