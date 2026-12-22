> Using Batch_cgrouptransactionthreshold

```catala
#[test]
declaration scope Test_BatchCGroupTransactionThreshold_0:
  output result scope Batch_cgrouptransactionthreshold.BatchCGroupTransactionThreshold
scope Test_BatchCGroupTransactionThreshold_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCGroupTransactionThreshold_1:
  output result scope Batch_cgrouptransactionthreshold.BatchCGroupTransactionThreshold
scope Test_BatchCGroupTransactionThreshold_1:
  definition result.measure equals 9.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCGroupTransactionThreshold_2:
  output result scope Batch_cgrouptransactionthreshold.BatchCGroupTransactionThreshold
scope Test_BatchCGroupTransactionThreshold_2:
  definition result.measure equals 10.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCGroupTransactionThreshold_3:
  output result scope Batch_cgrouptransactionthreshold.BatchCGroupTransactionThreshold
scope Test_BatchCGroupTransactionThreshold_3:
  definition result.measure equals 10.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCGroupTransactionThreshold_4:
  output result scope Batch_cgrouptransactionthreshold.BatchCGroupTransactionThreshold
scope Test_BatchCGroupTransactionThreshold_4:
  definition result.measure equals 10.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
