> Using Batch_bbirthsinglepayment

```catala
#[test]
declaration scope Oracle_BatchBBirthSinglePayment_1:
  output result scope Batch_bbirthsinglepayment.BatchBBirthSinglePayment

scope Oracle_BatchBBirthSinglePayment_1:
  definition result.conditions_met equals true
  assertion result.amount = $1000.00

#[test]
declaration scope Oracle_BatchBBirthSinglePayment_2:
  output result scope Batch_bbirthsinglepayment.BatchBBirthSinglePayment

scope Oracle_BatchBBirthSinglePayment_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
