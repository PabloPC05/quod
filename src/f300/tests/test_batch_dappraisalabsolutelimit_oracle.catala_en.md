> Using Batch_dappraisalabsolutelimit

```catala
#[test]
declaration scope Oracle_BatchDAppraisalAbsoluteLimit_1:
  output result scope Batch_dappraisalabsolutelimit.BatchDAppraisalAbsoluteLimit

scope Oracle_BatchDAppraisalAbsoluteLimit_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDAppraisalAbsoluteLimit_2:
  output result scope Batch_dappraisalabsolutelimit.BatchDAppraisalAbsoluteLimit

scope Oracle_BatchDAppraisalAbsoluteLimit_2:
  definition result.measure equals $119999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDAppraisalAbsoluteLimit_3:
  output result scope Batch_dappraisalabsolutelimit.BatchDAppraisalAbsoluteLimit

scope Oracle_BatchDAppraisalAbsoluteLimit_3:
  definition result.measure equals $120000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDAppraisalAbsoluteLimit_4:
  output result scope Batch_dappraisalabsolutelimit.BatchDAppraisalAbsoluteLimit

scope Oracle_BatchDAppraisalAbsoluteLimit_4:
  definition result.measure equals $120000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDAppraisalAbsoluteLimit_5:
  output result scope Batch_dappraisalabsolutelimit.BatchDAppraisalAbsoluteLimit

scope Oracle_BatchDAppraisalAbsoluteLimit_5:
  definition result.measure equals $0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
