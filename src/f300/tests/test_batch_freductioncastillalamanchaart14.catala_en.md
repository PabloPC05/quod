> Using Batch_freductioncastillalamanchaart14

```catala
#[test]
declaration scope Test_BatchFReductionCastillaLaManchaArt14_0:
  output result scope Batch_freductioncastillalamanchaart14.BatchFReductionCastillaLaManchaArt14
scope Test_BatchFReductionCastillaLaManchaArt14_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaLaManchaArt14_1:
  output result scope Batch_freductioncastillalamanchaart14.BatchFReductionCastillaLaManchaArt14
scope Test_BatchFReductionCastillaLaManchaArt14_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaLaManchaArt14_2:
  output result scope Batch_freductioncastillalamanchaart14.BatchFReductionCastillaLaManchaArt14
scope Test_BatchFReductionCastillaLaManchaArt14_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.05
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaLaManchaArt14_3:
  output result scope Batch_freductioncastillalamanchaart14.BatchFReductionCastillaLaManchaArt14
scope Test_BatchFReductionCastillaLaManchaArt14_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $4.44
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaLaManchaArt14_4:
  output result scope Batch_freductioncastillalamanchaart14.BatchFReductionCastillaLaManchaArt14
scope Test_BatchFReductionCastillaLaManchaArt14_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
