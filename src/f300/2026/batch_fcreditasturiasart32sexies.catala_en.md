> Module Batch_fcreditasturiasart32sexies

# F300-274

`sources/ccaa/2026/asturias/BOE-A-2015-945.md:1385-1394`

###### Artículo 32 sexies. Deducción aplicable a las transmisiones de inmuebles para construcción de vivienda protegida.

1\. Se aplicará una deducción del 100 por ciento de la cuota a la transmisión de terrenos y solares y la cesión del derecho de superficie para la construcción de edificios en régimen de vivienda protegida conforme a la normativa estatal y autonómica en la materia.

2\. Para la aplicación de la deducción deberá consignarse en el documento que el contrato se otorga con la finalidad de construir viviendas de protección oficial. La calificación de las viviendas como de protección oficial, o la declaración provisional en el mismo sentido, deberá producirse en el plazo de tres años a partir de la fecha de la celebración del contrato. El plazo será de cuatro años si el objeto del contrato es la transmisión de terrenos.

3\. La deducción se aplicará con carácter provisional y condicionada al cumplimiento que en cada caso exijan las disposiciones vigentes para esta clase de viviendas. En los supuestos de incumplimiento de los requisitos habrá de presentarse la correspondiente autoliquidación complementaria junto con los correspondientes intereses en el plazo de un mes desde la fecha de incumplimiento.

    > <small>Se añade por el art. 39.17 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

```catala-metadata
declaration scope BatchFCreditAsturiasArt32Sexies:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFCreditAsturiasArt32Sexies:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 1.00000000)) else $0
```
