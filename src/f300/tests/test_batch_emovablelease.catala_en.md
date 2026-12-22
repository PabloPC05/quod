> Using Batch_emovablelease

```catala
#[test]
declaration scope Test_BatchEMovableLease_0:
  output result scope Batch_emovablelease.BatchEMovableLease
scope Test_BatchEMovableLease_0:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEMovableLease_1:
  output result scope Batch_emovablelease.BatchEMovableLease
scope Test_BatchEMovableLease_1:
  definition result.measure equals 1
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEMovableLease_2:
  output result scope Batch_emovablelease.BatchEMovableLease
scope Test_BatchEMovableLease_2:
  definition result.measure equals 2
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEMovableLease_3:
  output result scope Batch_emovablelease.BatchEMovableLease
scope Test_BatchEMovableLease_3:
  definition result.measure equals 3
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEMovableLease_4:
  output result scope Batch_emovablelease.BatchEMovableLease
scope Test_BatchEMovableLease_4:
  definition result.measure equals 3
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
