> Module Batch_freductioncanariasart26ter

# F300-260

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1269-1296`

###### Artículo 26 ter. Reducción por la donación de cantidades en metálico con destino a la adquisición o rehabilitación de la vivienda habitual.

1\. La base imponible correspondiente a la donación de una cantidad en metálico realizada por un ascendiente en favor de sus descendientes o adoptados menores de 35 años en el momento del otorgamiento de la escritura pública a que se refiere la letra e) siguiente, con el límite de 24.040 euros, se reducirá en un 85 por ciento, siempre y cuando concurran las condiciones siguientes:

a) Que la cantidad en metálico donada se destine a la adquisición o rehabilitación de la primera vivienda habitual del donatario.

b) Que la adquisición de la vivienda se realice en un plazo de seis meses a contar desde el devengo del impuesto que grava la donación. Si existiesen sucesivas donaciones para un mismo fin, el plazo comenzará a contarse desde el devengo de la primera donación.

En los casos de construcción o rehabilitación, deben comenzarse las obras en el indicado plazo de 6 meses, sin sufrir interrupción por causa imputable al sujeto pasivo hasta su terminación, la cual debe tener lugar en cualquier caso dentro del plazo de dos años desde el inicio de las obras.

c) Que la vivienda adquirida o rehabilitada permanezca en el patrimonio del donatario como vivienda habitual un plazo de al menos 5 años, a contar desde su adquisición o rehabilitación.

d) Que el importe donado, hasta el límite indicado en el primer párrafo de este apartado, se ha de aplicar íntegramente a la adquisición o rehabilitación de la vivienda habitual del donatario. Si existiesen sucesivas donaciones para el mismo fin, el importe conjunto de éstas se ha de aplicar íntegramente al fin con el límite citado.

e) Que la donación se formalice en escritura pública debiendo constar de forma expresa que el destino de la cantidad en metálico donada tiene como fin la adquisición o rehabilitación por parte del donatario de su vivienda habitual.

El incumplimiento de los requisitos mencionados determinará la improcedencia de la reducción, con ingreso en dicho momento del gravamen que hubiera correspondido y sus correspondientes intereses de demora, comenzando a contarse el plazo de prescripción para determinar la deuda tributaria, a los efectos de la aplicación de la reducción, desde la fecha en que se produzca el incumplimiento de tales requisitos.

2\. A los efectos establecidos en este artículo, se entenderá como vivienda habitual la que se considera como tal a los efectos del Impuesto sobre la Renta de las Personas Físicas, equiparándose a la adquisición de vivienda habitual la construcción de la misma, pero no su ampliación.

3\. El plazo de cinco años al que se refiere el apartado 1.c) anterior se contará en el supuesto de construcción o rehabilitación desde la finalización de las obras.

4\. A los efectos de la presente reducción son de aplicación las equiparaciones establecidas en el apartado 5 del artículo 24 bis del presente texto refundido.

5\. Cuando el donatario acredite un grado de discapacidad igual o superior al 33 por ciento e inferior al 65 por ciento el límite establecido en el apartado 1 del presente artículo será de 25.242 euros y la reducción de la base imponible el 90 por ciento, y de 26.444 euros y el 95 por ciento cuando el donatario acredite una minusvalía igual o superior al 65 por ciento.

    > <small>Se añade por el art. 46 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

```catala-metadata
declaration scope BatchFReductionCanariasArt26Ter:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFReductionCanariasArt26Ter:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.85000000)) else $0
```
