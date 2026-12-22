> Using Batch_cshortbalanceassetlimit

```catala
#[test]
declaration scope Test_BatchCShortBalanceAssetLimit_0:
  output result scope Batch_cshortbalanceassetlimit.BatchCShortBalanceAssetLimit
scope Test_BatchCShortBalanceAssetLimit_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCShortBalanceAssetLimit_1:
  output result scope Batch_cshortbalanceassetlimit.BatchCShortBalanceAssetLimit
scope Test_BatchCShortBalanceAssetLimit_1:
  definition result.measure equals $3999999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCShortBalanceAssetLimit_2:
  output result scope Batch_cshortbalanceassetlimit.BatchCShortBalanceAssetLimit
scope Test_BatchCShortBalanceAssetLimit_2:
  definition result.measure equals $4000000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCShortBalanceAssetLimit_3:
  output result scope Batch_cshortbalanceassetlimit.BatchCShortBalanceAssetLimit
scope Test_BatchCShortBalanceAssetLimit_3:
  definition result.measure equals $4000000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCShortBalanceAssetLimit_4:
  output result scope Batch_cshortbalanceassetlimit.BatchCShortBalanceAssetLimit
scope Test_BatchCShortBalanceAssetLimit_4:
  definition result.measure equals $4000000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
