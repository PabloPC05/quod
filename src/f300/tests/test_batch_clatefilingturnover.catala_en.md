> Using Batch_clatefilingturnover

```catala
#[test]
declaration scope Test_BatchCLateFilingTurnover_0:
  output result scope Batch_clatefilingturnover.BatchCLateFilingTurnover
scope Test_BatchCLateFilingTurnover_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCLateFilingTurnover_1:
  output result scope Batch_clatefilingturnover.BatchCLateFilingTurnover
scope Test_BatchCLateFilingTurnover_1:
  definition result.measure equals $5999999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCLateFilingTurnover_2:
  output result scope Batch_clatefilingturnover.BatchCLateFilingTurnover
scope Test_BatchCLateFilingTurnover_2:
  definition result.measure equals $6000000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCLateFilingTurnover_3:
  output result scope Batch_clatefilingturnover.BatchCLateFilingTurnover
scope Test_BatchCLateFilingTurnover_3:
  definition result.measure equals $6000000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCLateFilingTurnover_4:
  output result scope Batch_clatefilingturnover.BatchCLateFilingTurnover
scope Test_BatchCLateFilingTurnover_4:
  definition result.measure equals $6000000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
