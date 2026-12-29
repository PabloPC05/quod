> Module Isd_canarias_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-CA-15 · ISD 2026 · Canarias · Donaciones · documento e histórico

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1339-1341`

###### Artículo 26 sexies. Bonificación de la cuota por parentesco.

Los sujetos pasivos incluidos en los grupos I y II de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, aplicarán una bonificación del 99,9 por 100 de la cuota tributaria derivada de las adquisiciones “inter vivos”, siempre que la donación se formalice en documento público. No será necesaria esta formalización cuando se trate de contratos de seguros que deban tributar como donación. Esta bonificación no será aplicable a aquellas adquisiciones “inter vivos” que en los tres años anteriores se hayan beneficiado de la bonificación prevista en este artículo, salvo que, en dicho plazo, se produzca su adquisición “mortis causa”.

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1810-1814`

###### Artículo 41. Equiparación a cónyuges.

1\. Los miembros de las parejas de hecho tienen la asimilación a los cónyuges, con respecto al Impuesto sobre Sucesiones y Donaciones, el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados y a las deducciones autonómicas del Impuesto sobre la Renta de las Personas Físicas. Lo anterior no será de aplicación a la tributación conjunta respecto al tramo autonómico del Impuesto sobre la Renta de las Personas Físicas. Los efectos de esta asimilación sólo se producirán con relación a las materias que, en el ejercicio de las competencias normativas delegadas por el Estado, hayan sido dictadas por la Comunidad Autónoma de Canarias.

2\. La acreditación de la condición de pareja de hecho puede realizarse, a los efectos de lo dispuesto en el apartado 1 anterior, por cualquier medio de prueba admitido en Derecho.

```catala-metadata
declaration scope IsdCanariasDonationAccumulation:
  input reduced_taxable_base content money
  input accumulated_previous_taxable_bases content money
  output theoretical_taxable_base content money

declaration scope IsdCanariasDonationSettlement:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  input multiplier_coefficient content decimal
  input excess_reduction content money
  input state_tax_liability content money
  input state_deductions content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input public_document content boolean
  input insurance_taxed_as_gift content boolean
  input accrual_date content date
  input previous_bonus_date content optional of date
  input intervening_inheritance_date content optional of date
  output tax_liability content money
  output regional_bonus_amount content money
  output net_tax content money
```

```catala
scope IsdCanariasDonationAccumulation:
  assertion reduced_taxable_base >= $0 and accumulated_previous_taxable_bases >= $0
  definition theoretical_taxable_base equals reduced_taxable_base + accumulated_previous_taxable_bases

declaration corrected_tax content decimal
  depends on gross content money, coefficient content decimal, excess content money
  equals Decimal.max of 0.0, ((decimal of gross) * coefficient - (decimal of excess))

declaration current_liability content decimal
  depends on gross content money, coefficient content decimal, excess content money,
    current_base content money, total_base content money
  equals
    if total_base = $0 then 0.0
    else (corrected_tax of gross, coefficient, excess) * (decimal of current_base) / (decimal of total_base)

declaration available_tax content decimal
  depends on current_tax content decimal, deductions content money
  equals Decimal.max of 0.0, (current_tax - (decimal of deductions))

declaration exact_bonus content decimal
  depends on current_tax content decimal, deductions content money,
    kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup, documented content boolean, insurance content boolean
  equals
    let eligible equals
      if (kinship = GroupI or kinship = GroupII) and (documented or insurance)
      then 1.0 else 0.0
    in Decimal.min of (available_tax of current_tax, deductions), (current_tax * eligible * 99.9%)

# Fechas referidas al mismo bien o derecho, con independencia de las partes.
declaration recent_gift content boolean
  depends on previous content optional of date, current_date content date
  equals
    match previous with pattern
    -- Absent: false
    -- Present content prior: current_date <= (Date.add_round_down of prior, 3 year)

declaration inherited_after_gift content boolean
  depends on previous content optional of date, inherited content optional of date
  equals
    match previous with pattern
    -- Absent: false
    -- Present content prior:
      (match inherited with pattern
       -- Absent: false
       -- Present content succession: succession > prior)

scope IsdCanariasDonationSettlement:
  assertion theoretical_taxable_base >= reduced_taxable_base and reduced_taxable_base >= $0
  assertion gross_tax >= $0 and multiplier_coefficient >= 0.0 and excess_reduction >= $0
  assertion state_deductions >= $0
  assertion state_tax_liability = (money of (corrected_tax of gross_tax, multiplier_coefficient, excess_reduction))
  assertion (match previous_bonus_date with pattern
    -- Absent: true
    -- Present content prior: prior < accrual_date)
  assertion (match intervening_inheritance_date with pattern
    -- Absent: true
    -- Present content succession: succession < accrual_date)

  definition tax_liability equals
    money of (current_liability of gross_tax, multiplier_coefficient,
      excess_reduction, reduced_taxable_base, theoretical_taxable_base)

  label ordinary_bonus
  definition regional_bonus_amount equals
    let current_tax equals current_liability of gross_tax, multiplier_coefficient,
      excess_reduction, reduced_taxable_base, theoretical_taxable_base in
    let bonus equals exact_bonus of current_tax, state_deductions, relationship_group,
      public_document, insurance_taxed_as_gift in
    money of bonus

  label repeated_gift_bonus
  exception ordinary_bonus
  definition regional_bonus_amount
  under condition recent_gift of previous_bonus_date, accrual_date
  consequence equals
    $0

  exception repeated_gift_bonus
  definition regional_bonus_amount
  under condition inherited_after_gift of previous_bonus_date, intervening_inheritance_date
  consequence equals
    let current_tax equals current_liability of gross_tax, multiplier_coefficient,
      excess_reduction, reduced_taxable_base, theoretical_taxable_base in
    let bonus equals exact_bonus of current_tax, state_deductions, relationship_group,
      public_document, insurance_taxed_as_gift in
    money of bonus

  label ordinary_net
  definition net_tax equals
    let current_tax equals current_liability of gross_tax, multiplier_coefficient,
      excess_reduction, reduced_taxable_base, theoretical_taxable_base in
    let bonus equals exact_bonus of current_tax, state_deductions, relationship_group,
      public_document, insurance_taxed_as_gift in
    money of ((available_tax of current_tax, state_deductions) - bonus)

  label repeated_gift_net
  exception ordinary_net
  definition net_tax
  under condition recent_gift of previous_bonus_date, accrual_date
  consequence equals
    let current_tax equals current_liability of gross_tax, multiplier_coefficient,
      excess_reduction, reduced_taxable_base, theoretical_taxable_base in
    money of (available_tax of current_tax, state_deductions)

  exception repeated_gift_net
  definition net_tax
  under condition inherited_after_gift of previous_bonus_date, intervening_inheritance_date
  consequence equals
    let current_tax equals current_liability of gross_tax, multiplier_coefficient,
      excess_reduction, reduced_taxable_base, theoretical_taxable_base in
    let bonus equals exact_bonus of current_tax, state_deductions, relationship_group,
      public_document, insurance_taxed_as_gift in
    money of ((available_tax of current_tax, state_deductions) - bonus)
```
