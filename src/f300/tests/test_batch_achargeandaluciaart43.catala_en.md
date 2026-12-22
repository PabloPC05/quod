> Using Batch_achargeandaluciaart43

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt43_0:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43
scope Test_BatchAChargeAndaluciaArt43_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt43_1:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43
scope Test_BatchAChargeAndaluciaArt43_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt43_2:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43
scope Test_BatchAChargeAndaluciaArt43_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.08
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt43_3:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43
scope Test_BatchAChargeAndaluciaArt43_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $6.67
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt43_4:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43
scope Test_BatchAChargeAndaluciaArt43_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
