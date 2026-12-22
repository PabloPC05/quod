> Using Batch_ecancelledholding

```catala
#[test]
declaration scope Test_BatchECancelledHolding_0:
  output result scope Batch_ecancelledholding.BatchECancelledHolding
scope Test_BatchECancelledHolding_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchECancelledHolding_1:
  output result scope Batch_ecancelledholding.BatchECancelledHolding
scope Test_BatchECancelledHolding_1:
  definition result.measure equals 4.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchECancelledHolding_2:
  output result scope Batch_ecancelledholding.BatchECancelledHolding
scope Test_BatchECancelledHolding_2:
  definition result.measure equals 5.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchECancelledHolding_3:
  output result scope Batch_ecancelledholding.BatchECancelledHolding
scope Test_BatchECancelledHolding_3:
  definition result.measure equals 5.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchECancelledHolding_4:
  output result scope Batch_ecancelledholding.BatchECancelledHolding
scope Test_BatchECancelledHolding_4:
  definition result.measure equals 5.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
