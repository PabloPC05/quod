> Module Asturias_priority_farm_rate

# AsturiasPriorityFarmRate

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 30. Tipo de gravamen aplicable a las transmisiones onerosas de determinadas explotaciones agrarias.

Se fija el tipo de gravamen del 3 por ciento en aquellas transmisiones onerosas de una explotación agraria prioritaria familiar o asociativa situada en el Principado de Asturias, por la parte de la base imponible no sujeta a reducción de conformidad con lo dispuesto en la Ley 19/1995, de 4 de julio, de modernización de las explotaciones agrarias, siempre y cuando se cumplan los requisitos formales exigidos en la mencionada ley.

## Alcance técnico

Clasificar el tipo para la parte de la base imponible no sujeta a reducción según la Ley 19/1995. prioridad, carácter familiar o asociativo, ubicación y requisitos formales acreditados. No calcular reducción ni cuota. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AsturiasPriorityFarmRate:
  input onerous_transfer content boolean
  input priority_holding content boolean
  input family_holding content boolean
  input associative_holding content boolean
  input in_asturias content boolean
  input formal_requirements content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope AsturiasPriorityFarmRate:
  definition applicable equals
    onerous_transfer
    and priority_holding
    and (family_holding or associative_holding)
    and in_asturias
    and formal_requirements

  definition applicable_rate equals
    if applicable then 0.03 else 0.0
```
