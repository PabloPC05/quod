> Using Batch_achargeandaluciaart49

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt49_0:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49
scope Test_BatchAChargeAndaluciaArt49_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt49_1:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49
scope Test_BatchAChargeAndaluciaArt49_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt49_2:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49
scope Test_BatchAChargeAndaluciaArt49_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.02
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt49_3:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49
scope Test_BatchAChargeAndaluciaArt49_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $1.33
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt49_4:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49
scope Test_BatchAChargeAndaluciaArt49_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
