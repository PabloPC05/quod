> Module Fifty_uncompensatedexcess

# F50-48

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1757-1762`

###### Artículo 45 quater. Reducción por excesos de adjudicación en adquisiciones por causa de muerte.

Se establece una reducción del 100 % de la parte de la base imponible correspondiente a los excesos de adjudicación en adquisiciones inmobiliarias u otros bienes indivisibles por causa de muerte, incluidos los pactos sucesorios, de los sujetos pasivos de los grupos I, II y III, siempre que haya acuerdo de los sujetos pasivos en la partición de estos bienes y no sea posible que el exceso de adjudicación imputable al sujeto pasivo se compense con otros bienes del mismo caudal hereditario.

    > <small>Se añade por el art. 20 de la Ley 11/2023, de 23 de noviembre. [Ref. BOE-A-2023-24913](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-24913)</small>

```catala-metadata
declaration scope FiftyUncompensatedExcess:
  input qualifying_value content money
  input inheritance_partition content boolean
  input qualifying_group content boolean
  input indivisible_asset content boolean
  input partition_agreement content boolean
  input compensation_impossible content boolean
  output reduction_amount content money

```

```catala
scope FiftyUncompensatedExcess:
  label article_amount
  definition reduction_amount equals
    if (qualifying_value > $0) and (inheritance_partition and qualifying_group and indivisible_asset and partition_agreement and compensation_impossible)
    then $1.00 * ((decimal of qualifying_value) * 1.00000) else $0
```
