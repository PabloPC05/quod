> Using Batch_freductioncanariasart21

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt21_0:
  output result scope Batch_freductioncanariasart21.BatchFReductionCanariasArt21
scope Test_BatchFReductionCanariasArt21_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt21_1:
  output result scope Batch_freductioncanariasart21.BatchFReductionCanariasArt21
scope Test_BatchFReductionCanariasArt21_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt21_2:
  output result scope Batch_freductioncanariasart21.BatchFReductionCanariasArt21
scope Test_BatchFReductionCanariasArt21_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.25
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt21_3:
  output result scope Batch_freductioncanariasart21.BatchFReductionCanariasArt21
scope Test_BatchFReductionCanariasArt21_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $111.11
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt21_4:
  output result scope Batch_freductioncanariasart21.BatchFReductionCanariasArt21
scope Test_BatchFReductionCanariasArt21_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
