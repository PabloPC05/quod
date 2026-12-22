> Using Batch_bfarminactivityratio

```catala
#[test]
declaration scope Oracle_BatchBFarmInactivityRatio_1:
  output result scope Batch_bfarminactivityratio.BatchBFarmInactivityRatio

scope Oracle_BatchBFarmInactivityRatio_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBFarmInactivityRatio_2:
  output result scope Batch_bfarminactivityratio.BatchBFarmInactivityRatio

scope Oracle_BatchBFarmInactivityRatio_2:
  definition result.measure equals 76.66
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBFarmInactivityRatio_3:
  output result scope Batch_bfarminactivityratio.BatchBFarmInactivityRatio

scope Oracle_BatchBFarmInactivityRatio_3:
  definition result.measure equals 76.67
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBFarmInactivityRatio_4:
  output result scope Batch_bfarminactivityratio.BatchBFarmInactivityRatio

scope Oracle_BatchBFarmInactivityRatio_4:
  definition result.measure equals 76.68
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBFarmInactivityRatio_5:
  output result scope Batch_bfarminactivityratio.BatchBFarmInactivityRatio

scope Oracle_BatchBFarmInactivityRatio_5:
  definition result.measure equals 0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
