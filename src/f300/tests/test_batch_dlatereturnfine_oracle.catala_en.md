> Using Batch_dlatereturnfine

```catala
#[test]
declaration scope Oracle_BatchDLateReturnFine_1:
  output result scope Batch_dlatereturnfine.BatchDLateReturnFine

scope Oracle_BatchDLateReturnFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $200.00

#[test]
declaration scope Oracle_BatchDLateReturnFine_2:
  output result scope Batch_dlatereturnfine.BatchDLateReturnFine

scope Oracle_BatchDLateReturnFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
