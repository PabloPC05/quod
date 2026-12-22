> Module Batch_creciprocalreservetrigger

# F300-105

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:1651-1654`

###### Artículo 153. Reserva de participaciones recíprocas.

En el patrimonio neto de la sociedad obligada a la reducción se establecerá una reserva equivalente al importe de las participaciones recíprocas que excedan del diez por ciento del capital computadas en el activo.

```catala-metadata
declaration scope BatchCReciprocalReserveTrigger:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCReciprocalReserveTrigger:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure > 10.0000)
```
