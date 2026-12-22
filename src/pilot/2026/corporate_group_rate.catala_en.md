> Module Corporate_group_rate

# CorporateGroupRate

## LIS_27_2014 (BOE-A-2014-12328)

###### Artículo 69. Tipo de gravamen del grupo fiscal.

El tipo de gravamen del grupo fiscal será el correspondiente a la entidad representante del mismo.

No obstante, en el caso de un grupo de consolidación fiscal en el que se integre, al menos, una entidad de crédito, en los términos establecidos en el apartado 5 del artículo 58 de esta Ley, el tipo de gravamen será del 30 por ciento.

## Alcance técnico

representative_rate es el tipo de la entidad representante. includes_credit_entity indica que el grupo incorpora al menos una entidad de crédito en los términos del art. 58.5. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno.

```catala-metadata
declaration scope CorporateGroupRate:
  input representative_rate content decimal
  input includes_credit_entity content boolean
  output applicable_rate content decimal
```

```catala
scope CorporateGroupRate:
  definition applicable_rate equals
    if includes_credit_entity then 0.30
    else representative_rate
```
