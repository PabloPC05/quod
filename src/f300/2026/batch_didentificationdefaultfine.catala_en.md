> Module Batch_didentificationdefaultfine

# F300-167

`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:4178-4199`

###### Artículo 202. Infracción tributaria por incumplir las obligaciones relativas a la utilización y a la solicitud del número de identificación fiscal o de otros números o códigos.

1\. Constituye infracción tributaria el incumplimiento de las obligaciones relativas a la utilización del número de identificación fiscal y de otros números o códigos establecidos por la normativa tributaria o aduanera.

La infracción prevista en este apartado será leve, salvo que constituya infracción grave de acuerdo con lo dispuesto en el apartado siguiente.

La sanción consistirá en multa pecuniaria fija de 150 euros.

2\. La infracción prevista en el apartado 1 será grave cuando se trate del incumplimiento de los deberes que específicamente incumben a las entidades de crédito en relación con la utilización del número de identificación fiscal en las cuentas u operaciones o en el libramiento o abono de los cheques al portador.

La sanción consistirá en multa pecuniaria proporcional del cinco por ciento de las cantidades indebidamente abonadas o cargadas, o del importe de la operación o depósito que debería haberse cancelado, con un mínimo de 1.000 euros.

El incumplimiento de los deberes relativos a la utilización del número de identificación fiscal en el libramiento o abono de los cheques al portador será sancionado con multa pecuniaria proporcional del cinco por ciento del valor facial del efecto, con un mínimo de 1.000 euros.

3\. También constituye infracción tributaria comunicar datos falsos o falseados en las solicitudes de número de identificación fiscal provisional o definitivo.

La infracción prevista en este apartado será muy grave.

La sanción consistirá en multa pecuniaria fija de 30.000 euros.

    > <small>Se modifica por el art. 5.15 de la Ley 36/2006, de 29 de noviembre. [Ref. BOE-A-2006-20843](https://www.boe.es/buscar/doc.php?id=BOE-A-2006-20843)</small>

```catala-metadata
declaration scope BatchDIdentificationDefaultFine:
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchDIdentificationDefaultFine:
  label clause_result
  definition amount equals
    if conditions_met then ($150.00) else $0
```
