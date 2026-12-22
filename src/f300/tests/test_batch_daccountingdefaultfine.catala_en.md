> Using Batch_daccountingdefaultfine

```catala
#[test]
declaration scope Test_BatchDAccountingDefaultFine_0:
  output result scope Batch_daccountingdefaultfine.BatchDAccountingDefaultFine
scope Test_BatchDAccountingDefaultFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $150.00
```

```catala
#[test]
declaration scope Test_BatchDAccountingDefaultFine_1:
  output result scope Batch_daccountingdefaultfine.BatchDAccountingDefaultFine
scope Test_BatchDAccountingDefaultFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
