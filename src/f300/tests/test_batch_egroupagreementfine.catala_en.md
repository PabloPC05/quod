> Using Batch_egroupagreementfine

```catala
#[test]
declaration scope Test_BatchEGroupAgreementFine_0:
  output result scope Batch_egroupagreementfine.BatchEGroupAgreementFine
scope Test_BatchEGroupAgreementFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $20000.00
```

```catala
#[test]
declaration scope Test_BatchEGroupAgreementFine_1:
  output result scope Batch_egroupagreementfine.BatchEGroupAgreementFine
scope Test_BatchEGroupAgreementFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
