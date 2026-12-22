> Using Batch_bpartialretirementminimum

```catala
#[test]
declaration scope Oracle_BatchBPartialRetirementMinimum_1:
  output result scope Batch_bpartialretirementminimum.BatchBPartialRetirementMinimum

scope Oracle_BatchBPartialRetirementMinimum_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBPartialRetirementMinimum_2:
  output result scope Batch_bpartialretirementminimum.BatchBPartialRetirementMinimum

scope Oracle_BatchBPartialRetirementMinimum_2:
  definition result.measure equals 24.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBPartialRetirementMinimum_3:
  output result scope Batch_bpartialretirementminimum.BatchBPartialRetirementMinimum

scope Oracle_BatchBPartialRetirementMinimum_3:
  definition result.measure equals 25.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBPartialRetirementMinimum_4:
  output result scope Batch_bpartialretirementminimum.BatchBPartialRetirementMinimum

scope Oracle_BatchBPartialRetirementMinimum_4:
  definition result.measure equals 25.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBPartialRetirementMinimum_5:
  output result scope Batch_bpartialretirementminimum.BatchBPartialRetirementMinimum

scope Oracle_BatchBPartialRetirementMinimum_5:
  definition result.measure equals 25.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
