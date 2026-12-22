> Using Batch_bearlyretirementdisability

```catala
#[test]
declaration scope Oracle_BatchBEarlyRetirementDisability_1:
  output result scope Batch_bearlyretirementdisability.BatchBEarlyRetirementDisability

scope Oracle_BatchBEarlyRetirementDisability_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBEarlyRetirementDisability_2:
  output result scope Batch_bearlyretirementdisability.BatchBEarlyRetirementDisability

scope Oracle_BatchBEarlyRetirementDisability_2:
  definition result.measure equals 64.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBEarlyRetirementDisability_3:
  output result scope Batch_bearlyretirementdisability.BatchBEarlyRetirementDisability

scope Oracle_BatchBEarlyRetirementDisability_3:
  definition result.measure equals 65.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBEarlyRetirementDisability_4:
  output result scope Batch_bearlyretirementdisability.BatchBEarlyRetirementDisability

scope Oracle_BatchBEarlyRetirementDisability_4:
  definition result.measure equals 65.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBEarlyRetirementDisability_5:
  output result scope Batch_bearlyretirementdisability.BatchBEarlyRetirementDisability

scope Oracle_BatchBEarlyRetirementDisability_5:
  definition result.measure equals 65.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
