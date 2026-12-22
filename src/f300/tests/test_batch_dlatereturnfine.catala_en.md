> Using Batch_dlatereturnfine

```catala
#[test]
declaration scope Test_BatchDLateReturnFine_0:
  output result scope Batch_dlatereturnfine.BatchDLateReturnFine
scope Test_BatchDLateReturnFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $200.00
```

```catala
#[test]
declaration scope Test_BatchDLateReturnFine_1:
  output result scope Batch_dlatereturnfine.BatchDLateReturnFine
scope Test_BatchDLateReturnFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
