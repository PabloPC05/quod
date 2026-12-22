> Using Batch_fcreditcanariasart35

```catala
#[test]
declaration scope Test_BatchFCreditCanariasArt35_0:
  output result scope Batch_fcreditcanariasart35.BatchFCreditCanariasArt35
scope Test_BatchFCreditCanariasArt35_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFCreditCanariasArt35_1:
  output result scope Batch_fcreditcanariasart35.BatchFCreditCanariasArt35
scope Test_BatchFCreditCanariasArt35_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFCreditCanariasArt35_2:
  output result scope Batch_fcreditcanariasart35.BatchFCreditCanariasArt35
scope Test_BatchFCreditCanariasArt35_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.25
```

```catala
#[test]
declaration scope Test_BatchFCreditCanariasArt35_3:
  output result scope Batch_fcreditcanariasart35.BatchFCreditCanariasArt35
scope Test_BatchFCreditCanariasArt35_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $22.22
```

```catala
#[test]
declaration scope Test_BatchFCreditCanariasArt35_4:
  output result scope Batch_fcreditcanariasart35.BatchFCreditCanariasArt35
scope Test_BatchFCreditCanariasArt35_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
