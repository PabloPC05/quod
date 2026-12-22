> Using Batch_bfarmunemploymentcontribution

```catala
#[test]
declaration scope Test_BatchBFarmUnemploymentContribution_0:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution
scope Test_BatchBFarmUnemploymentContribution_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBFarmUnemploymentContribution_1:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution
scope Test_BatchBFarmUnemploymentContribution_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchBFarmUnemploymentContribution_2:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution
scope Test_BatchBFarmUnemploymentContribution_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.92
```

```catala
#[test]
declaration scope Test_BatchBFarmUnemploymentContribution_3:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution
scope Test_BatchBFarmUnemploymentContribution_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $81.67
```

```catala
#[test]
declaration scope Test_BatchBFarmUnemploymentContribution_4:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution
scope Test_BatchBFarmUnemploymentContribution_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
