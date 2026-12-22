> Module Fifty_farmgift

# F50-43

`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1162-1167`

###### Artículo 28. Mejora de la reducción en las donaciones de explotaciones agrarias.

En las donaciones a los descendientes y cónyuge de una explotación agraria situada en el territorio de Extremadura o de derechos de usufructo sobre la misma, se elevan al 99 % las reducciones de la base imponible del Impuesto sobre sucesiones y donaciones reguladas en los artículos 9, 10, 11 y 20.2 de la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias siempre que se cumplan los requisitos exigidos en la mencionada ley.

El término «explotación agraria» es el definido en la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias.

```catala-metadata
declaration scope FiftyFarmGift:
  input qualifying_value content money
  input qualifying_relative content boolean
  input local_farm_or_usufruct content boolean
  input national_requirements content boolean
  output reduction_amount content money

```

```catala
scope FiftyFarmGift:
  label article_amount
  definition reduction_amount equals
    if (qualifying_value > $0) and (qualifying_relative and local_farm_or_usufruct and national_requirements)
    then $1.00 * ((decimal of qualifying_value) * 0.99000) else $0
```
