> Using Batch_drepeatedoffencefinethreshold

```catala
#[test]
declaration scope Test_BatchDRepeatedOffenceFineThreshold_0:
  output result scope Batch_drepeatedoffencefinethreshold.BatchDRepeatedOffenceFineThreshold
scope Test_BatchDRepeatedOffenceFineThreshold_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDRepeatedOffenceFineThreshold_1:
  output result scope Batch_drepeatedoffencefinethreshold.BatchDRepeatedOffenceFineThreshold
scope Test_BatchDRepeatedOffenceFineThreshold_1:
  definition result.measure equals $29999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDRepeatedOffenceFineThreshold_2:
  output result scope Batch_drepeatedoffencefinethreshold.BatchDRepeatedOffenceFineThreshold
scope Test_BatchDRepeatedOffenceFineThreshold_2:
  definition result.measure equals $30000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDRepeatedOffenceFineThreshold_3:
  output result scope Batch_drepeatedoffencefinethreshold.BatchDRepeatedOffenceFineThreshold
scope Test_BatchDRepeatedOffenceFineThreshold_3:
  definition result.measure equals $30000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDRepeatedOffenceFineThreshold_4:
  output result scope Batch_drepeatedoffencefinethreshold.BatchDRepeatedOffenceFineThreshold
scope Test_BatchDRepeatedOffenceFineThreshold_4:
  definition result.measure equals $30000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
