> Module Isd_murcia_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-MU-06 · ISD 2026 · Región de Murcia · sucesiones · beneficio en cuota

## `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:815-817`

Cinco. Bonificaciones en la cuota.

De acuerdo con lo dispuesto en el artículo 48.1.d) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, en las adquisiciones mortis causa por sujetos pasivos incluidos en los grupos I y II del artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se aplicará una deducción autonómica del 99 % de la cuota que resulte después de aplicar las deducciones estatales y autonómicas que, en su caso, procedan.

```catala-metadata
declaration scope IsdMurciaInheritanceBonus:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input theoretical_tax_liability content money
  input prior_deductions content money
  output tax_liability content money
  output bonus_rate content decimal
  output regional_bonus_amount content money
  output net_tax content money
```

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration current_tax content decimal
  depends on liability content money, current_base content money, total_base content money
  equals
    if total_base <= $0 then 0.0
    else (positive of liability) * (positive of current_base) / (decimal of total_base)

declaration remaining_tax content decimal
  depends on liability content money, current_base content money, total_base content money,
    deductions content money
  equals Decimal.max of 0.0,
    ((current_tax of liability, current_base, total_base) - (positive of deductions))

scope IsdMurciaInheritanceBonus:
  definition tax_liability equals
    money of (current_tax of theoretical_tax_liability, reduced_taxable_base, theoretical_taxable_base)

  definition bonus_rate equals
    if relationship_group = GroupI or relationship_group = GroupII
    then 99% else 0%

  definition regional_bonus_amount equals
    money of ((remaining_tax of theoretical_tax_liability, reduced_taxable_base,
      theoretical_taxable_base, prior_deductions) * bonus_rate)

  definition net_tax equals
    money of ((remaining_tax of theoretical_tax_liability, reduced_taxable_base,
      theoretical_taxable_base, prior_deductions) * (100% - bonus_rate))
```
