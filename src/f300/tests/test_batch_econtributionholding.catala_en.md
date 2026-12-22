> Using Batch_econtributionholding

```catala
#[test]
declaration scope Test_BatchEContributionHolding_0:
  output result scope Batch_econtributionholding.BatchEContributionHolding
scope Test_BatchEContributionHolding_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEContributionHolding_1:
  output result scope Batch_econtributionholding.BatchEContributionHolding
scope Test_BatchEContributionHolding_1:
  definition result.measure equals 4.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEContributionHolding_2:
  output result scope Batch_econtributionholding.BatchEContributionHolding
scope Test_BatchEContributionHolding_2:
  definition result.measure equals 5.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEContributionHolding_3:
  output result scope Batch_econtributionholding.BatchEContributionHolding
scope Test_BatchEContributionHolding_3:
  definition result.measure equals 5.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEContributionHolding_4:
  output result scope Batch_econtributionholding.BatchEContributionHolding
scope Test_BatchEContributionHolding_4:
  definition result.measure equals 5.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
