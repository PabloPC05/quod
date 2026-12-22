> Using Batch_djointinspectionnotice

```catala
#[test]
declaration scope Oracle_BatchDJointInspectionNotice_1:
  output result scope Batch_djointinspectionnotice.BatchDJointInspectionNotice

scope Oracle_BatchDJointInspectionNotice_1:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDJointInspectionNotice_2:
  output result scope Batch_djointinspectionnotice.BatchDJointInspectionNotice

scope Oracle_BatchDJointInspectionNotice_2:
  definition result.measure equals 59
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDJointInspectionNotice_3:
  output result scope Batch_djointinspectionnotice.BatchDJointInspectionNotice

scope Oracle_BatchDJointInspectionNotice_3:
  definition result.measure equals 60
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDJointInspectionNotice_4:
  output result scope Batch_djointinspectionnotice.BatchDJointInspectionNotice

scope Oracle_BatchDJointInspectionNotice_4:
  definition result.measure equals 61
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDJointInspectionNotice_5:
  output result scope Batch_djointinspectionnotice.BatchDJointInspectionNotice

scope Oracle_BatchDJointInspectionNotice_5:
  definition result.measure equals 0
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
