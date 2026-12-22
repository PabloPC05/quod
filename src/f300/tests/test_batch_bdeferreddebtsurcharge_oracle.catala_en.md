> Using Batch_bdeferreddebtsurcharge

```catala
#[test]
declaration scope Oracle_BatchBDeferredDebtSurcharge_1:
  output result scope Batch_bdeferreddebtsurcharge.BatchBDeferredDebtSurcharge

scope Oracle_BatchBDeferredDebtSurcharge_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBDeferredDebtSurcharge_2:
  output result scope Batch_bdeferreddebtsurcharge.BatchBDeferredDebtSurcharge

scope Oracle_BatchBDeferredDebtSurcharge_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBDeferredDebtSurcharge_3:
  output result scope Batch_bdeferreddebtsurcharge.BatchBDeferredDebtSurcharge

scope Oracle_BatchBDeferredDebtSurcharge_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $24.69

#[test]
declaration scope Oracle_BatchBDeferredDebtSurcharge_4:
  output result scope Batch_bdeferreddebtsurcharge.BatchBDeferredDebtSurcharge

scope Oracle_BatchBDeferredDebtSurcharge_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $20.00

#[test]
declaration scope Oracle_BatchBDeferredDebtSurcharge_5:
  output result scope Batch_bdeferreddebtsurcharge.BatchBDeferredDebtSurcharge

scope Oracle_BatchBDeferredDebtSurcharge_5:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
