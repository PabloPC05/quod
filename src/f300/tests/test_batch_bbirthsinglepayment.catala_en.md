> Using Batch_bbirthsinglepayment

```catala
#[test]
declaration scope Test_BatchBBirthSinglePayment_0:
  output result scope Batch_bbirthsinglepayment.BatchBBirthSinglePayment
scope Test_BatchBBirthSinglePayment_0:
  definition result.conditions_met equals true
  assertion result.amount = $1000.00
```

```catala
#[test]
declaration scope Test_BatchBBirthSinglePayment_1:
  output result scope Batch_bbirthsinglepayment.BatchBBirthSinglePayment
scope Test_BatchBBirthSinglePayment_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
