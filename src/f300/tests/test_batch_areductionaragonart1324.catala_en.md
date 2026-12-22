> Using Batch_areductionaragonart1324

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1324_0:
  output result scope Batch_areductionaragonart1324.BatchAReductionAragonArt1324
scope Test_BatchAReductionAragonArt1324_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1324_1:
  output result scope Batch_areductionaragonart1324.BatchAReductionAragonArt1324
scope Test_BatchAReductionAragonArt1324_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1324_2:
  output result scope Batch_areductionaragonart1324.BatchAReductionAragonArt1324
scope Test_BatchAReductionAragonArt1324_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.24
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1324_3:
  output result scope Batch_areductionaragonart1324.BatchAReductionAragonArt1324
scope Test_BatchAReductionAragonArt1324_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $110.00
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1324_4:
  output result scope Batch_areductionaragonart1324.BatchAReductionAragonArt1324
scope Test_BatchAReductionAragonArt1324_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
