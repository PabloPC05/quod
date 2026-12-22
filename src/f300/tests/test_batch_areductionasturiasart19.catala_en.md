> Using Batch_areductionasturiasart19

```catala
#[test]
declaration scope Test_BatchAReductionAsturiasArt19_0:
  output result scope Batch_areductionasturiasart19.BatchAReductionAsturiasArt19
scope Test_BatchAReductionAsturiasArt19_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAReductionAsturiasArt19_1:
  output result scope Batch_areductionasturiasart19.BatchAReductionAsturiasArt19
scope Test_BatchAReductionAsturiasArt19_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAReductionAsturiasArt19_2:
  output result scope Batch_areductionasturiasart19.BatchAReductionAsturiasArt19
scope Test_BatchAReductionAsturiasArt19_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.05
```

```catala
#[test]
declaration scope Test_BatchAReductionAsturiasArt19_3:
  output result scope Batch_areductionasturiasart19.BatchAReductionAsturiasArt19
scope Test_BatchAReductionAsturiasArt19_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $4.44
```

```catala
#[test]
declaration scope Test_BatchAReductionAsturiasArt19_4:
  output result scope Batch_areductionasturiasart19.BatchAReductionAsturiasArt19
scope Test_BatchAReductionAsturiasArt19_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
