> Module Batch_freductioncastillayleonart14

# F300-267

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:574-583`

###### Artículo 14. Reducción en las adquisiciones de bienes muebles integrantes del patrimonio cultural.

En los supuestos de adquisiciones de bienes muebles integrantes del patrimonio cultural e inscritos en el Inventario General del Patrimonio Cultural a que se refiere la Ley de Patrimonio Histórico Español, se aplicará una reducción propia de la Comunidad del 99 por 100 del valor de los mismos siempre que sean cedidos para su exposición en las siguientes condiciones:

a) Que la cesión se efectúe a favor de la Administración de la Comunidad de Castilla y León, Corporaciones Locales de la Comunidad, museos de titularidad pública de la Comunidad de Castilla y León u otras instituciones culturales dependientes de los entes públicos territoriales de la Comunidad de Castilla y León.

b) Que el bien se ceda gratuitamente.

c) El período de cesión sea superior a 10 años.

```catala-metadata
declaration scope BatchFReductionCastillaYLeonArt14:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFReductionCastillaYLeonArt14:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
