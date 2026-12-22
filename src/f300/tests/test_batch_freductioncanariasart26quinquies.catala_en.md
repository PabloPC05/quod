> Using Batch_freductioncanariasart26quinquies

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt26Quinquies_0:
  output result scope Batch_freductioncanariasart26quinquies.BatchFReductionCanariasArt26Quinquies
scope Test_BatchFReductionCanariasArt26Quinquies_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt26Quinquies_1:
  output result scope Batch_freductioncanariasart26quinquies.BatchFReductionCanariasArt26Quinquies
scope Test_BatchFReductionCanariasArt26Quinquies_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt26Quinquies_2:
  output result scope Batch_freductioncanariasart26quinquies.BatchFReductionCanariasArt26Quinquies
scope Test_BatchFReductionCanariasArt26Quinquies_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.19
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt26Quinquies_3:
  output result scope Batch_freductioncanariasart26quinquies.BatchFReductionCanariasArt26Quinquies
scope Test_BatchFReductionCanariasArt26Quinquies_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $105.55
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt26Quinquies_4:
  output result scope Batch_freductioncanariasart26quinquies.BatchFReductionCanariasArt26Quinquies
scope Test_BatchFReductionCanariasArt26Quinquies_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
