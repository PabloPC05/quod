> Using Batch_acreditaragonart12210

```catala
#[test]
declaration scope Test_BatchACreditAragonArt12210_0:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210
scope Test_BatchACreditAragonArt12210_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt12210_1:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210
scope Test_BatchACreditAragonArt12210_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt12210_2:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210
scope Test_BatchACreditAragonArt12210_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.38
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt12210_3:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210
scope Test_BatchACreditAragonArt12210_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $33.33
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt12210_4:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210
scope Test_BatchACreditAragonArt12210_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
