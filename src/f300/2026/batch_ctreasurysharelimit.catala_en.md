> Module Batch_ctreasurysharelimit

# F300-137

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:5117-5122`

###### Artículo 509. Límite máximo de la autocartera.

Salvo en los supuestos de libre adquisición de las propias acciones, en las sociedades cotizadas el valor nominal de las acciones propias adquiridas directa o indirectamente por la sociedad, sumándose al de las que ya posean la sociedad adquirente y sus filiales y, en su caso, la sociedad dominante y sus filiales, no podrá ser superior al diez por ciento del capital suscrito.

### CAPÍTULO V. Obligaciones

```catala-metadata
declaration scope BatchCTreasuryShareLimit:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCTreasuryShareLimit:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure <= 10.0000)
```
