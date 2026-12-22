> Using Batch_bchildcarehoursreduction

```catala
#[test]
declaration scope Oracle_BatchBChildCareHoursReduction_1:
  output result scope Batch_bchildcarehoursreduction.BatchBChildCareHoursReduction

scope Oracle_BatchBChildCareHoursReduction_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBChildCareHoursReduction_2:
  output result scope Batch_bchildcarehoursreduction.BatchBChildCareHoursReduction

scope Oracle_BatchBChildCareHoursReduction_2:
  definition result.measure equals 49.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBChildCareHoursReduction_3:
  output result scope Batch_bchildcarehoursreduction.BatchBChildCareHoursReduction

scope Oracle_BatchBChildCareHoursReduction_3:
  definition result.measure equals 50.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBChildCareHoursReduction_4:
  output result scope Batch_bchildcarehoursreduction.BatchBChildCareHoursReduction

scope Oracle_BatchBChildCareHoursReduction_4:
  definition result.measure equals 50.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBChildCareHoursReduction_5:
  output result scope Batch_bchildcarehoursreduction.BatchBChildCareHoursReduction

scope Oracle_BatchBChildCareHoursReduction_5:
  definition result.measure equals 50.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
