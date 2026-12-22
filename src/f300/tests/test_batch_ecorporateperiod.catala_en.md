> Using Batch_ecorporateperiod

```catala
#[test]
declaration scope Test_BatchECorporatePeriod_0:
  output result scope Batch_ecorporateperiod.BatchECorporatePeriod
scope Test_BatchECorporatePeriod_0:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchECorporatePeriod_1:
  output result scope Batch_ecorporateperiod.BatchECorporatePeriod
scope Test_BatchECorporatePeriod_1:
  definition result.measure equals 11
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchECorporatePeriod_2:
  output result scope Batch_ecorporateperiod.BatchECorporatePeriod
scope Test_BatchECorporatePeriod_2:
  definition result.measure equals 12
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchECorporatePeriod_3:
  output result scope Batch_ecorporateperiod.BatchECorporatePeriod
scope Test_BatchECorporatePeriod_3:
  definition result.measure equals 13
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchECorporatePeriod_4:
  output result scope Batch_ecorporateperiod.BatchECorporatePeriod
scope Test_BatchECorporatePeriod_4:
  definition result.measure equals 13
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
