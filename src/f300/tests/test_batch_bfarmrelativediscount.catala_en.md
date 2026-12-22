> Using Batch_bfarmrelativediscount

```catala
#[test]
declaration scope Test_BatchBFarmRelativeDiscount_0:
  output result scope Batch_bfarmrelativediscount.BatchBFarmRelativeDiscount
scope Test_BatchBFarmRelativeDiscount_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBFarmRelativeDiscount_1:
  output result scope Batch_bfarmrelativediscount.BatchBFarmRelativeDiscount
scope Test_BatchBFarmRelativeDiscount_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBFarmRelativeDiscount_2:
  output result scope Batch_bfarmrelativediscount.BatchBFarmRelativeDiscount
scope Test_BatchBFarmRelativeDiscount_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.50
```

```catala
#[test]
declaration scope Test_BatchBFarmRelativeDiscount_3:
  output result scope Batch_bfarmrelativediscount.BatchBFarmRelativeDiscount
scope Test_BatchBFarmRelativeDiscount_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $44.44
```

```catala
#[test]
declaration scope Test_BatchBFarmRelativeDiscount_4:
  output result scope Batch_bfarmrelativediscount.BatchBFarmRelativeDiscount
scope Test_BatchBFarmRelativeDiscount_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
