> Module Batch_dwithholdersecrecyfine

# F300-169

`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:4284-4293`

###### Artículo 204. Infracción tributaria por incumplir el deber de sigilo exigido a los retenedores y a los obligados a realizar ingresos a cuenta.

1\. Constituye infracción tributaria el incumplimiento del deber de sigilo que el artículo 95 de esta ley exige a retenedores y obligados a realizar ingresos a cuenta.

La infracción prevista en este artículo será grave.

2\. La sanción consistirá en multa pecuniaria fija de 300 euros por cada dato o conjunto de datos referidos a una misma persona o entidad que hubiera sido comunicado indebidamente.

La sanción se graduará incrementando la cuantía anterior en el 100 por ciento si existe comisión repetida de la infracción.

```catala-metadata
declaration scope BatchDWithholderSecrecyFine:
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchDWithholderSecrecyFine:
  label clause_result
  definition amount equals
    if conditions_met then ($300.00) else $0
```
