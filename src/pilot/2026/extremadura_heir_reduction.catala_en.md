> Module Extremadura_heir_reduction

# ExtremaduraHeirReduction

## CCAA_EXTREMADURA (BOE-A-2018-8159)

###### Artículo 17. Mejora de la reducción personal en las adquisiciones por causa de muerte para los causahabientes incluidos en los grupos I y II de parentesco.

Los causahabientes incluidos dentro de los grupos I y II del artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, podrán aplicarse una reducción en la base imponible de 500.000 euros.

## Alcance técnico

Elegibilidad e importe nominal de la reducción disponible. kinship_group es el número del grupo legal ya determinado. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope ExtremaduraHeirReduction:
  input successor content boolean
  input kinship_group content integer
  output applicable content boolean
  output reduction content money
```

```catala
scope ExtremaduraHeirReduction:
  definition applicable equals successor and ((kinship_group = 1) or (kinship_group = 2))
  definition reduction equals if applicable then $500000.00 else $0.00
```
