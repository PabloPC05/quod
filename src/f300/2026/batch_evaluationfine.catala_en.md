> Module Batch_evaluationfine

# F300-202

`sources/isd_29_1987/2026/BOE-A-1987-28141.md:819-830`

###### Artículo 40. Régimen sancionador.

1\. Las infracciones tributarias del impuesto regulado en esta ley serán calificadas y sancionadas con arreglo a lo dispuesto en la Ley General Tributaria, sin perjuicio de las especialidades previstas en esta ley.

2\. El incumplimiento de la obligación a que se refiere el apartado 2 del artículo 18 de esta ley se considerará infracción grave y la sanción consistirá en multa pecuniaria fija de 500 euros.

La sanción se graduará incrementando la cuantía resultante en un 100 por ciento si se produce la comisión repetida de infracciones tributarias.

La sanción impuesta de acuerdo con lo previsto en este apartado se reducirá conforme a lo dispuesto en el apartado 3 del artículo 188 de la Ley General Tributaria.

    > <small>Se modifica por la disposición final 4.2 de la Ley 58/2003, de 17 de diciembre. [Ref. BOE-A-2003-23186](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-23186)</small>

```catala-metadata
declaration scope BatchEValuationFine:
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchEValuationFine:
  label clause_result
  definition amount equals
    if conditions_met then ($500.00) else $0
```
