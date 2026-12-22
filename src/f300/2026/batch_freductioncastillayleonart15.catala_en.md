> Module Batch_freductioncastillayleonart15

# F300-268

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:584-599`

###### Artículo 15. Reducción por indemnizaciones y por adquisiciones de víctimas del terrorismo y de violencia de género.

1\. En las indemnizaciones satisfechas por las administraciones públicas a los herederos de los afectados por el Síndrome Tóxico se aplicará una reducción propia de la Comunidad del 99 por 100 sobre los importes percibidos, con independencia de las otras reducciones que procedieran, teniendo la misma carácter retroactivo.

2\. Asimismo, se aplicará el mismo porcentaje de reducción y con el mismo carácter a las prestaciones públicas extraordinarias por actos de terrorismo percibidas por los herederos.

3\. Esta reducción se aplicará siempre y cuando no corresponda tributar en el Impuesto sobre la Renta de las Personas Físicas por las indemnizaciones percibidas.

4\. Se aplicará una reducción propia de la Comunidad del 99 por ciento en las siguientes adquisiciones “mortis causa”:

Cuando la persona causante sea víctima del terrorismo o víctima de violencia de género.

Cuando el adquirente sea víctima del terrorismo.

    > <small>Se modifica la rúbrica y se añade el apartado 4 por el art. 1.5 de la Ley 7/2017, de 28 de diciembre. [Ref. BOE-A-2018-1754](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1754)</small>

```catala-metadata
declaration scope BatchFReductionCastillaYLeonArt15:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFReductionCastillaYLeonArt15:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
