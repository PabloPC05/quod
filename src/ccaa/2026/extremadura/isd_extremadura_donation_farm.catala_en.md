> Module Isd_extremadura_donation_farm
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-EX-11 — ISD 2026 · Extremadura · Donaciones · mejora agraria

```catala-metadata
declaration scope ExtremaduraIsdDonationFarm:
  input regional_farm_or_usufruct content money
  input spouse_or_descendant content boolean
  input equivalent_spouse content boolean
  input state_farm_conditions content boolean
  input same_portion_claimed content boolean
  input business_option content boolean
  input value_preserved content boolean
  input option_valid content boolean
  input payment_valid content boolean
  output farm_reduction content money
  output farm_reduction_exact content decimal
```

## Texto legal

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1162-1166 -->

###### Artículo 28. Mejora de la reducción en las donaciones de explotaciones agrarias.

En las donaciones a los descendientes y cónyuge de una explotación agraria situada en el territorio de Extremadura o de derechos de usufructo sobre la misma, se elevan al 99 % las reducciones de la base imponible del Impuesto sobre sucesiones y donaciones reguladas en los artículos 9, 10, 11 y 20.2 de la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias siempre que se cumplan los requisitos exigidos en la mencionada ley.

El término «explotación agraria» es el definido en la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1220-1224 -->

###### Artículo 32. Reducciones en la base imponible.

1\. En ningún caso podrá ser aplicable sobre un bien o porción del mismo más de una reducción o beneficio fiscal que haya sido establecido por la normativa estatal o autonómica extremeña en consideración a la naturaleza del bien bonificado. En particular, serán incompatibles entre sí, y cada una de ellas con las análogas establecidas en la legislación estatal, las reducciones previstas en los artículos 25 y 28 de esta ley.

2\. En los supuestos de aplicación de las reducciones contempladas en los artículos 25 y 28 el adquirente no podrá realizar actos de disposición y operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición. En el caso de incumplimiento de este requisito de permanencia se aplicará lo dispuesto en el artículo 69.2.

## Cálculo · ADR 084 §§1 y 3

```catala
# La exclusión de la bonificación del art. 30 se aplica en W8-EX-14.
scope ExtremaduraIsdDonationFarm:
  label farm_relief
  definition farm_reduction_exact equals
    if (spouse_or_descendant or equivalent_spouse) and state_farm_conditions
       and value_preserved and option_valid and payment_valid then
      99% * (Decimal.max of 0.0, (decimal of regional_farm_or_usufruct))
    else 0.0

  exception farm_relief
  definition farm_reduction_exact
  under condition same_portion_claimed or business_option
  consequence equals 0.0

  definition farm_reduction equals $1.00 * farm_reduction_exact
```
