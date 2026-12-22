> Module Fifty_compensatedexcess

# F50-37

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1079-1084`

###### Artículo 14 quinquies. Deducción aplicable a los excesos de adjudicación en adquisiciones por causa de muerte.

Se establece una deducción del 100 % de la cuota correspondiente a los excesos de adjudicación que, por razón de la compensación con otros bienes integrantes del caudal hereditario, se produzcan en adquisiciones inmobiliarias u otros bienes indivisibles por causa de muerte, incluidos los pactos sucesorios, de los sujetos pasivos de los grupos I, II y III, siempre que haya acuerdo de los sujetos pasivos en la partición de los bienes.

    > <small>Se añade por el art. 11 de la Ley 11/2023, de 23 de noviembre. [Ref. BOE-A-2023-24913](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-24913)</small>

```catala-metadata
declaration scope FiftyCompensatedExcess:
  input gross_tax content money
  input inheritance_partition content boolean
  input qualifying_group content boolean
  input indivisible_asset content boolean
  input partition_agreement content boolean
  input compensated_with_estate_assets content boolean
  output relief_amount content money

```

```catala
scope FiftyCompensatedExcess:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (inheritance_partition and qualifying_group and indivisible_asset and partition_agreement and compensated_with_estate_assets)
    then $1.00 * ((decimal of gross_tax) * 1.00000) else $0
```
