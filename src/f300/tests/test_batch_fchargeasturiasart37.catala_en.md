> Using Batch_fchargeasturiasart37

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt37_0:
  output result scope Batch_fchargeasturiasart37.BatchFChargeAsturiasArt37
scope Test_BatchFChargeAsturiasArt37_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt37_1:
  output result scope Batch_fchargeasturiasart37.BatchFChargeAsturiasArt37
scope Test_BatchFChargeAsturiasArt37_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt37_2:
  output result scope Batch_fchargeasturiasart37.BatchFChargeAsturiasArt37
scope Test_BatchFChargeAsturiasArt37_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt37_3:
  output result scope Batch_fchargeasturiasart37.BatchFChargeAsturiasArt37
scope Test_BatchFChargeAsturiasArt37_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $0.33
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt37_4:
  output result scope Batch_fchargeasturiasart37.BatchFChargeAsturiasArt37
scope Test_BatchFChargeAsturiasArt37_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
