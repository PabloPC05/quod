> Module Batch_areductionaragonart1312

# F300-009

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1051-1058`

###### Artículo 131-2. Reducción en la adquisición mortis causa por personas con discapacidad.

Con el carácter de reducción propia de la Comunidad Autónoma de Aragón, se aplicará en el Impuesto sobre Sucesiones y Donaciones una reducción de la base imponible del 100 por 100 del valor de esta a las adquisiciones hereditarias que correspondan a personas con un grado de discapacidad igual o superior al 65 por 100, de conformidad con el Real Decreto 1971/1999, de 23 de diciembre, de procedimiento para el reconocimiento, declaración y calificación del grado de discapacidad, o en la normativa aplicable en esta materia vigente en cada momento.

    > <small>Se modifica por el art. 3.1 de la Ley 10/2015, de 28 de diciembre. [Ref. BOE-A-2016-822](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-822).</small>

    > <small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2016, según establece la disposición final 2.2 de la citada ley.</small>

```catala-metadata
declaration scope BatchAReductionAragonArt1312:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchAReductionAragonArt1312:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 1.00000000)) else $0
```
