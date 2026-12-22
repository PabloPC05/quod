> Module Batch_erevaluationfine

# F300-239

`sources/lis_27_2014/2026/BOE-A-2014-12328.md:3630-3641`

###### Artículo 122. Revalorizaciones contables voluntarias.

1\. Los contribuyentes que hubieran realizado revalorizaciones contables cuyo importe no se hubiera incluido en la base imponible deberán mencionar en la memoria el importe de aquéllas, los elementos afectados y el período o períodos impositivos en que se practicaron.

Las citadas menciones deberán realizarse en todas y cada una de las memorias correspondientes a los ejercicios en que los elementos revalorizados se hallen en el patrimonio del contribuyente.

2\. Constituirá infracción tributaria grave el incumplimiento de la obligación establecida en el apartado anterior.

Dicha infracción se sancionará, por una sola vez, con una multa pecuniaria proporcional del 5 por ciento del importe de la revalorización, cuyo pago no determinará que el citado importe se incorpore, a efectos fiscales, al valor del elemento patrimonial objeto de la revalorización.

La sanción impuesta de acuerdo con lo previsto en este apartado se reducirá conforme a lo dispuesto en el apartado 3 del artículo 188 de la Ley 58/2003, de 17 de diciembre, General Tributaria.

```catala-metadata
declaration scope BatchERevaluationFine:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchERevaluationFine:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.05000000)) else $0
```
