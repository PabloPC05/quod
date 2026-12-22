> Module Batch_fcreditcastillayleonart20bis

# F300-289

`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:718-729`

###### Artículo 20 bis. Bonificación en adquisiciones «inter vivos».

1\. En la cuota del impuesto sobre sucesiones y donaciones derivada de adquisiciones lucrativas «inter vivos», se aplicará una bonificación del 99 por 100 siempre que el adquirente sea cónyuge, descendiente o adoptado, o ascendiente o adoptante del donante.

2\. Será requisito necesario para la aplicación de esta bonificación que la donación se formalice en documento público.

3\. Cuando la donación sea en metálico o en cualquiera de los bienes o derechos contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, la bonificación sólo será aplicable cuando el origen de los fondos donados esté debidamente justificado y se manifieste, en el propio documento público en que se formalice la transmisión, el origen de dichos fondos.

    > <small>Se añade por el art. 2 de la Ley 3/2021, de 3 de mayo. [Ref. BOE-A-2021-9498](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-9498)</small>

#### Sección 3.ª Normas comunes

```catala-metadata
declaration scope BatchFCreditCastillaYLeonArt20Bis:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFCreditCastillaYLeonArt20Bis:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
