> Using Batch_bpartialretirementminimum

```catala
#[test]
declaration scope Test_BatchBPartialRetirementMinimum_0:
  output result scope Batch_bpartialretirementminimum.BatchBPartialRetirementMinimum
scope Test_BatchBPartialRetirementMinimum_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBPartialRetirementMinimum_1:
  output result scope Batch_bpartialretirementminimum.BatchBPartialRetirementMinimum
scope Test_BatchBPartialRetirementMinimum_1:
  definition result.measure equals 24.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBPartialRetirementMinimum_2:
  output result scope Batch_bpartialretirementminimum.BatchBPartialRetirementMinimum
scope Test_BatchBPartialRetirementMinimum_2:
  definition result.measure equals 25.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBPartialRetirementMinimum_3:
  output result scope Batch_bpartialretirementminimum.BatchBPartialRetirementMinimum
scope Test_BatchBPartialRetirementMinimum_3:
  definition result.measure equals 25.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBPartialRetirementMinimum_4:
  output result scope Batch_bpartialretirementminimum.BatchBPartialRetirementMinimum
scope Test_BatchBPartialRetirementMinimum_4:
  definition result.measure equals 25.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
