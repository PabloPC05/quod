> Using Batch_breturntoworkdiscount

```catala
#[test]
declaration scope Oracle_BatchBReturnToWorkDiscount_1:
  output result scope Batch_breturntoworkdiscount.BatchBReturnToWorkDiscount

scope Oracle_BatchBReturnToWorkDiscount_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBReturnToWorkDiscount_2:
  output result scope Batch_breturntoworkdiscount.BatchBReturnToWorkDiscount

scope Oracle_BatchBReturnToWorkDiscount_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchBReturnToWorkDiscount_3:
  output result scope Batch_breturntoworkdiscount.BatchBReturnToWorkDiscount

scope Oracle_BatchBReturnToWorkDiscount_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $98.78

#[test]
declaration scope Oracle_BatchBReturnToWorkDiscount_4:
  output result scope Batch_breturntoworkdiscount.BatchBReturnToWorkDiscount

scope Oracle_BatchBReturnToWorkDiscount_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $80.00

#[test]
declaration scope Oracle_BatchBReturnToWorkDiscount_5:
  output result scope Batch_breturntoworkdiscount.BatchBReturnToWorkDiscount

scope Oracle_BatchBReturnToWorkDiscount_5:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
