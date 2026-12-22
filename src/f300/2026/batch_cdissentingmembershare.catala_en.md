> Module Batch_cdissentingmembershare

# F300-103

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:907-912`

###### Artículo 74. Legitimación para el ejercicio de la acción de responsabilidad.

1\. La acción de responsabilidad deberá ser ejercitada por los administradores o por los liquidadores de la sociedad. Para el ejercicio de la acción no será preciso el previo acuerdo de la sociedad.

2\. La acción de responsabilidad podrá ser ejercitada, además, por cualquier socio que hubiera votado en contra del acuerdo siempre que represente, al menos, el cinco por ciento de la cifra del capital social y por cualquier acreedor en caso de insolvencia de la sociedad.

```catala-metadata
declaration scope BatchCDissentingMemberShare:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCDissentingMemberShare:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 5.0000)
```
