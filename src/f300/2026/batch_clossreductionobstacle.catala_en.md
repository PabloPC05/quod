> Module Batch_clossreductionobstacle

# F300-127

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:3525-3530`

###### Artículo 322. Presupuesto de la reducción del capital social.

1\. En las sociedades de responsabilidad limitada no se podrá reducir el capital por pérdidas en tanto la sociedad cuente con cualquier clase de reservas.

2\. En las sociedades anónimas no se podrá reducir el capital por pérdidas en tanto la sociedad cuente con cualquier clase de reservas voluntarias o cuando la reserva legal, una vez efectuada la reducción, exceda del diez por ciento del capital.

```catala-metadata
declaration scope BatchCLossReductionObstacle:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCLossReductionObstacle:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure > 10.0000)
```
