> Using Batch_fcreditcastillalamanchaart23

```catala
#[test]
declaration scope Test_BatchFCreditCastillaLaManchaArt23_0:
  output result scope Batch_fcreditcastillalamanchaart23.BatchFCreditCastillaLaManchaArt23
scope Test_BatchFCreditCastillaLaManchaArt23_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFCreditCastillaLaManchaArt23_1:
  output result scope Batch_fcreditcastillalamanchaart23.BatchFCreditCastillaLaManchaArt23
scope Test_BatchFCreditCastillaLaManchaArt23_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFCreditCastillaLaManchaArt23_2:
  output result scope Batch_fcreditcastillalamanchaart23.BatchFCreditCastillaLaManchaArt23
scope Test_BatchFCreditCastillaLaManchaArt23_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.25
```

```catala
#[test]
declaration scope Test_BatchFCreditCastillaLaManchaArt23_3:
  output result scope Batch_fcreditcastillalamanchaart23.BatchFCreditCastillaLaManchaArt23
scope Test_BatchFCreditCastillaLaManchaArt23_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $111.11
```

```catala
#[test]
declaration scope Test_BatchFCreditCastillaLaManchaArt23_4:
  output result scope Batch_fcreditcastillalamanchaart23.BatchFCreditCastillaLaManchaArt23
scope Test_BatchFCreditCastillaLaManchaArt23_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
