> Using Batch_bcarerelativedisability

```catala
#[test]
declaration scope Oracle_BatchBCareRelativeDisability_1:
  output result scope Batch_bcarerelativedisability.BatchBCareRelativeDisability

scope Oracle_BatchBCareRelativeDisability_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBCareRelativeDisability_2:
  output result scope Batch_bcarerelativedisability.BatchBCareRelativeDisability

scope Oracle_BatchBCareRelativeDisability_2:
  definition result.measure equals 32.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBCareRelativeDisability_3:
  output result scope Batch_bcarerelativedisability.BatchBCareRelativeDisability

scope Oracle_BatchBCareRelativeDisability_3:
  definition result.measure equals 33.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBCareRelativeDisability_4:
  output result scope Batch_bcarerelativedisability.BatchBCareRelativeDisability

scope Oracle_BatchBCareRelativeDisability_4:
  definition result.measure equals 33.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBCareRelativeDisability_5:
  output result scope Batch_bcarerelativedisability.BatchBCareRelativeDisability

scope Oracle_BatchBCareRelativeDisability_5:
  definition result.measure equals 33.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
