> Using Batch_dbankingrequestminimum

```catala
#[test]
declaration scope Test_BatchDBankingRequestMinimum_0:
  output result scope Batch_dbankingrequestminimum.BatchDBankingRequestMinimum
scope Test_BatchDBankingRequestMinimum_0:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDBankingRequestMinimum_1:
  output result scope Batch_dbankingrequestminimum.BatchDBankingRequestMinimum
scope Test_BatchDBankingRequestMinimum_1:
  definition result.measure equals 14
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDBankingRequestMinimum_2:
  output result scope Batch_dbankingrequestminimum.BatchDBankingRequestMinimum
scope Test_BatchDBankingRequestMinimum_2:
  definition result.measure equals 15
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDBankingRequestMinimum_3:
  output result scope Batch_dbankingrequestminimum.BatchDBankingRequestMinimum
scope Test_BatchDBankingRequestMinimum_3:
  definition result.measure equals 16
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDBankingRequestMinimum_4:
  output result scope Batch_dbankingrequestminimum.BatchDBankingRequestMinimum
scope Test_BatchDBankingRequestMinimum_4:
  definition result.measure equals 16
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
