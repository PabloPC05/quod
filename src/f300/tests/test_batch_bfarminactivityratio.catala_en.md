> Using Batch_bfarminactivityratio

```catala
#[test]
declaration scope Test_BatchBFarmInactivityRatio_0:
  output result scope Batch_bfarminactivityratio.BatchBFarmInactivityRatio
scope Test_BatchBFarmInactivityRatio_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBFarmInactivityRatio_1:
  output result scope Batch_bfarminactivityratio.BatchBFarmInactivityRatio
scope Test_BatchBFarmInactivityRatio_1:
  definition result.measure equals 76.6600
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBFarmInactivityRatio_2:
  output result scope Batch_bfarminactivityratio.BatchBFarmInactivityRatio
scope Test_BatchBFarmInactivityRatio_2:
  definition result.measure equals 76.6700
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBFarmInactivityRatio_3:
  output result scope Batch_bfarminactivityratio.BatchBFarmInactivityRatio
scope Test_BatchBFarmInactivityRatio_3:
  definition result.measure equals 76.6800
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBFarmInactivityRatio_4:
  output result scope Batch_bfarminactivityratio.BatchBFarmInactivityRatio
scope Test_BatchBFarmInactivityRatio_4:
  definition result.measure equals 76.6800
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
