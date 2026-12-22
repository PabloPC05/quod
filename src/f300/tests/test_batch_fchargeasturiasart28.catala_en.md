> Using Batch_fchargeasturiasart28

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt28_0:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28
scope Test_BatchFChargeAsturiasArt28_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt28_1:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28
scope Test_BatchFChargeAsturiasArt28_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt28_2:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28
scope Test_BatchFChargeAsturiasArt28_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.04
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt28_3:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28
scope Test_BatchFChargeAsturiasArt28_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $3.33
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt28_4:
  output result scope Batch_fchargeasturiasart28.BatchFChargeAsturiasArt28
scope Test_BatchFChargeAsturiasArt28_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
