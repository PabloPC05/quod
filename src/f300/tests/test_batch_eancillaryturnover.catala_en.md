> Using Batch_eancillaryturnover

```catala
#[test]
declaration scope Test_BatchEAncillaryTurnover_0:
  output result scope Batch_eancillaryturnover.BatchEAncillaryTurnover
scope Test_BatchEAncillaryTurnover_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEAncillaryTurnover_1:
  output result scope Batch_eancillaryturnover.BatchEAncillaryTurnover
scope Test_BatchEAncillaryTurnover_1:
  definition result.measure equals 19.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEAncillaryTurnover_2:
  output result scope Batch_eancillaryturnover.BatchEAncillaryTurnover
scope Test_BatchEAncillaryTurnover_2:
  definition result.measure equals 20.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEAncillaryTurnover_3:
  output result scope Batch_eancillaryturnover.BatchEAncillaryTurnover
scope Test_BatchEAncillaryTurnover_3:
  definition result.measure equals 20.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEAncillaryTurnover_4:
  output result scope Batch_eancillaryturnover.BatchEAncillaryTurnover
scope Test_BatchEAncillaryTurnover_4:
  definition result.measure equals 20.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
