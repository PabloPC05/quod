> Using Batch_fcreditcanariasart26sexies

```catala
#[test]
declaration scope Test_BatchFCreditCanariasArt26Sexies_0:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies
scope Test_BatchFCreditCanariasArt26Sexies_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFCreditCanariasArt26Sexies_1:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies
scope Test_BatchFCreditCanariasArt26Sexies_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFCreditCanariasArt26Sexies_2:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies
scope Test_BatchFCreditCanariasArt26Sexies_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.25
```

```catala
#[test]
declaration scope Test_BatchFCreditCanariasArt26Sexies_3:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies
scope Test_BatchFCreditCanariasArt26Sexies_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $111.00
```

```catala
#[test]
declaration scope Test_BatchFCreditCanariasArt26Sexies_4:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies
scope Test_BatchFCreditCanariasArt26Sexies_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
