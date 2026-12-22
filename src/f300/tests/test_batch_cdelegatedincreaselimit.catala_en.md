> Using Batch_cdelegatedincreaselimit

```catala
#[test]
declaration scope Test_BatchCDelegatedIncreaseLimit_0:
  output result scope Batch_cdelegatedincreaselimit.BatchCDelegatedIncreaseLimit
scope Test_BatchCDelegatedIncreaseLimit_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCDelegatedIncreaseLimit_1:
  output result scope Batch_cdelegatedincreaselimit.BatchCDelegatedIncreaseLimit
scope Test_BatchCDelegatedIncreaseLimit_1:
  definition result.measure equals 19.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCDelegatedIncreaseLimit_2:
  output result scope Batch_cdelegatedincreaselimit.BatchCDelegatedIncreaseLimit
scope Test_BatchCDelegatedIncreaseLimit_2:
  definition result.measure equals 20.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCDelegatedIncreaseLimit_3:
  output result scope Batch_cdelegatedincreaselimit.BatchCDelegatedIncreaseLimit
scope Test_BatchCDelegatedIncreaseLimit_3:
  definition result.measure equals 20.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCDelegatedIncreaseLimit_4:
  output result scope Batch_cdelegatedincreaselimit.BatchCDelegatedIncreaseLimit
scope Test_BatchCDelegatedIncreaseLimit_4:
  definition result.measure equals 20.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
