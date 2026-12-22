> Module Batch_freductioncastillayleonart16

# F300-269

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:600-609`

###### Artículo 16. Reducción en la adquisición de explotaciones agrarias.

Cuando en la base imponible de la adquisición esté incluido el valor de una explotación agraria situada en el territorio de Castilla y León, o de derechos de usufructo sobre la misma, se aplicará una reducción propia de la Comunidad del 99 por 100 del mencionado valor, siempre que concurran las siguientes circunstancias:

a) Que el causante, en la fecha de fallecimiento, tuviera la condición de agricultor profesional.

b) Que la adquisición corresponda al cónyuge, descendientes o adoptados, ascendientes o adoptantes y colaterales, por consanguinidad, hasta el tercer grado de la persona fallecida.

c) Que el adquirente mantenga en su patrimonio la explotación durante los cinco años siguientes al fallecimiento del causante, salvo que falleciese el adquirente dentro de este plazo.

```catala-metadata
declaration scope BatchFReductionCastillaYLeonArt16:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFReductionCastillaYLeonArt16:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
