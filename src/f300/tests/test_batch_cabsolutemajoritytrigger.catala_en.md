> Using Batch_cabsolutemajoritytrigger

```catala
#[test]
declaration scope Test_BatchCAbsoluteMajorityTrigger_0:
  output result scope Batch_cabsolutemajoritytrigger.BatchCAbsoluteMajorityTrigger
scope Test_BatchCAbsoluteMajorityTrigger_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCAbsoluteMajorityTrigger_1:
  output result scope Batch_cabsolutemajoritytrigger.BatchCAbsoluteMajorityTrigger
scope Test_BatchCAbsoluteMajorityTrigger_1:
  definition result.measure equals 49.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCAbsoluteMajorityTrigger_2:
  output result scope Batch_cabsolutemajoritytrigger.BatchCAbsoluteMajorityTrigger
scope Test_BatchCAbsoluteMajorityTrigger_2:
  definition result.measure equals 50.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCAbsoluteMajorityTrigger_3:
  output result scope Batch_cabsolutemajoritytrigger.BatchCAbsoluteMajorityTrigger
scope Test_BatchCAbsoluteMajorityTrigger_3:
  definition result.measure equals 50.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCAbsoluteMajorityTrigger_4:
  output result scope Batch_cabsolutemajoritytrigger.BatchCAbsoluteMajorityTrigger
scope Test_BatchCAbsoluteMajorityTrigger_4:
  definition result.measure equals 50.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
