> Using Batch_bclientincomeshare

```catala
#[test]
declaration scope Test_BatchBClientIncomeShare_0:
  output result scope Batch_bclientincomeshare.BatchBClientIncomeShare
scope Test_BatchBClientIncomeShare_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBClientIncomeShare_1:
  output result scope Batch_bclientincomeshare.BatchBClientIncomeShare
scope Test_BatchBClientIncomeShare_1:
  definition result.measure equals 74.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBClientIncomeShare_2:
  output result scope Batch_bclientincomeshare.BatchBClientIncomeShare
scope Test_BatchBClientIncomeShare_2:
  definition result.measure equals 75.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBClientIncomeShare_3:
  output result scope Batch_bclientincomeshare.BatchBClientIncomeShare
scope Test_BatchBClientIncomeShare_3:
  definition result.measure equals 75.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBClientIncomeShare_4:
  output result scope Batch_bclientincomeshare.BatchBClientIncomeShare
scope Test_BatchBClientIncomeShare_4:
  definition result.measure equals 75.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
