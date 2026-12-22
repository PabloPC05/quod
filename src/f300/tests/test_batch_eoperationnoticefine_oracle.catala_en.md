> Using Batch_eoperationnoticefine

```catala
#[test]
declaration scope Oracle_BatchEOperationNoticeFine_1:
  output result scope Batch_eoperationnoticefine.BatchEOperationNoticeFine

scope Oracle_BatchEOperationNoticeFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $10000.00

#[test]
declaration scope Oracle_BatchEOperationNoticeFine_2:
  output result scope Batch_eoperationnoticefine.BatchEOperationNoticeFine

scope Oracle_BatchEOperationNoticeFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
