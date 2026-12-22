> Module Batch_freductioncanariasart22ter

# F300-254

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1065-1082`

###### Artículo 22 ter. Reducción por la adquisición de la vivienda habitual del causante.

1\. En los casos en los que en la base imponible de una adquisición mortis causa que corresponda a los cónyuges de la persona fallecida o a sus descendientes o adoptados, estuviese incluido el valor de la vivienda habitual del causante, se podrá aplicar a la base imponible una reducción del 99 por ciento del valor de tal vivienda, con un límite de 200.000 euros por el valor conjunto de la vivienda, que debe prorratearse entre los sujetos pasivos en proporción a su participación.

Podrán aplicar la citada reducción los parientes colaterales del causante que sean mayores de sesenta y cinco años de edad y hayan convivido con el mismo como mínimo los dos años anteriores a su fallecimiento.

2\. A efectos de la aplicación de la reducción establecida en el presente artículo, tiene la consideración de vivienda habitual la vivienda que cumple los requisitos y se ajusta a la definición establecidos en la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas, sin perjuicio de que puedan considerarse como vivienda habitual, conjuntamente con esta vivienda, un trastero y una plaza de aparcamiento, pese a no haber sido adquiridos simultáneamente en unidad de acto, si están ubicados en el mismo edificio o complejo urbanístico y si en la fecha de la muerte del causante se hallaban a su disposición, sin haberse cedido a terceros.

3\. Si el causante ha tenido su último domicilio en un centro residencial o socio-sanitario, la reducción regulada en el presente artículo se podrá aplicar sobre aquella vivienda en la que efectivamente hubiera tenido su residencia habitual el causante inmediatamente antes de su cambio de domicilio al citado centro.

4\. Para la aplicación de la reducción establecida en el presente artículo, la vivienda habitual ha de estar radicada en Canarias.

La aplicación de esta reducción queda condicionada al mantenimiento de la vivienda en el patrimonio del adquirente durante los cinco años siguientes al fallecimiento del causante, salvo que el adquirente falleciera en este plazo.

5\. La reducción establecida en el presente artículo es compatible con la que en su caso proceda por razón de parentesco, discapacidad, edad y seguros de vida, así como por la adquisición de una empresa individual, de un negocio profesional o de participaciones en entidades.

    > <small>Se añade por el art. 46 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

```catala-metadata
declaration scope BatchFReductionCanariasArt22Ter:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFReductionCanariasArt22Ter:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
