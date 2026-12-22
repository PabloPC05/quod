> Module Batch_fcreditcantabriaart15

# F300-281

`sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:1309-1340`

###### Artículo 15. Bonificación de la cuota en caso de arrendamientos destinados a vivienda.

De acuerdo con lo previsto en el 49.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, y en orden a la aplicación de lo dispuesto en el artículo 58 del texto refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por Real Decreto Legislativo 1/1993, de 24 de septiembre, se crea la siguiente bonificación autonómica de la cuota tributaria:

1\. En los arrendamientos de viviendas que constituyan la vivienda habitual del arrendatario cuando este pertenezca a alguno de los colectivos a que se refieren los apartados 3 y 6 del artículo 9 de la presente norma legal y siempre que la renta anual satisfecha no sea superior a 8.000 euros, se aplicará una bonificación del 99 por 100 sobre la cuota tributaria obtenida aplicando la tarifa del impuesto.

2\. De la misma bonificación se beneficiarán los arrendatarios que pertenezcan a los colectivos señalados en el apartado 3 del artículos 25 de la Ley de Cantabria 2/2014, de 26 de noviembre, de abastecimiento y saneamiento de aguas de la Comunidad Autónoma de Cantabria.

    > <small>Se modifica por el art. 9.3.5 de la Ley 6/2015, de 28 de diciembre. [Ref. BOE-A-2016-478](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-478).</small>

    > <small>Se renumera por el art. 11.3 de la Ley 7/2014, de 26 de diciembre. [Ref. BOE-A-2015-685](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-685).</small>

    > <small>Su anterior numeración era art. 16.</small>

    > <small>Se renumera por el art. 10.2 de la Ley 10/2013, de 27 de diciembre. [Ref. BOE-A-2014-510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-510).</small>

    > <small>Su anterior numeración era art. 14.</small>

    > <small>Se renumera por el art. 7.4 de Ley 5/2011, de 29 de diciembre. [Ref. BOE-A-2012-552](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-552).</small>

    > <small>Su anterior numeración era art. 13.</small>

    > <small>Se renumera por el art. 11.8 de la Ley 11/2010, de 23 de diciembre. [Ref. BOE-A-2011-1651](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-1651).</small>

    > <small>Su anterior numeración era art. 14.</small>

    > <small>Se añade por el art. 10.11 de la Ley 6/2009, de 28 de diciembre. [Ref. BOE-A-2010-931](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-931).</small>

    > <small>Su anterior numeración era art. 11.</small>

### CAPÍTULO V. Juegos de suerte, envite o azar

```catala-metadata
declaration scope BatchFCreditCantabriaArt15:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFCreditCantabriaArt15:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
