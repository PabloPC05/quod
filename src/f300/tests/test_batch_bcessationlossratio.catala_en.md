> Using Batch_bcessationlossratio

```catala
#[test]
declaration scope Test_BatchBCessationLossRatio_0:
  output result scope Batch_bcessationlossratio.BatchBCessationLossRatio
scope Test_BatchBCessationLossRatio_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBCessationLossRatio_1:
  output result scope Batch_bcessationlossratio.BatchBCessationLossRatio
scope Test_BatchBCessationLossRatio_1:
  definition result.measure equals 9.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBCessationLossRatio_2:
  output result scope Batch_bcessationlossratio.BatchBCessationLossRatio
scope Test_BatchBCessationLossRatio_2:
  definition result.measure equals 10.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBCessationLossRatio_3:
  output result scope Batch_bcessationlossratio.BatchBCessationLossRatio
scope Test_BatchBCessationLossRatio_3:
  definition result.measure equals 10.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBCessationLossRatio_4:
  output result scope Batch_bcessationlossratio.BatchBCessationLossRatio
scope Test_BatchBCessationLossRatio_4:
  definition result.measure equals 10.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
