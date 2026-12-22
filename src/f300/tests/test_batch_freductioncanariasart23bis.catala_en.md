> Using Batch_freductioncanariasart23bis

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt23Bis_0:
  output result scope Batch_freductioncanariasart23bis.BatchFReductionCanariasArt23Bis
scope Test_BatchFReductionCanariasArt23Bis_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt23Bis_1:
  output result scope Batch_freductioncanariasart23bis.BatchFReductionCanariasArt23Bis
scope Test_BatchFReductionCanariasArt23Bis_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt23Bis_2:
  output result scope Batch_freductioncanariasart23bis.BatchFReductionCanariasArt23Bis
scope Test_BatchFReductionCanariasArt23Bis_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.21
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt23Bis_3:
  output result scope Batch_freductioncanariasart23bis.BatchFReductionCanariasArt23Bis
scope Test_BatchFReductionCanariasArt23Bis_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $107.78
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt23Bis_4:
  output result scope Batch_freductioncanariasart23bis.BatchFReductionCanariasArt23Bis
scope Test_BatchFReductionCanariasArt23Bis_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
