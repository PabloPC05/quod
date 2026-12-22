> Module Fifty_ruralland

# F50-23

`sources/ccaa/2026/asturias/BOE-A-2015-945.md:1365-1370`

###### Artículo 32 ter. Deducción aplicable a las transmisiones de suelo rústico.

A las transmisiones inter vivos de suelo rústico se les aplicará una deducción del 100 por ciento de la cuota salvo en los supuestos en que sobre el suelo rústico exista una construcción que no esté afecta a una explotación agraria o ganadera en funcionamiento.

    > <small>Se añade por el art. 39.14 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

```catala-metadata
declaration scope FiftyRuralLand:
  input gross_tax content money
  input rural_transfer content boolean
  input unrelated_building content boolean
  output relief_amount content money

```

```catala
scope FiftyRuralLand:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (rural_transfer)
    then $1.00 * ((decimal of gross_tax) * 1.00000) else $0

  exception article_amount
  definition relief_amount under condition unrelated_building
  consequence equals $0
```
