> Using Batch_bearlyretirementdisability

```catala
#[test]
declaration scope Test_BatchBEarlyRetirementDisability_0:
  output result scope Batch_bearlyretirementdisability.BatchBEarlyRetirementDisability
scope Test_BatchBEarlyRetirementDisability_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBEarlyRetirementDisability_1:
  output result scope Batch_bearlyretirementdisability.BatchBEarlyRetirementDisability
scope Test_BatchBEarlyRetirementDisability_1:
  definition result.measure equals 64.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBEarlyRetirementDisability_2:
  output result scope Batch_bearlyretirementdisability.BatchBEarlyRetirementDisability
scope Test_BatchBEarlyRetirementDisability_2:
  definition result.measure equals 65.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBEarlyRetirementDisability_3:
  output result scope Batch_bearlyretirementdisability.BatchBEarlyRetirementDisability
scope Test_BatchBEarlyRetirementDisability_3:
  definition result.measure equals 65.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBEarlyRetirementDisability_4:
  output result scope Batch_bearlyretirementdisability.BatchBEarlyRetirementDisability
scope Test_BatchBEarlyRetirementDisability_4:
  definition result.measure equals 65.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
