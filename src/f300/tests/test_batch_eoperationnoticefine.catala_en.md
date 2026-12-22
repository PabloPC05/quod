> Using Batch_eoperationnoticefine

```catala
#[test]
declaration scope Test_BatchEOperationNoticeFine_0:
  output result scope Batch_eoperationnoticefine.BatchEOperationNoticeFine
scope Test_BatchEOperationNoticeFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $10000.00
```

```catala
#[test]
declaration scope Test_BatchEOperationNoticeFine_1:
  output result scope Batch_eoperationnoticefine.BatchEOperationNoticeFine
scope Test_BatchEOperationNoticeFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
