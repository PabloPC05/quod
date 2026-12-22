> Using Batch_epurposeallocation

```catala
#[test]
declaration scope Oracle_BatchEPurposeAllocation_1:
  output result scope Batch_epurposeallocation.BatchEPurposeAllocation

scope Oracle_BatchEPurposeAllocation_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEPurposeAllocation_2:
  output result scope Batch_epurposeallocation.BatchEPurposeAllocation

scope Oracle_BatchEPurposeAllocation_2:
  definition result.measure equals 69.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEPurposeAllocation_3:
  output result scope Batch_epurposeallocation.BatchEPurposeAllocation

scope Oracle_BatchEPurposeAllocation_3:
  definition result.measure equals 70.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchEPurposeAllocation_4:
  output result scope Batch_epurposeallocation.BatchEPurposeAllocation

scope Oracle_BatchEPurposeAllocation_4:
  definition result.measure equals 70.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchEPurposeAllocation_5:
  output result scope Batch_epurposeallocation.BatchEPurposeAllocation

scope Oracle_BatchEPurposeAllocation_5:
  definition result.measure equals 70.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
