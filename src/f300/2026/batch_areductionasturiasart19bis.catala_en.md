> Module Batch_areductionasturiasart19bis

# F300-027

`sources/ccaa/2026/asturias/BOE-A-2015-945.md:1027-1050`

###### Artículo 19 bis. Reducción de la base imponible por la adquisición inter vivos de explotaciones agrarias y de elementos afectos a las mismas.

1\. Cuando en la base imponible de una adquisición *inter vivos* esté incluido el valor de explotaciones agrarias o de elementos afectos a explotaciones agrarias situadas en el Principado de Asturias, así como de los derechos de usufructo sobre las mismas, para obtener la base liquidable se aplicará en la base imponible una reducción propia del 99 por ciento del mencionado valor, siempre que concurran las siguientes circunstancias:

a) Que, tratándose de explotaciones agrarias, en la fecha de devengo del impuesto el donante tenga la condición de agricultor profesional.

b) Que, en el supuesto de elementos afectos a explotaciones agrarias, en la fecha de devengo del impuesto las personas adquirentes o sus cónyuges tengan la condición de agricultores profesionales y sean titulares de una explotación agraria a la cual estén afectos los elementos que se transmiten.

c) Que el domicilio fiscal de la explotación radique en el territorio del Principado de Asturias y la explotación agraria viniese realizando, efectivamente, actividades agrarias durante un período superior a los dos años anteriores a la fecha de devengo del impuesto.

d) Que la adquisición corresponda al cónyuge, descendientes o adoptados, ascendientes o adoptantes y colaterales, por consanguinidad, hasta el tercer grado del donante.

e) Que el adquirente mantenga en su patrimonio la adquisición durante los cinco años siguientes a la fecha de devengo del impuesto, salvo que fallezca dentro de este plazo. El adquirente no podrá realizar durante el citado plazo actos de disposición ni operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

f) Que se mantenga el domicilio fiscal de la explotación en el territorio del Principado de Asturias durante los cinco años siguientes a la donación.

2\. A los efectos de la presente reducción, los términos de “explotación agraria” y “agricultor profesional” son los definidos en la Ley de Modernización de las Explotaciones Agrarias.

3\. En caso de incumplimiento de los requisitos anteriores, el adquirente beneficiario de esta reducción deberá comunicar tal circunstancia a la oficina liquidadora competente, dentro del plazo de treinta días hábiles desde la fecha en que se produzca el incumplimiento, y pagar la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los correspondientes intereses de demora.

    > <small>Se añade por el art. único.8 de la Ley 7/2017, de 30 de junio. [Ref. BOE-A-2017-9804](https://www.boe.es/buscar/doc.php?id=BOE-A-2017-9804)</small>

    > <small>Esta incorporación tiene efectos desde 1 de enero de 2018, según determina la disposición final única.2 de la citada ley.</small>

```catala-metadata
declaration scope BatchAReductionAsturiasArt19Bis:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchAReductionAsturiasArt19Bis:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
