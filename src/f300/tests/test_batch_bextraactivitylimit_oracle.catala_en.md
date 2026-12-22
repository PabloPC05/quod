> Using Batch_bextraactivitylimit

```catala
#[test]
declaration scope Oracle_BatchBExtraActivityLimit_1:
  output result scope Batch_bextraactivitylimit.BatchBExtraActivityLimit

scope Oracle_BatchBExtraActivityLimit_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBExtraActivityLimit_2:
  output result scope Batch_bextraactivitylimit.BatchBExtraActivityLimit

scope Oracle_BatchBExtraActivityLimit_2:
  definition result.measure equals 29.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBExtraActivityLimit_3:
  output result scope Batch_bextraactivitylimit.BatchBExtraActivityLimit

scope Oracle_BatchBExtraActivityLimit_3:
  definition result.measure equals 30.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBExtraActivityLimit_4:
  output result scope Batch_bextraactivitylimit.BatchBExtraActivityLimit

scope Oracle_BatchBExtraActivityLimit_4:
  definition result.measure equals 30.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBExtraActivityLimit_5:
  output result scope Batch_bextraactivitylimit.BatchBExtraActivityLimit

scope Oracle_BatchBExtraActivityLimit_5:
  definition result.measure equals 0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
