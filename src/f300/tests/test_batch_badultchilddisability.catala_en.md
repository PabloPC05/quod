> Using Batch_badultchilddisability

```catala
#[test]
declaration scope Test_BatchBAdultChildDisability_0:
  output result scope Batch_badultchilddisability.BatchBAdultChildDisability
scope Test_BatchBAdultChildDisability_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBAdultChildDisability_1:
  output result scope Batch_badultchilddisability.BatchBAdultChildDisability
scope Test_BatchBAdultChildDisability_1:
  definition result.measure equals 32.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBAdultChildDisability_2:
  output result scope Batch_badultchilddisability.BatchBAdultChildDisability
scope Test_BatchBAdultChildDisability_2:
  definition result.measure equals 33.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBAdultChildDisability_3:
  output result scope Batch_badultchilddisability.BatchBAdultChildDisability
scope Test_BatchBAdultChildDisability_3:
  definition result.measure equals 33.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBAdultChildDisability_4:
  output result scope Batch_badultchilddisability.BatchBAdultChildDisability
scope Test_BatchBAdultChildDisability_4:
  definition result.measure equals 33.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
