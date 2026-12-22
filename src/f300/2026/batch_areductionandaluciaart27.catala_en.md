> Module Batch_areductionandaluciaart27

# F300-001

`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md:646-655`

###### Artículo 27. Mejora de la reducción estatal de la base imponible por la adquisición «mortis causa» de la vivienda habitual.

1\. El porcentaje de reducción previsto en el artículo 20.2 c) de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones en el supuesto de adquisición *mortis causa* de la vivienda habitual del causante será del 99%.

2\. Esta reducción será de aplicación con los siguientes requisitos:

a) Que los causahabientes sean el cónyuge, ascendientes o descendientes del causante o las personas equiparadas a éstos de acuerdo con lo establecido en el artículo 26, o bien pariente colateral mayor de 65 años que hubiese convivido con el mismo durante los dos años anteriores al fallecimiento.

b) Que la adquisición se mantenga durante los tres años siguientes a la fecha del fallecimiento del causante, salvo que el adquirente falleciera dentro de ese plazo.

```catala-metadata
declaration scope BatchAReductionAndaluciaArt27:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchAReductionAndaluciaArt27:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
