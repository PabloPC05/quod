> Using Batch_areductionaragonart1315

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1315_0:
  output result scope Batch_areductionaragonart1315.BatchAReductionAragonArt1315
scope Test_BatchAReductionAragonArt1315_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1315_1:
  output result scope Batch_areductionaragonart1315.BatchAReductionAragonArt1315
scope Test_BatchAReductionAragonArt1315_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1315_2:
  output result scope Batch_areductionaragonart1315.BatchAReductionAragonArt1315
scope Test_BatchAReductionAragonArt1315_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.25
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1315_3:
  output result scope Batch_areductionaragonart1315.BatchAReductionAragonArt1315
scope Test_BatchAReductionAragonArt1315_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $111.11
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1315_4:
  output result scope Batch_areductionaragonart1315.BatchAReductionAragonArt1315
scope Test_BatchAReductionAragonArt1315_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
