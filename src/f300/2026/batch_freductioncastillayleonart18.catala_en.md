> Module Batch_freductioncastillayleonart18

# F300-271

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:668-671`

###### Artículo 18. Reducción por las donaciones realizadas al patrimonio especialmente protegido de contribuyentes con discapacidad.

En la donación realizada al patrimonio protegido de las personas con discapacidad, constituido al amparo de la Ley 41/2003, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la normativa tributaria con esta finalidad, respecto de la parte de aquellos bienes y derechos sujetos a este impuesto, se aplicará una reducción del 100 por 100 del valor de los mismos, con el límite de 60.000 euros.

```catala-metadata
declaration scope BatchFReductionCastillaYLeonArt18:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFReductionCastillaYLeonArt18:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 1.00000000)) else $0
```
