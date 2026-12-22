> Module Extremadura_lender_rate

# ExtremaduraLenderRate

## CCAA_EXTREMADURA (BOE-A-2018-8159)

###### Artículo 49. Tipo de gravamen incrementado aplicable a las escrituras públicas que documenten la formalización de préstamos o créditos hipotecarios.

Se aplicará el tipo de gravamen del 2% a las escrituras públicas que documenten la formalización de préstamos o créditos hipotecarios cuando el sujeto pasivo sea el prestamista.

## Alcance técnico

Préstamo o crédito son operaciones alternativas. El documento formaliza la operación. mortgage indica carácter hipotecario y lender_is_taxpayer identifica al prestamista como sujeto pasivo. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope ExtremaduraLenderRate:
  input public_deed content boolean
  input loan content boolean
  input credit content boolean
  input mortgage content boolean
  input lender_is_taxpayer content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope ExtremaduraLenderRate:
  definition applicable equals public_deed and (loan or credit) and mortgage and lender_is_taxpayer
  definition applicable_rate equals if applicable then 0.02 else 0.0
```
