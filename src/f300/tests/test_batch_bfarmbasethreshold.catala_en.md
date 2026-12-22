> Using Batch_bfarmbasethreshold

```catala
#[test]
declaration scope Test_BatchBFarmBaseThreshold_0:
  output result scope Batch_bfarmbasethreshold.BatchBFarmBaseThreshold
scope Test_BatchBFarmBaseThreshold_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBFarmBaseThreshold_1:
  output result scope Batch_bfarmbasethreshold.BatchBFarmBaseThreshold
scope Test_BatchBFarmBaseThreshold_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchBFarmBaseThreshold_2:
  output result scope Batch_bfarmbasethreshold.BatchBFarmBaseThreshold
scope Test_BatchBFarmBaseThreshold_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.50
```

```catala
#[test]
declaration scope Test_BatchBFarmBaseThreshold_3:
  output result scope Batch_bfarmbasethreshold.BatchBFarmBaseThreshold
scope Test_BatchBFarmBaseThreshold_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $133.33
```

```catala
#[test]
declaration scope Test_BatchBFarmBaseThreshold_4:
  output result scope Batch_bfarmbasethreshold.BatchBFarmBaseThreshold
scope Test_BatchBFarmBaseThreshold_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
