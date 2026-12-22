> Using Batch_eminingdepletion

```catala
#[test]
declaration scope Test_BatchEMiningDepletion_0:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion
scope Test_BatchEMiningDepletion_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchEMiningDepletion_1:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion
scope Test_BatchEMiningDepletion_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchEMiningDepletion_2:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion
scope Test_BatchEMiningDepletion_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.38
```

```catala
#[test]
declaration scope Test_BatchEMiningDepletion_3:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion
scope Test_BatchEMiningDepletion_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $33.33
```

```catala
#[test]
declaration scope Test_BatchEMiningDepletion_4:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion
scope Test_BatchEMiningDepletion_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
