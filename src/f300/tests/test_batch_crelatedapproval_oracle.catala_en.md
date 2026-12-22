> Using Batch_crelatedapproval

```catala
#[test]
declaration scope Oracle_BatchCRelatedApproval_1:
  output result scope Batch_crelatedapproval.BatchCRelatedApproval

scope Oracle_BatchCRelatedApproval_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCRelatedApproval_2:
  output result scope Batch_crelatedapproval.BatchCRelatedApproval

scope Oracle_BatchCRelatedApproval_2:
  definition result.measure equals 9.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCRelatedApproval_3:
  output result scope Batch_crelatedapproval.BatchCRelatedApproval

scope Oracle_BatchCRelatedApproval_3:
  definition result.measure equals 10.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCRelatedApproval_4:
  output result scope Batch_crelatedapproval.BatchCRelatedApproval

scope Oracle_BatchCRelatedApproval_4:
  definition result.measure equals 10.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCRelatedApproval_5:
  output result scope Batch_crelatedapproval.BatchCRelatedApproval

scope Oracle_BatchCRelatedApproval_5:
  definition result.measure equals 10.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
