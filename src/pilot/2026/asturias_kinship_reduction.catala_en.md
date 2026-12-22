> Module Asturias_kinship_reduction

# AsturiasKinshipReduction

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 17. Mejora de la reducción de la base imponible para contribuyentes de los grupos I y II de parentesco.

La reducción aplicable a los grupos I y II de parentesco prevista en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, será de 300.000 euros.

## Alcance técnico

Importe nominal de la reducción por parentesco del artículo 20.2.a para adquisiciones mortis causa. Grupos ya determinados. No aplicar el importe a una base. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AsturiasKinshipReduction:
  input group_one content boolean
  input group_two content boolean
  output applicable content boolean
  output reduction_amount content money
```

```catala
scope AsturiasKinshipReduction:
  definition applicable equals group_one or group_two
  definition reduction_amount equals if applicable then $300000.00 else $0.00
```
