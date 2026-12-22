> Module Batch_areductionaragonart1318

# F300-015

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1219-1242`

###### Artículo 131-8. Reducción por la adquisición mortis causa de la vivienda habitual de la persona fallecida.

La reducción prevista en la letra c) del apartado 2 del artículo 20 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones por la adquisición *mortis causa* de la vivienda habitual de la persona fallecida se aplicará, con el carácter de mejora, en el ámbito de la Comunidad Autónoma de Aragón, con las siguientes condiciones:

a) El porcentaje será del 100 por 100 sobre el valor de la vivienda.

b) El límite establecido en el párrafo tercero del citado artículo 20.2.c) se eleva a 200.000 euros.

c) La reducción está condicionada al mantenimiento de la vivienda habitual adquirida durante los cinco años siguientes al fallecimiento del causante, salvo que el adquirente falleciese dentro de ese plazo.

    > <small>Se modifica por el art. único.6 de la Ley 10/2018, de 6 de septiembre. [Ref. BOE-A-2018-14114](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-14114)</small>

    > <small>Se modifica por el art. 3.2 de la Ley 10/2015, de 28 de diciembre. [Ref. BOE-A-2016-822](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-822).</small>

    > <small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2016, según establece la disposición final 2.2 de la citada ley.</small>

    > <small>Se modifica el apartado 1 por el art. 3.3 de la Ley 14/2014, de 30 de diciembre. [Ref. BOE-A-2015-950](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-950).</small>

    > <small>Se modifica por el art. 3.1 de la Ley 2/2014, de 23 de enero. [Ref. BOE-A-2014-1510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-1510).</small>

    > <small>Se modifican los apartados 1 y 2 por el art. 3.4 de la Ley 10/2012, de 27 de diciembre. [Ref. BOE-A-2013-1424](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-1424).</small>

    > <small>Se añade por el art. 12.4 de la Ley 3/2012, de 8 de marzo. [Ref. BOE-A-2012-5203](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-5203).</small>

```catala-metadata
declaration scope BatchAReductionAragonArt1318:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchAReductionAragonArt1318:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 1.00000000)) else $0
```
