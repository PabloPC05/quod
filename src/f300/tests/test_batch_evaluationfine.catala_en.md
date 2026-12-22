> Using Batch_evaluationfine

```catala
#[test]
declaration scope Test_BatchEValuationFine_0:
  output result scope Batch_evaluationfine.BatchEValuationFine
scope Test_BatchEValuationFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $500.00
```

```catala
#[test]
declaration scope Test_BatchEValuationFine_1:
  output result scope Batch_evaluationfine.BatchEValuationFine
scope Test_BatchEValuationFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
