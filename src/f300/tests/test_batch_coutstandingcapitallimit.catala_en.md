> Using Batch_coutstandingcapitallimit

```catala
#[test]
declaration scope Test_BatchCOutstandingCapitalLimit_0:
  output result scope Batch_coutstandingcapitallimit.BatchCOutstandingCapitalLimit
scope Test_BatchCOutstandingCapitalLimit_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCOutstandingCapitalLimit_1:
  output result scope Batch_coutstandingcapitallimit.BatchCOutstandingCapitalLimit
scope Test_BatchCOutstandingCapitalLimit_1:
  definition result.measure equals 2.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCOutstandingCapitalLimit_2:
  output result scope Batch_coutstandingcapitallimit.BatchCOutstandingCapitalLimit
scope Test_BatchCOutstandingCapitalLimit_2:
  definition result.measure equals 3.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCOutstandingCapitalLimit_3:
  output result scope Batch_coutstandingcapitallimit.BatchCOutstandingCapitalLimit
scope Test_BatchCOutstandingCapitalLimit_3:
  definition result.measure equals 3.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCOutstandingCapitalLimit_4:
  output result scope Batch_coutstandingcapitallimit.BatchCOutstandingCapitalLimit
scope Test_BatchCOutstandingCapitalLimit_4:
  definition result.measure equals 3.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
