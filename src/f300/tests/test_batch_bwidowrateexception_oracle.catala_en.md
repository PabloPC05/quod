> Using Batch_bwidowrateexception

```catala
#[test]
declaration scope Oracle_BatchBWidowRateException_1:
  output result scope Batch_bwidowrateexception.BatchBWidowRateException

scope Oracle_BatchBWidowRateException_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBWidowRateException_2:
  output result scope Batch_bwidowrateexception.BatchBWidowRateException

scope Oracle_BatchBWidowRateException_2:
  definition result.measure equals 51.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBWidowRateException_3:
  output result scope Batch_bwidowrateexception.BatchBWidowRateException

scope Oracle_BatchBWidowRateException_3:
  definition result.measure equals 52.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBWidowRateException_4:
  output result scope Batch_bwidowrateexception.BatchBWidowRateException

scope Oracle_BatchBWidowRateException_4:
  definition result.measure equals 52.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBWidowRateException_5:
  output result scope Batch_bwidowrateexception.BatchBWidowRateException

scope Oracle_BatchBWidowRateException_5:
  definition result.measure equals 52.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
