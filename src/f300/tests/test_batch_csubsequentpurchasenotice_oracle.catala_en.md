> Using Batch_csubsequentpurchasenotice

```catala
#[test]
declaration scope Oracle_BatchCSubsequentPurchaseNotice_1:
  output result scope Batch_csubsequentpurchasenotice.BatchCSubsequentPurchaseNotice

scope Oracle_BatchCSubsequentPurchaseNotice_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCSubsequentPurchaseNotice_2:
  output result scope Batch_csubsequentpurchasenotice.BatchCSubsequentPurchaseNotice

scope Oracle_BatchCSubsequentPurchaseNotice_2:
  definition result.measure equals 4.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCSubsequentPurchaseNotice_3:
  output result scope Batch_csubsequentpurchasenotice.BatchCSubsequentPurchaseNotice

scope Oracle_BatchCSubsequentPurchaseNotice_3:
  definition result.measure equals 5.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCSubsequentPurchaseNotice_4:
  output result scope Batch_csubsequentpurchasenotice.BatchCSubsequentPurchaseNotice

scope Oracle_BatchCSubsequentPurchaseNotice_4:
  definition result.measure equals 5.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCSubsequentPurchaseNotice_5:
  output result scope Batch_csubsequentpurchasenotice.BatchCSubsequentPurchaseNotice

scope Oracle_BatchCSubsequentPurchaseNotice_5:
  definition result.measure equals 5.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
