> Using Batch_fcreditcantabriaart15

```catala
#[test]
declaration scope Test_BatchFCreditCantabriaArt15_0:
  output result scope Batch_fcreditcantabriaart15.BatchFCreditCantabriaArt15
scope Test_BatchFCreditCantabriaArt15_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFCreditCantabriaArt15_1:
  output result scope Batch_fcreditcantabriaart15.BatchFCreditCantabriaArt15
scope Test_BatchFCreditCantabriaArt15_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFCreditCantabriaArt15_2:
  output result scope Batch_fcreditcantabriaart15.BatchFCreditCantabriaArt15
scope Test_BatchFCreditCantabriaArt15_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.24
```

```catala
#[test]
declaration scope Test_BatchFCreditCantabriaArt15_3:
  output result scope Batch_fcreditcantabriaart15.BatchFCreditCantabriaArt15
scope Test_BatchFCreditCantabriaArt15_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $110.00
```

```catala
#[test]
declaration scope Test_BatchFCreditCantabriaArt15_4:
  output result scope Batch_fcreditcantabriaart15.BatchFCreditCantabriaArt15
scope Test_BatchFCreditCantabriaArt15_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
