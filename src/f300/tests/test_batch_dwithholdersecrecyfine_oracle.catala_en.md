> Using Batch_dwithholdersecrecyfine

```catala
#[test]
declaration scope Oracle_BatchDWithholderSecrecyFine_1:
  output result scope Batch_dwithholdersecrecyfine.BatchDWithholderSecrecyFine

scope Oracle_BatchDWithholderSecrecyFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $300.00

#[test]
declaration scope Oracle_BatchDWithholderSecrecyFine_2:
  output result scope Batch_dwithholdersecrecyfine.BatchDWithholderSecrecyFine

scope Oracle_BatchDWithholderSecrecyFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
