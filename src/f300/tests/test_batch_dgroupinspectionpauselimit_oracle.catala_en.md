> Using Batch_dgroupinspectionpauselimit

```catala
#[test]
declaration scope Oracle_BatchDGroupInspectionPauseLimit_1:
  output result scope Batch_dgroupinspectionpauselimit.BatchDGroupInspectionPauseLimit

scope Oracle_BatchDGroupInspectionPauseLimit_1:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDGroupInspectionPauseLimit_2:
  output result scope Batch_dgroupinspectionpauselimit.BatchDGroupInspectionPauseLimit

scope Oracle_BatchDGroupInspectionPauseLimit_2:
  definition result.measure equals 59
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDGroupInspectionPauseLimit_3:
  output result scope Batch_dgroupinspectionpauselimit.BatchDGroupInspectionPauseLimit

scope Oracle_BatchDGroupInspectionPauseLimit_3:
  definition result.measure equals 60
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDGroupInspectionPauseLimit_4:
  output result scope Batch_dgroupinspectionpauselimit.BatchDGroupInspectionPauseLimit

scope Oracle_BatchDGroupInspectionPauseLimit_4:
  definition result.measure equals 61
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDGroupInspectionPauseLimit_5:
  output result scope Batch_dgroupinspectionpauselimit.BatchDGroupInspectionPauseLimit

scope Oracle_BatchDGroupInspectionPauseLimit_5:
  definition result.measure equals 0
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
