> Using Batch_evaluationfine

```catala
#[test]
declaration scope Oracle_BatchEValuationFine_1:
  output result scope Batch_evaluationfine.BatchEValuationFine

scope Oracle_BatchEValuationFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $500.00

#[test]
declaration scope Oracle_BatchEValuationFine_2:
  output result scope Batch_evaluationfine.BatchEValuationFine

scope Oracle_BatchEValuationFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
