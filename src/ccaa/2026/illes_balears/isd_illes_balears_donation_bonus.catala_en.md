> Module Isd_illes_balears_donation_bonus
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-IB-26 · ISD 2026 · Illes Balears · Donaciones · pensión vitalicia

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1897-1899`

###### Artículo 53. Cuota bonificada.

En las adquisiciones lucrativas entre vivos, la cuota bonificada será el resultado de aplicar sobre la cuota íntegra corregida las bonificaciones estatales que procedan y, posteriormente, las establecidas en esta subsección.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1903-1923`

###### Artículo 53 bis. Bonificación autonómica por las donaciones resultantes de cesiones de bienes inmuebles a cambio de pensiones de alimentos vitalicias.

1\. En las donaciones que, de acuerdo con el artículo 14.6 del texto refundido de la Ley del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados, aprobado por el Real decreto legislativo 1/1993, de 24 de septiembre, resulten del exceso del valor del bien inmueble que se ceda respecto de la pensión de alimentos vitalicia que el cesionario del bien constituya a favor del cedente, se aplicarán las siguientes bonificaciones sobre la cuota íntegra:

a) El 70 % cuando el parentesco de la persona cesionaria del bien, respecto de la persona cedente, sea uno de los que integran el grupo III.

b) El 73 % cuando el parentesco de la persona cesionaria del bien, respecto de la persona cedente, sea uno de los que integran el grupo IV.

2\. En todo caso, la aplicación de esta bonificación exigirá que se verifiquen los siguientes requisitos:

a) El parentesco de la persona cesionaria del bien, respecto de la persona cedente, deberá ser uno de los que integran los grupos III o IV.

b) La persona que cede el bien ha de ser mayor de 65 años o tener un grado de minusvalía física, psíquica o sensorial igual o superior al 65 %.

c) Ha de tratarse de la primera cesión de un bien inmueble para el cedente a cambio de una pensión de alimentos vitalicia.

d) El bien que se cede ha de tener un valor igual o inferior a 300.000 euros.

e) El bien cedido deberá mantenerse en el patrimonio del cesionario durante un plazo mínimo de diez años desde la adquisición, excepto que el cesionario fallezca durante dicho plazo.

3\. El incumplimiento del requisito de permanencia regulado en la letra e) del apartado anterior supondrá la pérdida del beneficio fiscal, y el contribuyente deberá incluir en la declaración del impuesto correspondiente al ejercicio en el que se produzca el incumplimiento la parte del impuesto que se haya dejado de pagar como consecuencia de la deducción practicada, junto con los correspondientes intereses de demora.

```catala-metadata
declaration scope BalearicIslandsIsdDonationBonus:
  input gross_tax content money
  input tax_liability content money
  input state_bonuses content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input qualifying_excess content boolean
  input transferor_age content integer
  input disability_rate content decimal
  input first_transfer content boolean
  input property_value content money
  input retained_or_death content boolean
  input excess_share_of_gross_tax content decimal
  output regional_bonus_amount content money
  output tax_after_bonuses content money
```

```catala
declaration bonus content decimal
  depends on gross content money, liability content money, state_amount content money,
    kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup,
    eligible content boolean, age content integer, disability content decimal,
    first content boolean, value content money, retained content boolean, share content decimal
  equals
    let available equals Decimal.max of 0.0, ((decimal of liability) - (decimal of state_amount)) in
    let rate equals if kinship = GroupIII then 70% else if kinship = GroupIV then 73% else 0% in
    if eligible and (age > 65 or disability >= 65%) and first and value <= $300,000
      and retained and gross > $0 and share > 0.0
    then Decimal.min of available, ((decimal of gross) * share * rate)
    else 0.0

scope BalearicIslandsIsdDonationBonus:
  definition regional_bonus_amount equals
    money of (bonus of gross_tax, tax_liability, state_bonuses, relationship_group,
      qualifying_excess, transferor_age, disability_rate, first_transfer,
      property_value, retained_or_death, excess_share_of_gross_tax)

  definition tax_after_bonuses equals
    let available equals Decimal.max of 0.0, ((decimal of tax_liability) - (decimal of state_bonuses)) in
    money of (available - (bonus of gross_tax, tax_liability, state_bonuses, relationship_group,
      qualifying_excess, transferor_age, disability_rate, first_transfer,
      property_value, retained_or_death, excess_share_of_gross_tax))
```
