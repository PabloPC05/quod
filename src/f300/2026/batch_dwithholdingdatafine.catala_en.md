> Module Batch_dwithholdingdatafine

# F300-170

`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:4294-4309`

###### Artículo 205. Infracción tributaria por incumplir la obligación de comunicar correctamente datos al pagador de rentas sometidas a retención o ingreso a cuenta.

1\. Constituye infracción tributaria no comunicar datos o comunicar datos falsos, incompletos o inexactos al pagador de rentas sometidas a retención o ingreso a cuenta, cuando se deriven de ello retenciones o ingresos a cuenta inferiores a los procedentes.

2\. La infracción será leve cuando el obligado tributario tenga obligación de presentar autoliquidación que incluya las rentas sujetas a retención o ingreso a cuenta.

La base de la sanción será la diferencia entre la retención o ingreso a cuenta procedente y la efectivamente practicada durante el período de aplicación de los datos falsos, incompletos o inexactos.

La sanción consistirá en multa pecuniaria proporcional del 35 por ciento.

3\. La infracción será muy grave cuando el obligado tributario no tenga obligación de presentar autoliquidación que incluya las rentas sujetas a retención o ingreso a cuenta.

La base de la sanción será la diferencia entre la retención o ingreso a cuenta procedente y la efectivamente practicada durante el período de aplicación de los datos falsos, incompletos o inexactos.

La sanción consistirá en multa pecuniaria proporcional del 150 por ciento.

```catala-metadata
declaration scope BatchDWithholdingDataFine:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchDWithholdingDataFine:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.35000000)) else $0
```
