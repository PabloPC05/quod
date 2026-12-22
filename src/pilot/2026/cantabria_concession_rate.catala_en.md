> Module Cantabria_concession_rate

# CantabriaConcessionRate

## CCAA_CANTABRIA (BOCT-c-2008-90028)

###### Artículo 10. Tipos de gravamen aplicables a las concesiones administrativas.

El otorgamiento de concesiones administrativas, así como la constitución o cesión de derechos reales que recaigan sobre las mismas, excepto en el caso de constitución de derechos reales de garantía, y los actos o negocios administrativos equiparados a ellas, tributarán al tipo del 9 por ciento.

## Alcance técnico

Otorgamiento de concesión, constitución y cesión de un derecho real sobre ella y acto administrativo equiparado son alternativas excluyentes. security_right indica garantía en las operaciones sobre derechos. Distinguir el alcance literal de la excepción para constitución y cesión. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope CantabriaConcessionRate:
  input concession_grant content boolean
  input right_creation content boolean
  input right_assignment content boolean
  input security_right content boolean
  input equivalent_act content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope CantabriaConcessionRate:
  definition applicable equals
    (concession_grant)
    or (right_creation and (not security_right))
    or (right_assignment)
    or (equivalent_act)

  definition applicable_rate equals
    if applicable then 0.09 else 0.0
```
