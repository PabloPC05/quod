> Using Batch_freductioncastillalamanchaart16

```catala
#[test]
declaration scope Test_BatchFReductionCastillaLaManchaArt16_0:
  output result scope Batch_freductioncastillalamanchaart16.BatchFReductionCastillaLaManchaArt16
scope Test_BatchFReductionCastillaLaManchaArt16_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaLaManchaArt16_1:
  output result scope Batch_freductioncastillalamanchaart16.BatchFReductionCastillaLaManchaArt16
scope Test_BatchFReductionCastillaLaManchaArt16_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaLaManchaArt16_2:
  output result scope Batch_freductioncastillalamanchaart16.BatchFReductionCastillaLaManchaArt16
scope Test_BatchFReductionCastillaLaManchaArt16_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.05
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaLaManchaArt16_3:
  output result scope Batch_freductioncastillalamanchaart16.BatchFReductionCastillaLaManchaArt16
scope Test_BatchFReductionCastillaLaManchaArt16_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $4.44
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaLaManchaArt16_4:
  output result scope Batch_freductioncastillalamanchaart16.BatchFReductionCastillaLaManchaArt16
scope Test_BatchFReductionCastillaLaManchaArt16_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
