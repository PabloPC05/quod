> Module Aragon_minor_child_reduction

# AragonMinorChildReduction

## CCAA_ARAGON (BOA-d-2005-90006)

###### Artículo 131-1. Reducción en la adquisición «mortis causa» por hijos del causante menores de edad.

Con el carácter de reducción propia de la Comunidad Autónoma de Aragón, se aplicará en el Impuesto sobre Sucesiones y Donaciones una reducción de la base imponible del 100 por 100 del valor de ésta a las adquisiciones hereditarias que correspondan a los hijos del causante menores de edad. El importe de esta reducción no podrá exceder de 3.000.000 euros.

## Alcance técnico

La minoría de edad y filiación se acreditan externamente. Calcular la reducción propia aplicando el límite del artículo a la base imponible no negativa. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AragonMinorChildReduction:
  input inheritance content boolean
  input child_of_deceased content boolean
  input minor content boolean
  input taxable_base content money
  output applicable content boolean
  output reduction content money
```

```catala
scope AragonMinorChildReduction:
  definition applicable equals inheritance and child_of_deceased and minor
  definition reduction equals if applicable then (if taxable_base > $0.00 then (if taxable_base < $3000000.00 then taxable_base else $3000000.00) else $0.00) else $0.00
```
