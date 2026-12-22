> Using Batch_bchildcarehoursreduction

```catala
#[test]
declaration scope Test_BatchBChildCareHoursReduction_0:
  output result scope Batch_bchildcarehoursreduction.BatchBChildCareHoursReduction
scope Test_BatchBChildCareHoursReduction_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBChildCareHoursReduction_1:
  output result scope Batch_bchildcarehoursreduction.BatchBChildCareHoursReduction
scope Test_BatchBChildCareHoursReduction_1:
  definition result.measure equals 49.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBChildCareHoursReduction_2:
  output result scope Batch_bchildcarehoursreduction.BatchBChildCareHoursReduction
scope Test_BatchBChildCareHoursReduction_2:
  definition result.measure equals 50.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBChildCareHoursReduction_3:
  output result scope Batch_bchildcarehoursreduction.BatchBChildCareHoursReduction
scope Test_BatchBChildCareHoursReduction_3:
  definition result.measure equals 50.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBChildCareHoursReduction_4:
  output result scope Batch_bchildcarehoursreduction.BatchBChildCareHoursReduction
scope Test_BatchBChildCareHoursReduction_4:
  definition result.measure equals 50.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
