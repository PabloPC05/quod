> Using Batch_freductioncanariasart23

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt23_0:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23
scope Test_BatchFReductionCanariasArt23_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt23_1:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23
scope Test_BatchFReductionCanariasArt23_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt23_2:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23
scope Test_BatchFReductionCanariasArt23_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.21
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt23_3:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23
scope Test_BatchFReductionCanariasArt23_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $107.78
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt23_4:
  output result scope Batch_freductioncanariasart23.BatchFReductionCanariasArt23
scope Test_BatchFReductionCanariasArt23_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
