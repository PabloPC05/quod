> Using Batch_acreditaragonart1215

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1215_0:
  output result scope Batch_acreditaragonart1215.BatchACreditAragonArt1215
scope Test_BatchACreditAragonArt1215_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1215_1:
  output result scope Batch_acreditaragonart1215.BatchACreditAragonArt1215
scope Test_BatchACreditAragonArt1215_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1215_2:
  output result scope Batch_acreditaragonart1215.BatchACreditAragonArt1215
scope Test_BatchACreditAragonArt1215_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.63
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1215_3:
  output result scope Batch_acreditaragonart1215.BatchACreditAragonArt1215
scope Test_BatchACreditAragonArt1215_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $55.56
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt1215_4:
  output result scope Batch_acreditaragonart1215.BatchACreditAragonArt1215
scope Test_BatchACreditAragonArt1215_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
