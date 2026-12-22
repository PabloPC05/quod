> Using Batch_achargearagonart1213

```catala
#[test]
declaration scope Test_BatchAChargeAragonArt1213_0:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213
scope Test_BatchAChargeAragonArt1213_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAChargeAragonArt1213_1:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213
scope Test_BatchAChargeAragonArt1213_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchAChargeAragonArt1213_2:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213
scope Test_BatchAChargeAragonArt1213_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.04
```

```catala
#[test]
declaration scope Test_BatchAChargeAragonArt1213_3:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213
scope Test_BatchAChargeAragonArt1213_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $3.33
```

```catala
#[test]
declaration scope Test_BatchAChargeAragonArt1213_4:
  output result scope Batch_achargearagonart1213.BatchAChargeAragonArt1213
scope Test_BatchAChargeAragonArt1213_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
