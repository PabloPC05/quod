> Using Batch_dcashchequereporting

```catala
#[test]
declaration scope Oracle_BatchDCashChequeReporting_1:
  output result scope Batch_dcashchequereporting.BatchDCashChequeReporting

scope Oracle_BatchDCashChequeReporting_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCashChequeReporting_2:
  output result scope Batch_dcashchequereporting.BatchDCashChequeReporting

scope Oracle_BatchDCashChequeReporting_2:
  definition result.measure equals $2999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCashChequeReporting_3:
  output result scope Batch_dcashchequereporting.BatchDCashChequeReporting

scope Oracle_BatchDCashChequeReporting_3:
  definition result.measure equals $3000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCashChequeReporting_4:
  output result scope Batch_dcashchequereporting.BatchDCashChequeReporting

scope Oracle_BatchDCashChequeReporting_4:
  definition result.measure equals $3000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDCashChequeReporting_5:
  output result scope Batch_dcashchequereporting.BatchDCashChequeReporting

scope Oracle_BatchDCashChequeReporting_5:
  definition result.measure equals $3000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
