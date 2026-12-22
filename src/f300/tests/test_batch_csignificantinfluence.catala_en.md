> Using Batch_csignificantinfluence

```catala
#[test]
declaration scope Test_BatchCSignificantInfluence_0:
  output result scope Batch_csignificantinfluence.BatchCSignificantInfluence
scope Test_BatchCSignificantInfluence_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCSignificantInfluence_1:
  output result scope Batch_csignificantinfluence.BatchCSignificantInfluence
scope Test_BatchCSignificantInfluence_1:
  definition result.measure equals 9.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCSignificantInfluence_2:
  output result scope Batch_csignificantinfluence.BatchCSignificantInfluence
scope Test_BatchCSignificantInfluence_2:
  definition result.measure equals 10.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCSignificantInfluence_3:
  output result scope Batch_csignificantinfluence.BatchCSignificantInfluence
scope Test_BatchCSignificantInfluence_3:
  definition result.measure equals 10.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCSignificantInfluence_4:
  output result scope Batch_csignificantinfluence.BatchCSignificantInfluence
scope Test_BatchCSignificantInfluence_4:
  definition result.measure equals 10.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
