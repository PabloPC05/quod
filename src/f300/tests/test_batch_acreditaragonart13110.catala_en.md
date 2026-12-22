> Using Batch_acreditaragonart13110

```catala
#[test]
declaration scope Test_BatchACreditAragonArt13110_0:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110
scope Test_BatchACreditAragonArt13110_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt13110_1:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110
scope Test_BatchACreditAragonArt13110_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt13110_2:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110
scope Test_BatchACreditAragonArt13110_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.81
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt13110_3:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110
scope Test_BatchACreditAragonArt13110_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $72.22
```

```catala
#[test]
declaration scope Test_BatchACreditAragonArt13110_4:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110
scope Test_BatchACreditAragonArt13110_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
