> Module Batch_acreditaragonart12110

# F300-036

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:775-792`

###### Artículo 121-10. Bonificaciones de la cuota tributaria en la dación en pago de la vivienda habitual.

En el caso de la adjudicación de la vivienda habitual en pago de la totalidad de la deuda pendiente del préstamo o crédito garantizados mediante hipoteca de la citada vivienda y siempre que, además, se formalice entre las partes un contrato de arrendamiento con opción de compra de la misma vivienda, los beneficios fiscales serán:

a) La dación en pago de la vivienda habitual tendrá una bonificación del 100 por 100 de la cuota tributaria por el concepto de «transmisiones patrimoniales onerosas».

b) La constitución de la opción de compra documentada en los contratos de arrendamiento a que se refiere el apartado anterior tendrá, asimismo, una bonificación del 100 por 100 de la cuota tributaria por el concepto de «transmisiones patrimoniales onerosas».

c) La ejecución de la opción de compra a que se refieren los apartados anteriores tendrá, asimismo, una bonificación del 100 por 100 de la cuota tributaria por el concepto de «transmisiones patrimoniales onerosas.

    > <small>Se modifica por el art. 2.4 de la Ley 14/2014, de 30 de diciembre. [Ref. BOE-A-2015-950](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-950).</small>

    > <small>Se modifica por el art. 2.2 de la Ley 2/2014, de 23 de enero. [Ref. BOE-A-2014-1510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-1510).</small>

    > <small>Se modifica por el art. 2.2 y 3 de la Ley 10/2012, de 27 de diciembre. [Ref. BOE-A-2013-1424](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-1424).</small>

    > <small>Se añade por el art. 11 de la Ley 3/2012, de 8 de marzo. [Ref. BOE-A-2012-5203](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-5203).</small>

```catala-metadata
declaration scope BatchACreditAragonArt12110:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchACreditAragonArt12110:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 1.00000000)) else $0
```
