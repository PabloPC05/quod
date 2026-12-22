> Module Fifty_priorityfarm

# F50-03

`sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:1147-1166`

###### Artículo 12. Tipo impositivo aplicable a las transmisiones onerosas de determinadas explotaciones agrarias a las que sea aplicable el régimen de incentivos fiscales previsto en la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias.

Las transmisiones onerosas de una explotación agraria prioritaria familiar, individual, asociativa o asociativa cooperativa especialmente protegida en su integridad tributarán, por la parte de la base imponible no sujeta a reducción, de conformidad con lo dispuesto en la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias, al tipo reducido del 4%.

    > <small>Se renumera por el art. 11.3 de la Ley 7/2014, de 26 de diciembre. [Ref. BOE-A-2015-685](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-685).</small>

    > <small>Su anterior numeración era art. 13.</small>

    > <small>Se renumera por el art. 10.2 de la Ley 10/2013, de 27 de diciembre. [Ref. BOE-A-2014-510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-510).</small>

    > <small>Su anterior numeración era art. 11</small>

    > <small>Se modifica por el art. 7.5 de la Ley 5/2011, de 29 de diciembre. [Ref. BOE-A-2012-552](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-552).</small>

    > <small>Se renumera por el art. 11.6 de la Ley 11/2010, de 23 de diciembre. [Ref. BOE-A-2011-1651](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-1651).</small>

    > <small>Su anterior numeración era art. 11.</small>

    > <small>Se modifica por el art. 10.7 de la Ley 6/2009, de 28 de diciembre. [Ref. BOE-A-2010-931](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-931).</small>

```catala-metadata
declaration scope FiftyPriorityFarm:
  input taxable_base content money
  input whole_priority_farm_transfer content boolean
  output tax_amount content money

```

```catala
scope FiftyPriorityFarm:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (whole_priority_farm_transfer)
    then $1.00 * ((decimal of taxable_base) * 0.04000) else $0
```
