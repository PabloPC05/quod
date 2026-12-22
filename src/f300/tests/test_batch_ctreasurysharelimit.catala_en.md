> Using Batch_ctreasurysharelimit

```catala
#[test]
declaration scope Test_BatchCTreasuryShareLimit_0:
  output result scope Batch_ctreasurysharelimit.BatchCTreasuryShareLimit
scope Test_BatchCTreasuryShareLimit_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCTreasuryShareLimit_1:
  output result scope Batch_ctreasurysharelimit.BatchCTreasuryShareLimit
scope Test_BatchCTreasuryShareLimit_1:
  definition result.measure equals 9.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCTreasuryShareLimit_2:
  output result scope Batch_ctreasurysharelimit.BatchCTreasuryShareLimit
scope Test_BatchCTreasuryShareLimit_2:
  definition result.measure equals 10.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCTreasuryShareLimit_3:
  output result scope Batch_ctreasurysharelimit.BatchCTreasuryShareLimit
scope Test_BatchCTreasuryShareLimit_3:
  definition result.measure equals 10.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCTreasuryShareLimit_4:
  output result scope Batch_ctreasurysharelimit.BatchCTreasuryShareLimit
scope Test_BatchCTreasuryShareLimit_4:
  definition result.measure equals 10.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
