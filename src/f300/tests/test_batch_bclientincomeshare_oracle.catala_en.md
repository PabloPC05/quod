> Using Batch_bclientincomeshare

```catala
#[test]
declaration scope Oracle_BatchBClientIncomeShare_1:
  output result scope Batch_bclientincomeshare.BatchBClientIncomeShare

scope Oracle_BatchBClientIncomeShare_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBClientIncomeShare_2:
  output result scope Batch_bclientincomeshare.BatchBClientIncomeShare

scope Oracle_BatchBClientIncomeShare_2:
  definition result.measure equals 74.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBClientIncomeShare_3:
  output result scope Batch_bclientincomeshare.BatchBClientIncomeShare

scope Oracle_BatchBClientIncomeShare_3:
  definition result.measure equals 75.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBClientIncomeShare_4:
  output result scope Batch_bclientincomeshare.BatchBClientIncomeShare

scope Oracle_BatchBClientIncomeShare_4:
  definition result.measure equals 75.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBClientIncomeShare_5:
  output result scope Batch_bclientincomeshare.BatchBClientIncomeShare

scope Oracle_BatchBClientIncomeShare_5:
  definition result.measure equals 75.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
