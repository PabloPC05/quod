> Using Batch_dsoftwaresalefine

```catala
#[test]
declaration scope Oracle_BatchDSoftwareSaleFine_1:
  output result scope Batch_dsoftwaresalefine.BatchDSoftwareSaleFine

scope Oracle_BatchDSoftwareSaleFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $150000.00

#[test]
declaration scope Oracle_BatchDSoftwareSaleFine_2:
  output result scope Batch_dsoftwaresalefine.BatchDSoftwareSaleFine

scope Oracle_BatchDSoftwareSaleFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
