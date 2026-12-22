> Using Batch_bfarmincomeshare

```catala
#[test]
declaration scope Test_BatchBFarmIncomeShare_0:
  output result scope Batch_bfarmincomeshare.BatchBFarmIncomeShare
scope Test_BatchBFarmIncomeShare_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBFarmIncomeShare_1:
  output result scope Batch_bfarmincomeshare.BatchBFarmIncomeShare
scope Test_BatchBFarmIncomeShare_1:
  definition result.measure equals 49.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBFarmIncomeShare_2:
  output result scope Batch_bfarmincomeshare.BatchBFarmIncomeShare
scope Test_BatchBFarmIncomeShare_2:
  definition result.measure equals 50.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBFarmIncomeShare_3:
  output result scope Batch_bfarmincomeshare.BatchBFarmIncomeShare
scope Test_BatchBFarmIncomeShare_3:
  definition result.measure equals 50.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBFarmIncomeShare_4:
  output result scope Batch_bfarmincomeshare.BatchBFarmIncomeShare
scope Test_BatchBFarmIncomeShare_4:
  definition result.measure equals 50.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
