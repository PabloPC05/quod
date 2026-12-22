> Using Batch_dwithholdersecrecyfine

```catala
#[test]
declaration scope Test_BatchDWithholderSecrecyFine_0:
  output result scope Batch_dwithholdersecrecyfine.BatchDWithholderSecrecyFine
scope Test_BatchDWithholderSecrecyFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $300.00
```

```catala
#[test]
declaration scope Test_BatchDWithholderSecrecyFine_1:
  output result scope Batch_dwithholdersecrecyfine.BatchDWithholderSecrecyFine
scope Test_BatchDWithholderSecrecyFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
