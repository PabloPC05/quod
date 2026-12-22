> Using Batch_egroupcontrol

```catala
#[test]
declaration scope Oracle_BatchEGroupControl_1:
  output result scope Batch_egroupcontrol.BatchEGroupControl

scope Oracle_BatchEGroupControl_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEGroupControl_2:
  output result scope Batch_egroupcontrol.BatchEGroupControl

scope Oracle_BatchEGroupControl_2:
  definition result.measure equals 49.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEGroupControl_3:
  output result scope Batch_egroupcontrol.BatchEGroupControl

scope Oracle_BatchEGroupControl_3:
  definition result.measure equals 50.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEGroupControl_4:
  output result scope Batch_egroupcontrol.BatchEGroupControl

scope Oracle_BatchEGroupControl_4:
  definition result.measure equals 50.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchEGroupControl_5:
  output result scope Batch_egroupcontrol.BatchEGroupControl

scope Oracle_BatchEGroupControl_5:
  definition result.measure equals 50.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
