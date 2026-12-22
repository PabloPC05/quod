> Using Batch_bpartialunemploymentmaximum

```catala
#[test]
declaration scope Oracle_BatchBPartialUnemploymentMaximum_1:
  output result scope Batch_bpartialunemploymentmaximum.BatchBPartialUnemploymentMaximum

scope Oracle_BatchBPartialUnemploymentMaximum_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBPartialUnemploymentMaximum_2:
  output result scope Batch_bpartialunemploymentmaximum.BatchBPartialUnemploymentMaximum

scope Oracle_BatchBPartialUnemploymentMaximum_2:
  definition result.measure equals 69.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBPartialUnemploymentMaximum_3:
  output result scope Batch_bpartialunemploymentmaximum.BatchBPartialUnemploymentMaximum

scope Oracle_BatchBPartialUnemploymentMaximum_3:
  definition result.measure equals 70.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBPartialUnemploymentMaximum_4:
  output result scope Batch_bpartialunemploymentmaximum.BatchBPartialUnemploymentMaximum

scope Oracle_BatchBPartialUnemploymentMaximum_4:
  definition result.measure equals 70.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBPartialUnemploymentMaximum_5:
  output result scope Batch_bpartialunemploymentmaximum.BatchBPartialUnemploymentMaximum

scope Oracle_BatchBPartialUnemploymentMaximum_5:
  definition result.measure equals 0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
