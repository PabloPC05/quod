> Using Batch_acreditaragonart1214

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1214_0:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214
scope Test_BatchACreditAragonArt1214_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1214_1:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214
scope Test_BatchACreditAragonArt1214_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1214_2:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214
scope Test_BatchACreditAragonArt1214_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.16
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1214_3:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214
scope Test_BatchACreditAragonArt1214_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $13.89
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1214_4:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214
scope Test_BatchACreditAragonArt1214_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
