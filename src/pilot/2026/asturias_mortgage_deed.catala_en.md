> Module Asturias_mortgage_deed

# AsturiasMortgageDeed

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 34 bis. Tipo de gravamen aplicable a las escrituras que documenten préstamos con garantía hipotecaria.

Se aplicará el tipo del 1,5 por ciento a las escrituras que documenten préstamos con garantía hipotecaria.

## Alcance técnico

Comprobar el tipo específico de la escritura que documenta la operación descrita por las entradas. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AsturiasMortgageDeed:
  input deed content boolean
  input loan content boolean
  input mortgage_security content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope AsturiasMortgageDeed:
  definition applicable equals deed and loan and mortgage_security
  definition applicable_rate equals if applicable then 0.015 else 0.0
```
