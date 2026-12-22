> Using Batch_bcollaboratingrelativediscount

```catala
#[test]
declaration scope Test_BatchBCollaboratingRelativeDiscount_0:
  output result scope Batch_bcollaboratingrelativediscount.BatchBCollaboratingRelativeDiscount
scope Test_BatchBCollaboratingRelativeDiscount_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBCollaboratingRelativeDiscount_1:
  output result scope Batch_bcollaboratingrelativediscount.BatchBCollaboratingRelativeDiscount
scope Test_BatchBCollaboratingRelativeDiscount_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchBCollaboratingRelativeDiscount_2:
  output result scope Batch_bcollaboratingrelativediscount.BatchBCollaboratingRelativeDiscount
scope Test_BatchBCollaboratingRelativeDiscount_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.63
```

```catala
#[test]
declaration scope Test_BatchBCollaboratingRelativeDiscount_3:
  output result scope Batch_bcollaboratingrelativediscount.BatchBCollaboratingRelativeDiscount
scope Test_BatchBCollaboratingRelativeDiscount_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $55.56
```

```catala
#[test]
declaration scope Test_BatchBCollaboratingRelativeDiscount_4:
  output result scope Batch_bcollaboratingrelativediscount.BatchBCollaboratingRelativeDiscount
scope Test_BatchBCollaboratingRelativeDiscount_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
