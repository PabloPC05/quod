> Using Batch_areductionaragonart1328

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1328_0:
  output result scope Batch_areductionaragonart1328.BatchAReductionAragonArt1328
scope Test_BatchAReductionAragonArt1328_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1328_1:
  output result scope Batch_areductionaragonart1328.BatchAReductionAragonArt1328
scope Test_BatchAReductionAragonArt1328_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1328_2:
  output result scope Batch_areductionaragonart1328.BatchAReductionAragonArt1328
scope Test_BatchAReductionAragonArt1328_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.25
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1328_3:
  output result scope Batch_areductionaragonart1328.BatchAReductionAragonArt1328
scope Test_BatchAReductionAragonArt1328_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $111.11
```

```catala
#[test]
declaration scope Test_BatchAReductionAragonArt1328_4:
  output result scope Batch_areductionaragonart1328.BatchAReductionAragonArt1328
scope Test_BatchAReductionAragonArt1328_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
