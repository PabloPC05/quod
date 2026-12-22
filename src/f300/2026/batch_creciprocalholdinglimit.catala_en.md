> Module Batch_creciprocalholdinglimit

# F300-104

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:1635-1638`

###### Artículo 151. Participaciones recíprocas.

No podrán establecerse participaciones recíprocas que excedan del diez por ciento de la cifra de capital de las sociedades participadas. La prohibición afectará también a las participaciones circulares constituidas por medio de sociedades filiales.

```catala-metadata
declaration scope BatchCReciprocalHoldingLimit:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCReciprocalHoldingLimit:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure <= 10.0000)
```
