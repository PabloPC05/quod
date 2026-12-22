> Using Batch_dnoticeappearancewindow

```catala
#[test]
declaration scope Oracle_BatchDNoticeAppearanceWindow_1:
  output result scope Batch_dnoticeappearancewindow.BatchDNoticeAppearanceWindow

scope Oracle_BatchDNoticeAppearanceWindow_1:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDNoticeAppearanceWindow_2:
  output result scope Batch_dnoticeappearancewindow.BatchDNoticeAppearanceWindow

scope Oracle_BatchDNoticeAppearanceWindow_2:
  definition result.measure equals 14
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDNoticeAppearanceWindow_3:
  output result scope Batch_dnoticeappearancewindow.BatchDNoticeAppearanceWindow

scope Oracle_BatchDNoticeAppearanceWindow_3:
  definition result.measure equals 15
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDNoticeAppearanceWindow_4:
  output result scope Batch_dnoticeappearancewindow.BatchDNoticeAppearanceWindow

scope Oracle_BatchDNoticeAppearanceWindow_4:
  definition result.measure equals 16
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDNoticeAppearanceWindow_5:
  output result scope Batch_dnoticeappearancewindow.BatchDNoticeAppearanceWindow

scope Oracle_BatchDNoticeAppearanceWindow_5:
  definition result.measure equals 0
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
