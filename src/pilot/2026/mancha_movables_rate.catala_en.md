> Module Mancha_movables_rate

# ManchaMovablesRate

## CCAA_CASTILLA_LA_MANCHA (BOE-A-2014-1368)

###### Artículo 20. Tipo de gravamen en la transmisión de bienes muebles y semovientes.

El tipo impositivo aplicable en la transmisión onerosa de bienes muebles y semovientes, así como en la constitución y cesión de derechos reales que recaigan sobre los mismos, excepto los derechos reales de garantía, será el 6 por ciento.

## Alcance técnico

movable bienes muebles y livestock semovientes. Operaciones alternativas de transmisión onerosa o constitución o cesión de derechos reales sobre esos bienes. security_right solo para derechos. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope ManchaMovablesRate:
  input movable content boolean
  input livestock content boolean
  input onerous_transfer content boolean
  input right_creation content boolean
  input right_assignment content boolean
  input security_right content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope ManchaMovablesRate:
  definition applicable equals
    (movable or livestock) and
    (onerous_transfer or
      ((right_creation or right_assignment) and not security_right))

  definition applicable_rate equals
    if applicable then 0.06 else 0.0
```
