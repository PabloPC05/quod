> Using Batch_daccountingdefaultfine

```catala
#[test]
declaration scope Oracle_BatchDAccountingDefaultFine_1:
  output result scope Batch_daccountingdefaultfine.BatchDAccountingDefaultFine

scope Oracle_BatchDAccountingDefaultFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $150.00

#[test]
declaration scope Oracle_BatchDAccountingDefaultFine_2:
  output result scope Batch_daccountingdefaultfine.BatchDAccountingDefaultFine

scope Oracle_BatchDAccountingDefaultFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
