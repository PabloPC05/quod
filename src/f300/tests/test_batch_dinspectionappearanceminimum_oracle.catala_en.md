> Using Batch_dinspectionappearanceminimum

```catala
#[test]
declaration scope Oracle_BatchDInspectionAppearanceMinimum_1:
  output result scope Batch_dinspectionappearanceminimum.BatchDInspectionAppearanceMinimum

scope Oracle_BatchDInspectionAppearanceMinimum_1:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDInspectionAppearanceMinimum_2:
  output result scope Batch_dinspectionappearanceminimum.BatchDInspectionAppearanceMinimum

scope Oracle_BatchDInspectionAppearanceMinimum_2:
  definition result.measure equals 9
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDInspectionAppearanceMinimum_3:
  output result scope Batch_dinspectionappearanceminimum.BatchDInspectionAppearanceMinimum

scope Oracle_BatchDInspectionAppearanceMinimum_3:
  definition result.measure equals 10
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDInspectionAppearanceMinimum_4:
  output result scope Batch_dinspectionappearanceminimum.BatchDInspectionAppearanceMinimum

scope Oracle_BatchDInspectionAppearanceMinimum_4:
  definition result.measure equals 11
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDInspectionAppearanceMinimum_5:
  output result scope Batch_dinspectionappearanceminimum.BatchDInspectionAppearanceMinimum

scope Oracle_BatchDInspectionAppearanceMinimum_5:
  definition result.measure equals 10
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
