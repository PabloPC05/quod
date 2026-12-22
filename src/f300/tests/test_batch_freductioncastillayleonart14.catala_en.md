> Using Batch_freductioncastillayleonart14

```catala
#[test]
declaration scope Test_BatchFReductionCastillaYLeonArt14_0:
  output result scope Batch_freductioncastillayleonart14.BatchFReductionCastillaYLeonArt14
scope Test_BatchFReductionCastillaYLeonArt14_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaYLeonArt14_1:
  output result scope Batch_freductioncastillayleonart14.BatchFReductionCastillaYLeonArt14
scope Test_BatchFReductionCastillaYLeonArt14_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaYLeonArt14_2:
  output result scope Batch_freductioncastillayleonart14.BatchFReductionCastillaYLeonArt14
scope Test_BatchFReductionCastillaYLeonArt14_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.24
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaYLeonArt14_3:
  output result scope Batch_freductioncastillayleonart14.BatchFReductionCastillaYLeonArt14
scope Test_BatchFReductionCastillaYLeonArt14_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $110.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCastillaYLeonArt14_4:
  output result scope Batch_freductioncastillayleonart14.BatchFReductionCastillaYLeonArt14
scope Test_BatchFReductionCastillaYLeonArt14_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
