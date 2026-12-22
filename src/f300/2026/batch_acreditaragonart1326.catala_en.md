> Module Batch_acreditaragonart1326

# F300-041

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1437-1454`

###### Artículo 132-6. Bonificación de la cuota del impuesto a favor del cónyuge, ascendientes y descendientes mayores de 21 años del donante.

Los sujetos pasivos incluidos en el Grupo II de parentesco de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, podrán aplicar una bonificación del 99 por 100 en la cuota tributaria derivada de adquisiciones lucrativas *“inter vivos”* siempre y cuando la base imponible sea igual o inferior a 500.000 euros. A efectos de calcular este límite, se tomará el valor total de las donaciones recibidas por el donatario, incluida aquella en la que se aplique esta bonificación, en los cinco años anteriores.

    > <small>Se modifica por el art. 64.7 de la Ley 17/2023, de 22 de diciembre. [Ref. BOE-A-2024-903](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-903)</small>

    > <small>Se modifica por el art. único.10 de la Ley 10/2018, de 6 de septiembre. [Ref. BOE-A-2018-14114](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-14114)</small>

    > <small>Se modifica por el art. 3.4 de la Ley 10/2015, de 28 de diciembre. [Ref. BOE-A-2016-822](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-822).</small>

    > <small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2016, según establece la disposición final 2.2 de la citada ley.</small>

    > <small>Se modifica el apartado 1 por el art. 3.6 de la Ley 14/2014, de 30 de diciembre. [Ref. BOE-A-2015-950](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-950).</small>

    > <small>Se modifica por el art. 3.2 de la Ley 2/2014, de 23 de enero. [Ref. BOE-A-2014-1510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-1510).</small>

    > <small>Se añade por el art. 12.6 de la Ley 3/2012, de 8 de marzo. [Ref. BOE-A-2012-5203](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-5203).</small>

```catala-metadata
declaration scope BatchACreditAragonArt1326:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchACreditAragonArt1326:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
