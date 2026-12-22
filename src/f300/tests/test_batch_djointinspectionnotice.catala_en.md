> Using Batch_djointinspectionnotice

```catala
#[test]
declaration scope Test_BatchDJointInspectionNotice_0:
  output result scope Batch_djointinspectionnotice.BatchDJointInspectionNotice
scope Test_BatchDJointInspectionNotice_0:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDJointInspectionNotice_1:
  output result scope Batch_djointinspectionnotice.BatchDJointInspectionNotice
scope Test_BatchDJointInspectionNotice_1:
  definition result.measure equals 59
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDJointInspectionNotice_2:
  output result scope Batch_djointinspectionnotice.BatchDJointInspectionNotice
scope Test_BatchDJointInspectionNotice_2:
  definition result.measure equals 60
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDJointInspectionNotice_3:
  output result scope Batch_djointinspectionnotice.BatchDJointInspectionNotice
scope Test_BatchDJointInspectionNotice_3:
  definition result.measure equals 61
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDJointInspectionNotice_4:
  output result scope Batch_djointinspectionnotice.BatchDJointInspectionNotice
scope Test_BatchDJointInspectionNotice_4:
  definition result.measure equals 61
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
