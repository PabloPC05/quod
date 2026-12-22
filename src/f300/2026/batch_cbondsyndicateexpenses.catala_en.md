> Module Batch_cbondsyndicateexpenses

# F300-130

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:4405-4408`

###### Artículo 420. Gastos del sindicato.

Los gastos normales que ocasione el sostenimiento del sindicato correrán a cargo de la sociedad emisora, sin que en ningún caso puedan exceder del dos por ciento de los intereses anuales devengados por las obligaciones emitidas.

```catala-metadata
declaration scope BatchCBondSyndicateExpenses:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchCBondSyndicateExpenses:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.02000000)) else $0
```
