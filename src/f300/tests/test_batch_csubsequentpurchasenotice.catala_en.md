> Using Batch_csubsequentpurchasenotice

```catala
#[test]
declaration scope Test_BatchCSubsequentPurchaseNotice_0:
  output result scope Batch_csubsequentpurchasenotice.BatchCSubsequentPurchaseNotice
scope Test_BatchCSubsequentPurchaseNotice_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCSubsequentPurchaseNotice_1:
  output result scope Batch_csubsequentpurchasenotice.BatchCSubsequentPurchaseNotice
scope Test_BatchCSubsequentPurchaseNotice_1:
  definition result.measure equals 4.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCSubsequentPurchaseNotice_2:
  output result scope Batch_csubsequentpurchasenotice.BatchCSubsequentPurchaseNotice
scope Test_BatchCSubsequentPurchaseNotice_2:
  definition result.measure equals 5.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCSubsequentPurchaseNotice_3:
  output result scope Batch_csubsequentpurchasenotice.BatchCSubsequentPurchaseNotice
scope Test_BatchCSubsequentPurchaseNotice_3:
  definition result.measure equals 5.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCSubsequentPurchaseNotice_4:
  output result scope Batch_csubsequentpurchasenotice.BatchCSubsequentPurchaseNotice
scope Test_BatchCSubsequentPurchaseNotice_4:
  definition result.measure equals 5.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
