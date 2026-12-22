> Module Batch_acreditandaluciaart48

# F300-032

`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md:1028-1037`

###### Artículo 48. Bonificaciones de la cuota tributaria en la constitución y en el ejercicio de opción de compra en contratos de arrendamiento vinculados a determinadas operaciones de dación en pago.

En el caso de adjudicación de la vivienda habitual en pago de la totalidad de la deuda pendiente del préstamo o crédito garantizados mediante hipoteca de la citada vivienda y siempre que, además, se formalice entre las partes un contrato de arrendamiento con opción de compra de la misma vivienda, los beneficios fiscales serán:

a) La constitución de la opción de compra tendrá una bonificación del 100% de la cuota tributaria por el concepto de transmisiones patrimoniales onerosas.

b) El ejercicio de la opción de compra tendrá una bonificación del 100% de la cuota tributaria por el concepto de transmisiones patrimoniales onerosas.

#### Sección 2.ª Modalidad de actos jurídicos documentados

```catala-metadata
declaration scope BatchACreditAndaluciaArt48:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchACreditAndaluciaArt48:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 1.00000000)) else $0
```
