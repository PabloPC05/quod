> Using Batch_dloanbalancereporting

```catala
#[test]
declaration scope Oracle_BatchDLoanBalanceReporting_1:
  output result scope Batch_dloanbalancereporting.BatchDLoanBalanceReporting

scope Oracle_BatchDLoanBalanceReporting_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDLoanBalanceReporting_2:
  output result scope Batch_dloanbalancereporting.BatchDLoanBalanceReporting

scope Oracle_BatchDLoanBalanceReporting_2:
  definition result.measure equals $5999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDLoanBalanceReporting_3:
  output result scope Batch_dloanbalancereporting.BatchDLoanBalanceReporting

scope Oracle_BatchDLoanBalanceReporting_3:
  definition result.measure equals $6000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDLoanBalanceReporting_4:
  output result scope Batch_dloanbalancereporting.BatchDLoanBalanceReporting

scope Oracle_BatchDLoanBalanceReporting_4:
  definition result.measure equals $6000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDLoanBalanceReporting_5:
  output result scope Batch_dloanbalancereporting.BatchDLoanBalanceReporting

scope Oracle_BatchDLoanBalanceReporting_5:
  definition result.measure equals $6000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
