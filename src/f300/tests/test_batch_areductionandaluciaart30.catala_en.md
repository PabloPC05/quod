> Using Batch_areductionandaluciaart30

```catala
#[test]
declaration scope Test_BatchAReductionAndaluciaArt30_0:
  output result scope Batch_areductionandaluciaart30.BatchAReductionAndaluciaArt30
scope Test_BatchAReductionAndaluciaArt30_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAReductionAndaluciaArt30_1:
  output result scope Batch_areductionandaluciaart30.BatchAReductionAndaluciaArt30
scope Test_BatchAReductionAndaluciaArt30_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchAReductionAndaluciaArt30_2:
  output result scope Batch_areductionandaluciaart30.BatchAReductionAndaluciaArt30
scope Test_BatchAReductionAndaluciaArt30_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.24
```

```catala
#[test]
declaration scope Test_BatchAReductionAndaluciaArt30_3:
  output result scope Batch_areductionandaluciaart30.BatchAReductionAndaluciaArt30
scope Test_BatchAReductionAndaluciaArt30_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $110.00
```

```catala
#[test]
declaration scope Test_BatchAReductionAndaluciaArt30_4:
  output result scope Batch_areductionandaluciaart30.BatchAReductionAndaluciaArt30
scope Test_BatchAReductionAndaluciaArt30_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
