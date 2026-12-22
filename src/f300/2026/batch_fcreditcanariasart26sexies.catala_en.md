> Module Batch_fcreditcanariasart26sexies

# F300-277

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1339-1352`

###### Artículo 26 sexies. Bonificación de la cuota por parentesco.

Los sujetos pasivos incluidos en los grupos I y II de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, aplicarán una bonificación del 99,9 por 100 de la cuota tributaria derivada de las adquisiciones “inter vivos”, siempre que la donación se formalice en documento público. No será necesaria esta formalización cuando se trate de contratos de seguros que deban tributar como donación. Esta bonificación no será aplicable a aquellas adquisiciones “inter vivos” que en los tres años anteriores se hayan beneficiado de la bonificación prevista en este artículo, salvo que, en dicho plazo, se produzca su adquisición “mortis causa”.

    > <small>Se modifica por el art. único.2 del Decreto-ley 5/2023, de 4 de septiembre. [Ref. BOE-A-2023-23402](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-23402)</small>

    > <small>Se modifica por la disposición final 7.8 de la Ley 19/2019, de 30 de diciembre. [Ref. BOE-A-2020-1566](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1566)</small>

    > <small>Se añade por la disposición final 3.3 de la Ley 11/2015, de 29 de diciembre. [Ref. BOE-A-2016-1607](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-1607).</small>

#### Sección III. Disposiciones comunes a las adquisiciones mortis causa y a las adquisiciones lucrativas ínter vivos

    > <small>Se añade por el art. 46 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

```catala-metadata
declaration scope BatchFCreditCanariasArt26Sexies:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFCreditCanariasArt26Sexies:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99900000)) else $0
```
