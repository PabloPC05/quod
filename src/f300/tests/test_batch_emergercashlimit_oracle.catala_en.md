> Using Batch_emergercashlimit

```catala
#[test]
declaration scope Oracle_BatchEMergerCashLimit_1:
  output result scope Batch_emergercashlimit.BatchEMergerCashLimit

scope Oracle_BatchEMergerCashLimit_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchEMergerCashLimit_2:
  output result scope Batch_emergercashlimit.BatchEMergerCashLimit

scope Oracle_BatchEMergerCashLimit_2:
  definition result.measure equals 9.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchEMergerCashLimit_3:
  output result scope Batch_emergercashlimit.BatchEMergerCashLimit

scope Oracle_BatchEMergerCashLimit_3:
  definition result.measure equals 10.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchEMergerCashLimit_4:
  output result scope Batch_emergercashlimit.BatchEMergerCashLimit

scope Oracle_BatchEMergerCashLimit_4:
  definition result.measure equals 10.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEMergerCashLimit_5:
  output result scope Batch_emergercashlimit.BatchEMergerCashLimit

scope Oracle_BatchEMergerCashLimit_5:
  definition result.measure equals 0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
