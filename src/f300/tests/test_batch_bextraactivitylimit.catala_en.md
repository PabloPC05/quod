> Using Batch_bextraactivitylimit

```catala
#[test]
declaration scope Test_BatchBExtraActivityLimit_0:
  output result scope Batch_bextraactivitylimit.BatchBExtraActivityLimit
scope Test_BatchBExtraActivityLimit_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBExtraActivityLimit_1:
  output result scope Batch_bextraactivitylimit.BatchBExtraActivityLimit
scope Test_BatchBExtraActivityLimit_1:
  definition result.measure equals 29.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBExtraActivityLimit_2:
  output result scope Batch_bextraactivitylimit.BatchBExtraActivityLimit
scope Test_BatchBExtraActivityLimit_2:
  definition result.measure equals 30.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBExtraActivityLimit_3:
  output result scope Batch_bextraactivitylimit.BatchBExtraActivityLimit
scope Test_BatchBExtraActivityLimit_3:
  definition result.measure equals 30.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBExtraActivityLimit_4:
  output result scope Batch_bextraactivitylimit.BatchBExtraActivityLimit
scope Test_BatchBExtraActivityLimit_4:
  definition result.measure equals 30.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
