> Using Batch_bfarmincomeshare

```catala
#[test]
declaration scope Oracle_BatchBFarmIncomeShare_1:
  output result scope Batch_bfarmincomeshare.BatchBFarmIncomeShare

scope Oracle_BatchBFarmIncomeShare_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBFarmIncomeShare_2:
  output result scope Batch_bfarmincomeshare.BatchBFarmIncomeShare

scope Oracle_BatchBFarmIncomeShare_2:
  definition result.measure equals 49.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBFarmIncomeShare_3:
  output result scope Batch_bfarmincomeshare.BatchBFarmIncomeShare

scope Oracle_BatchBFarmIncomeShare_3:
  definition result.measure equals 50.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBFarmIncomeShare_4:
  output result scope Batch_bfarmincomeshare.BatchBFarmIncomeShare

scope Oracle_BatchBFarmIncomeShare_4:
  definition result.measure equals 50.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBFarmIncomeShare_5:
  output result scope Batch_bfarmincomeshare.BatchBFarmIncomeShare

scope Oracle_BatchBFarmIncomeShare_5:
  definition result.measure equals 50.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
