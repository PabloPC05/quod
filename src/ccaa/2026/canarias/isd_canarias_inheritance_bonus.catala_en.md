> Module Isd_canarias_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-CA-09 · ISD 2026 · Canarias · Sucesiones · bonificación de la cuota

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1147-1149`

###### Artículo 24 ter. Bonificación de la cuota por parentesco.

Los sujetos pasivos incluidos en los grupos I, II y III de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, aplicarán una bonificación del 99,9 por 100 de la cuota tributaria derivada de las adquisiciones mortis causa y de cantidades percibidas por los beneficiarios de seguros sobre la vida que se acumulen al resto de bienes y derechos que integran la porción hereditaria del beneficiario.

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1810-1814`

###### Artículo 41. Equiparación a cónyuges.

1\. Los miembros de las parejas de hecho tienen la asimilación a los cónyuges, con respecto al Impuesto sobre Sucesiones y Donaciones, el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados y a las deducciones autonómicas del Impuesto sobre la Renta de las Personas Físicas. Lo anterior no será de aplicación a la tributación conjunta respecto al tramo autonómico del Impuesto sobre la Renta de las Personas Físicas. Los efectos de esta asimilación sólo se producirán con relación a las materias que, en el ejercicio de las competencias normativas delegadas por el Estado, hayan sido dictadas por la Comunidad Autónoma de Canarias.

2\. La acreditación de la condición de pareja de hecho puede realizarse, a los efectos de lo dispuesto en el apartado 1 anterior, por cualquier medio de prueba admitido en Derecho.

```catala-metadata
declaration scope IsdCanariasInheritanceAccumulation:
  input reduced_taxable_base content money
  input accumulated_previous_taxable_bases content money
  output theoretical_taxable_base content money

declaration scope IsdCanariasInheritanceSettlement:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  input multiplier_coefficient content decimal
  input excess_reduction content money
  input state_tax_liability content money
  input state_deductions content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input eligible_inheritance_share content decimal
  output tax_liability content money
  output regional_bonus_amount content money
  output net_tax content money
```

```catala
scope IsdCanariasInheritanceAccumulation:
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
    kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup, fraction content decimal
  equals
    let eligible equals
      if kinship = GroupIV then 0.0 else fraction
    in Decimal.min of (available_tax of current_tax, deductions), (current_tax * eligible * 99.9%)

scope IsdCanariasInheritanceSettlement:
  assertion theoretical_taxable_base >= reduced_taxable_base and reduced_taxable_base >= $0
  assertion gross_tax >= $0 and multiplier_coefficient >= 0.0 and excess_reduction >= $0
  assertion state_deductions >= $0
  assertion state_tax_liability = (money of (corrected_tax of gross_tax, multiplier_coefficient, excess_reduction))
  assertion eligible_inheritance_share >= 0.0 and eligible_inheritance_share <= 1.0

  definition tax_liability equals
    money of (current_liability of gross_tax, multiplier_coefficient,
      excess_reduction, reduced_taxable_base, theoretical_taxable_base)

  definition regional_bonus_amount equals
    let current_tax equals current_liability of gross_tax, multiplier_coefficient,
      excess_reduction, reduced_taxable_base, theoretical_taxable_base in
    let bonus equals exact_bonus of current_tax, state_deductions, relationship_group,
      eligible_inheritance_share in
    money of bonus

  definition net_tax equals
    let current_tax equals current_liability of gross_tax, multiplier_coefficient,
      excess_reduction, reduced_taxable_base, theoretical_taxable_base in
    let bonus equals exact_bonus of current_tax, state_deductions, relationship_group,
      eligible_inheritance_share in
    money of ((available_tax of current_tax, state_deductions) - bonus)
```
