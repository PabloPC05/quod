> Using Batch_areductionasturiasart19bis

```catala
#[test]
declaration scope Test_BatchAReductionAsturiasArt19Bis_0:
  output result scope Batch_areductionasturiasart19bis.BatchAReductionAsturiasArt19Bis
scope Test_BatchAReductionAsturiasArt19Bis_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAReductionAsturiasArt19Bis_1:
  output result scope Batch_areductionasturiasart19bis.BatchAReductionAsturiasArt19Bis
scope Test_BatchAReductionAsturiasArt19Bis_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchAReductionAsturiasArt19Bis_2:
  output result scope Batch_areductionasturiasart19bis.BatchAReductionAsturiasArt19Bis
scope Test_BatchAReductionAsturiasArt19Bis_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.24
```

```catala
#[test]
declaration scope Test_BatchAReductionAsturiasArt19Bis_3:
  output result scope Batch_areductionasturiasart19bis.BatchAReductionAsturiasArt19Bis
scope Test_BatchAReductionAsturiasArt19Bis_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $110.00
```

```catala
#[test]
declaration scope Test_BatchAReductionAsturiasArt19Bis_4:
  output result scope Batch_areductionasturiasart19bis.BatchAReductionAsturiasArt19Bis
scope Test_BatchAReductionAsturiasArt19Bis_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
