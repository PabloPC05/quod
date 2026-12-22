> Module Batch_fcreditcastillalamanchaart27

# F300-288

`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:1106-1113`

###### Artículo 27. Bonificaciones de la cuota tributaria en la constitución y ejecución de opción de compra en contratos de arrendamiento vinculados a determinadas operaciones de dación en pago.

En el caso de la adjudicación de la vivienda habitual en pago de la totalidad de la deuda pendiente del préstamo o crédito garantizados mediante hipoteca de la citada vivienda y siempre que, además, se formalice entre las partes un contrato de arrendamiento con opción de compra de la misma vivienda, los beneficios fiscales serán:

a) La constitución de la opción de compra documentada en los contratos de arrendamiento a que se refiere el apartado anterior tendrá una bonificación del 100 por ciento de la cuota tributaria por el concepto de transmisiones patrimoniales onerosas.

b) La ejecución de la opción de compra a que se refieren los apartados anteriores tendrá una bonificación del 100 por ciento de la cuota tributaria por el concepto de transmisiones patrimoniales onerosas.

```catala-metadata
declaration scope BatchFCreditCastillaLaManchaArt27:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFCreditCastillaLaManchaArt27:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 1.00000000)) else $0
```
