> Using Batch_egroupagreementfine

```catala
#[test]
declaration scope Oracle_BatchEGroupAgreementFine_1:
  output result scope Batch_egroupagreementfine.BatchEGroupAgreementFine

scope Oracle_BatchEGroupAgreementFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $20000.00

#[test]
declaration scope Oracle_BatchEGroupAgreementFine_2:
  output result scope Batch_egroupagreementfine.BatchEGroupAgreementFine

scope Oracle_BatchEGroupAgreementFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
