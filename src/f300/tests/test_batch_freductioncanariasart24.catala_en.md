> Using Batch_freductioncanariasart24

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt24_0:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24
scope Test_BatchFReductionCanariasArt24_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt24_1:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24
scope Test_BatchFReductionCanariasArt24_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt24_2:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24
scope Test_BatchFReductionCanariasArt24_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.63
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt24_3:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24
scope Test_BatchFReductionCanariasArt24_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $55.56
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt24_4:
  output result scope Batch_freductioncanariasart24.BatchFReductionCanariasArt24
scope Test_BatchFReductionCanariasArt24_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
