> Using Batch_bwidowguaranteedshare

```catala
#[test]
declaration scope Test_BatchBWidowGuaranteedShare_0:
  output result scope Batch_bwidowguaranteedshare.BatchBWidowGuaranteedShare
scope Test_BatchBWidowGuaranteedShare_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBWidowGuaranteedShare_1:
  output result scope Batch_bwidowguaranteedshare.BatchBWidowGuaranteedShare
scope Test_BatchBWidowGuaranteedShare_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBWidowGuaranteedShare_2:
  output result scope Batch_bwidowguaranteedshare.BatchBWidowGuaranteedShare
scope Test_BatchBWidowGuaranteedShare_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.50
```

```catala
#[test]
declaration scope Test_BatchBWidowGuaranteedShare_3:
  output result scope Batch_bwidowguaranteedshare.BatchBWidowGuaranteedShare
scope Test_BatchBWidowGuaranteedShare_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $44.44
```

```catala
#[test]
declaration scope Test_BatchBWidowGuaranteedShare_4:
  output result scope Batch_bwidowguaranteedshare.BatchBWidowGuaranteedShare
scope Test_BatchBWidowGuaranteedShare_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
