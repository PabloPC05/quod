> Using Batch_bcarerelativedisability

```catala
#[test]
declaration scope Test_BatchBCareRelativeDisability_0:
  output result scope Batch_bcarerelativedisability.BatchBCareRelativeDisability
scope Test_BatchBCareRelativeDisability_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBCareRelativeDisability_1:
  output result scope Batch_bcarerelativedisability.BatchBCareRelativeDisability
scope Test_BatchBCareRelativeDisability_1:
  definition result.measure equals 32.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBCareRelativeDisability_2:
  output result scope Batch_bcarerelativedisability.BatchBCareRelativeDisability
scope Test_BatchBCareRelativeDisability_2:
  definition result.measure equals 33.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBCareRelativeDisability_3:
  output result scope Batch_bcarerelativedisability.BatchBCareRelativeDisability
scope Test_BatchBCareRelativeDisability_3:
  definition result.measure equals 33.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBCareRelativeDisability_4:
  output result scope Batch_bcarerelativedisability.BatchBCareRelativeDisability
scope Test_BatchBCareRelativeDisability_4:
  definition result.measure equals 33.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
