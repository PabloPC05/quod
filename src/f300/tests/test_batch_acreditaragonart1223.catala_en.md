> Using Batch_acreditaragonart1223

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1223_0:
  output result scope Batch_acreditaragonart1223.BatchACreditAragonArt1223
scope Test_BatchACreditAragonArt1223_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1223_1:
  output result scope Batch_acreditaragonart1223.BatchACreditAragonArt1223
scope Test_BatchACreditAragonArt1223_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1223_2:
  output result scope Batch_acreditaragonart1223.BatchACreditAragonArt1223
scope Test_BatchACreditAragonArt1223_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.75
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1223_3:
  output result scope Batch_acreditaragonart1223.BatchACreditAragonArt1223
scope Test_BatchACreditAragonArt1223_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $66.67
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1223_4:
  output result scope Batch_acreditaragonart1223.BatchACreditAragonArt1223
scope Test_BatchACreditAragonArt1223_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
