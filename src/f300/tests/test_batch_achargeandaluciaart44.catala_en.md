> Using Batch_achargeandaluciaart44

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt44_0:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44
scope Test_BatchAChargeAndaluciaArt44_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt44_1:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44
scope Test_BatchAChargeAndaluciaArt44_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt44_2:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44
scope Test_BatchAChargeAndaluciaArt44_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.03
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt44_3:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44
scope Test_BatchAChargeAndaluciaArt44_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $2.22
```

```catala
#[test]
declaration scope Test_BatchAChargeAndaluciaArt44_4:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44
scope Test_BatchAChargeAndaluciaArt44_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
