> Using Batch_cexecutivecoolingperiod

```catala
#[test]
declaration scope Test_BatchCExecutiveCoolingPeriod_0:
  output result scope Batch_cexecutivecoolingperiod.BatchCExecutiveCoolingPeriod
scope Test_BatchCExecutiveCoolingPeriod_0:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCExecutiveCoolingPeriod_1:
  output result scope Batch_cexecutivecoolingperiod.BatchCExecutiveCoolingPeriod
scope Test_BatchCExecutiveCoolingPeriod_1:
  definition result.measure equals 4
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCExecutiveCoolingPeriod_2:
  output result scope Batch_cexecutivecoolingperiod.BatchCExecutiveCoolingPeriod
scope Test_BatchCExecutiveCoolingPeriod_2:
  definition result.measure equals 5
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCExecutiveCoolingPeriod_3:
  output result scope Batch_cexecutivecoolingperiod.BatchCExecutiveCoolingPeriod
scope Test_BatchCExecutiveCoolingPeriod_3:
  definition result.measure equals 6
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCExecutiveCoolingPeriod_4:
  output result scope Batch_cexecutivecoolingperiod.BatchCExecutiveCoolingPeriod
scope Test_BatchCExecutiveCoolingPeriod_4:
  definition result.measure equals 6
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
