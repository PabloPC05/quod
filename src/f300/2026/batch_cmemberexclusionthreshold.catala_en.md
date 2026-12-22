> Module Batch_cmemberexclusionthreshold

# F300-129

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:3773-3782`

###### Artículo 352. Procedimiento de exclusión.

1\. La exclusión requerirá acuerdo de la junta general. En el acta de la reunión o en anejo se hará constar la identidad de los socios que hayan votado a favor del acuerdo.

2\. Salvo en el caso de condena del socio administrador a indemnizar a la sociedad, la exclusión de un socio con participación igual o superior al veinticinco por ciento en el capital social requerirá, además del acuerdo de la junta general, resolución judicial firme, siempre que el socio no se conforme con la exclusión acordada.

3\. Cualquier socio que hubiera votado a favor del acuerdo estará legitimado para ejercitar la acción de exclusión en nombre de la sociedad cuando ésta no lo hubiera hecho en el plazo de un mes a contar desde la fecha de adopción del acuerdo de exclusión.

### CAPÍTULO III. Normas comunes a la separación y la exclusión de socios

```catala-metadata
declaration scope BatchCMemberExclusionThreshold:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCMemberExclusionThreshold:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure >= 25.0000)
```
