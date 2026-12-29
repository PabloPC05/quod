> Module Isd_illes_balears_inheritance_bonus
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-IB-15 · ISD 2026 · Illes Balears · Sucesiones · cuota bonificada

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1563-1565`

###### Artículo 35. Cuota bonificada.

En las adquisiciones por causa de muerte, la cuota bonificada será el resultado de aplicar sobre la cuota íntegra corregida las bonificaciones estatales que procedan y, posteriormente, las establecidas en esta subsección.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1567-1573`

###### Artículo 36. Bonificación autonómica en las adquisiciones de sujetos pasivos incluidos en los grupos I y II.

1\. En las adquisiciones por causa de muerte, incluidos los pactos sucesorios, en las que los sujetos pasivos formen parte de los grupos I o II del artículo 21 de este texto refundido, se podrá aplicar una bonificación del 100% sobre la cuota íntegra corregida.

2\. Para poder aplicar esta bonificación, en caso de que se adquieran bienes inmuebles, se consignará, en su caso, en la escritura pública correspondiente el valor de los bienes inmuebles adquiridos, que no podrá superar en cada caso el valor de referencia incrementado en un 20 % o, cuando no exista este valor de referencia o no se pueda certificar por la Dirección General del Catastro, el valor de mercado.

3\. Esta bonificación no eximirá de la obligación de presentar la correspondiente autoliquidación del impuesto.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1583-1591`

###### Artículo 36 bis. Bonificación autonómica en las adquisiciones de sujetos pasivos incluidos en el grupo III.

1\. A las adquisiciones por causa de muerte, incluidos los pactos sucesorios, en las que los sujetos pasivos sean colaterales de segundo o tercer grado por consanguinidad del causante incluidos en el grupo III del artículo 21 de este texto refundido y no concurran con descendientes o adoptados del causante, o concurran con descendientes o adoptados del causante desheredados, se podrá aplicar una bonificación del 60% sobre la cuota íntegra corregida.

Para el resto de sujetos pasivos del citado grupo III se podrá aplicar una bonificación del 35% sobre la cuota íntegra corregida.

2\. Para poder aplicar esta bonificación, en caso de que se adquieran bienes inmuebles, se consignará, en su caso, en la escritura pública correspondiente el valor de los bienes inmuebles adquiridos, que no podrá superar en cada caso el valor de referencia incrementado en un 20 % o, cuando no exista este valor de referencia o no se pueda certificar por la Dirección General del Catastro, el valor de mercado.

3\. Esta bonificación no eximirá de la obligación de presentar la correspondiente autoliquidación del impuesto.

```catala-metadata
declaration scope BalearicIslandsIsdInheritanceBonus:
  input tax_liability content money
  input state_bonuses content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input blood_collateral_second_or_third content boolean
  input competing_non_disinherited_descendant content boolean
  input property_compliant content boolean
  input bonus_claimed content boolean
  input all_other_properties_compliant content boolean
  output regional_bonus_amount content money
  output tax_after_bonuses content money
```

```catala
declaration balance content decimal
  depends on liability content money, state_amount content money
  equals Decimal.max of 0.0, ((decimal of liability) - (decimal of state_amount))

declaration bonus content decimal
  depends on liability content money, state_amount content money,
    kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup,
    collateral content boolean, competing content boolean
  equals
    let rate equals
      match kinship with pattern
      -- GroupI: 100%
      -- GroupII: 100%
      -- GroupIII: (if collateral and (not competing) then 60% else 35%)
      -- GroupIV: 0%
    in
    Decimal.min of (balance of liability, state_amount), ((Decimal.max of 0.0, (decimal of liability)) * rate)

scope BalearicIslandsIsdInheritanceBonus:
  label no_bonus
  definition regional_bonus_amount equals $0

  exception no_bonus
  definition regional_bonus_amount
  under condition bonus_claimed and property_compliant and all_other_properties_compliant
  consequence equals
    money of (bonus of tax_liability, state_bonuses, relationship_group,
      blood_collateral_second_or_third, competing_non_disinherited_descendant)

  definition tax_after_bonuses equals
    let available equals balance of tax_liability, state_bonuses in
    if bonus_claimed and property_compliant and all_other_properties_compliant
    then money of (available - (bonus of tax_liability, state_bonuses, relationship_group,
      blood_collateral_second_or_third, competing_non_disinherited_descendant))
    else money of available
```
