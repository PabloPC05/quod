> Module Fifty_nationalheritageinheritance

# F50-45

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1451-1456`

###### Artículo 30. Reducción por adquisición de bienes integrantes del patrimonio histórico español o del patrimonio histórico o cultural de otras comunidades autónomas.

Cuando en la base imponible correspondiente a una adquisición por causa de muerte del cónyuge o de los descendientes del causante se incluyan bienes comprendidos en los apartados uno, dos o tres del artículo 4 de la Ley del impuesto sobre el patrimonio, como integrantes del patrimonio histórico español o del patrimonio histórico o cultural de otras comunidades autónomas, se aplicará sobre estos bienes una reducción del 95 % de su valor, con los mismos requisitos de permanencia que señala el artículo 27 de este texto refundido.

    > <small>Se modifica por el art. 17 de la Ley 11/2023, de 23 de noviembre. [Ref. BOE-A-2023-24913](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-24913)</small>

```catala-metadata
declaration scope FiftyNationalHeritageInheritance:
  input qualifying_value content money
  input spouse_or_descendant content boolean
  input qualifying_heritage content boolean
  input retention_met content boolean
  output reduction_amount content money

```

```catala
scope FiftyNationalHeritageInheritance:
  label article_amount
  definition reduction_amount equals
    if (qualifying_value > $0) and (spouse_or_descendant and qualifying_heritage and retention_met)
    then $1.00 * ((decimal of qualifying_value) * 0.95000) else $0
```
