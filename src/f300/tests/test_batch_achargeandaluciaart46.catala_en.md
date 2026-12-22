> Using Batch_achargeandaluciaart46

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt46_0:
  output result scope Batch_achargeandaluciaart46.BatchAChargeAndaluciaArt46
scope Test_BatchAChargeAndaluciaArt46_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt46_1:
  output result scope Batch_achargeandaluciaart46.BatchAChargeAndaluciaArt46
scope Test_BatchAChargeAndaluciaArt46_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt46_2:
  output result scope Batch_achargeandaluciaart46.BatchAChargeAndaluciaArt46
scope Test_BatchAChargeAndaluciaArt46_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt46_3:
  output result scope Batch_achargeandaluciaart46.BatchAChargeAndaluciaArt46
scope Test_BatchAChargeAndaluciaArt46_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $1.11
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt46_4:
  output result scope Batch_achargeandaluciaart46.BatchAChargeAndaluciaArt46
scope Test_BatchAChargeAndaluciaArt46_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
