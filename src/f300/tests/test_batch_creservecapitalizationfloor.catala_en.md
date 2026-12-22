> Using Batch_creservecapitalizationfloor

```catala
#[test]
declaration scope Test_BatchCReserveCapitalizationFloor_0:
  output result scope Batch_creservecapitalizationfloor.BatchCReserveCapitalizationFloor
scope Test_BatchCReserveCapitalizationFloor_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchCReserveCapitalizationFloor_1:
  output result scope Batch_creservecapitalizationfloor.BatchCReserveCapitalizationFloor
scope Test_BatchCReserveCapitalizationFloor_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchCReserveCapitalizationFloor_2:
  output result scope Batch_creservecapitalizationfloor.BatchCReserveCapitalizationFloor
scope Test_BatchCReserveCapitalizationFloor_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.13
```

```catala
#[test]
declaration scope Test_BatchCReserveCapitalizationFloor_3:
  output result scope Batch_creservecapitalizationfloor.BatchCReserveCapitalizationFloor
scope Test_BatchCReserveCapitalizationFloor_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $11.11
```

```catala
#[test]
declaration scope Test_BatchCReserveCapitalizationFloor_4:
  output result scope Batch_creservecapitalizationfloor.BatchCReserveCapitalizationFloor
scope Test_BatchCReserveCapitalizationFloor_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
