> Using Batch_fchargeasturiasart31bis

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt31Bis_0:
  output result scope Batch_fchargeasturiasart31bis.BatchFChargeAsturiasArt31Bis
scope Test_BatchFChargeAsturiasArt31Bis_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt31Bis_1:
  output result scope Batch_fchargeasturiasart31bis.BatchFChargeAsturiasArt31Bis
scope Test_BatchFChargeAsturiasArt31Bis_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt31Bis_2:
  output result scope Batch_fchargeasturiasart31bis.BatchFChargeAsturiasArt31Bis
scope Test_BatchFChargeAsturiasArt31Bis_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.25
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt31Bis_3:
  output result scope Batch_fchargeasturiasart31bis.BatchFChargeAsturiasArt31Bis
scope Test_BatchFChargeAsturiasArt31Bis_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $22.22
```

```catala
#[test]
declaration scope Test_BatchFChargeAsturiasArt31Bis_4:
  output result scope Batch_fchargeasturiasart31bis.BatchFChargeAsturiasArt31Bis
scope Test_BatchFChargeAsturiasArt31Bis_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
