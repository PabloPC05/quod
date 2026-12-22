> Using Batch_bpartialunemploymentmaximum

```catala
#[test]
declaration scope Test_BatchBPartialUnemploymentMaximum_0:
  output result scope Batch_bpartialunemploymentmaximum.BatchBPartialUnemploymentMaximum
scope Test_BatchBPartialUnemploymentMaximum_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBPartialUnemploymentMaximum_1:
  output result scope Batch_bpartialunemploymentmaximum.BatchBPartialUnemploymentMaximum
scope Test_BatchBPartialUnemploymentMaximum_1:
  definition result.measure equals 69.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBPartialUnemploymentMaximum_2:
  output result scope Batch_bpartialunemploymentmaximum.BatchBPartialUnemploymentMaximum
scope Test_BatchBPartialUnemploymentMaximum_2:
  definition result.measure equals 70.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBPartialUnemploymentMaximum_3:
  output result scope Batch_bpartialunemploymentmaximum.BatchBPartialUnemploymentMaximum
scope Test_BatchBPartialUnemploymentMaximum_3:
  definition result.measure equals 70.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBPartialUnemploymentMaximum_4:
  output result scope Batch_bpartialunemploymentmaximum.BatchBPartialUnemploymentMaximum
scope Test_BatchBPartialUnemploymentMaximum_4:
  definition result.measure equals 70.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
