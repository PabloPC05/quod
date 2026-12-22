> Using Batch_dsoftwaresalefine

```catala
#[test]
declaration scope Test_BatchDSoftwareSaleFine_0:
  output result scope Batch_dsoftwaresalefine.BatchDSoftwareSaleFine
scope Test_BatchDSoftwareSaleFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $150000.00
```

```catala
#[test]
declaration scope Test_BatchDSoftwareSaleFine_1:
  output result scope Batch_dsoftwaresalefine.BatchDSoftwareSaleFine
scope Test_BatchDSoftwareSaleFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
