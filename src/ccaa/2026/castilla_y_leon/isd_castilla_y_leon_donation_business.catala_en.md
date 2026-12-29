> Module Isd_castilla_y_leon_donation_business

# W8-CL-08 · ISD 2026 · Castilla y León · Donaciones · empresa y mejora por plantilla

## `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:700-714`

###### Artículo 20. Reducción por donaciones para la constitución o ampliación de una empresa individual o de un negocio profesional.

1\. En las donaciones de empresas individuales o de negocios profesionales y de dinero destinado a su constitución o ampliación efectuadas por ascendientes, adoptantes o colaterales hasta el tercer grado por consanguinidad o afinidad, se aplicará una reducción del 99 por 100, siempre que se cumplan los siguientes requisitos:

a) Que la empresa individual o el negocio profesional tengan su domicilio fiscal y social en el territorio de la Comunidad de Castilla y León.

b) Que la empresa individual o negocio profesional no tengan por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4.º Ocho. Dos. a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

c) Que la empresa individual o negocio profesional se mantenga durante los cinco años siguientes a la fecha de la escritura pública de donación, salvo que el donatario falleciera dentro de ese plazo.

d) Que la donación se formalice en escritura pública. En el caso de donación de dinero, constará expresamente que el destino de la donación es, exclusivamente, la constitución o ampliación de una empresa individual o negocio profesional que cumpla los requisitos que se señalan en el presente artículo.

e) Que, en el caso de donación de dinero, la constitución o ampliación de la empresa individual o del negocio profesional se produzca en el plazo máximo de seis meses desde la fecha de formalización de la donación.

2\. En el caso de que sea de aplicación la reducción en la base por la transmisión de participaciones en entidades regulada en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se aplicará un porcentaje de reducción del 99% en sustitución del porcentaje del 95% previsto en el artículo citado cuando la entidad mantenga la plantilla global de trabajadores del año en que se produzca la donación, en términos de personas/año regulados en la normativa laboral, durante los tres años siguientes.

## Contrato de cálculo · ADR 083

La elegibilidad del donante y la permanencia desde la escritura se acreditan en el expediente. La mejora se calcula sobre el valor original. Si no procede, el llamador conserva la reducción estatal que corresponda.

Remisiones de entrada del expediente · `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:734-758`.

```catala-metadata
declaration scope IsdCastillaYLeonBusinessGift:
  input donated_business_acquisition_value content money
  input qualifying_donor content boolean
  input local_domiciles content boolean
  input non_passive_business content boolean
  input retention_met content boolean
  input donation_formalized_in_public_deed content boolean
  input cash_gift content boolean
  input exclusive_purpose_in_deed content boolean
  input deed_date content date
  input investment_date content optional of date
  output business_donation_reduction content money

declaration scope IsdCastillaYLeonShareGift:
  input share_value content money
  input state_eligible content boolean
  input staff_retained_three_years content boolean
  output improved_reduction_applies content boolean
  output improved_share_reduction content money
```

```catala
scope IsdCastillaYLeonBusinessGift:
  assertion donated_business_acquisition_value >= $0
  definition business_donation_reduction equals
    let timely_investment equals
      match investment_date with pattern
      -- Absent: false
      -- Present content invested:
        invested >= deed_date and invested <= (Date.add_round_down of deed_date, 6 month)
    in
    if qualifying_donor and local_domiciles and non_passive_business and retention_met
      and donation_formalized_in_public_deed
      and (if cash_gift then exclusive_purpose_in_deed and timely_investment else true)
    then money of ((decimal of donated_business_acquisition_value) * 99%) else $0

scope IsdCastillaYLeonShareGift:
  assertion share_value >= $0
  definition improved_reduction_applies equals state_eligible and staff_retained_three_years
  definition improved_share_reduction equals
    if improved_reduction_applies then money of ((decimal of share_value) * 99%) else $0
```
