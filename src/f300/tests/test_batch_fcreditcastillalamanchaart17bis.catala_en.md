> Using Batch_fcreditcastillalamanchaart17bis

```catala
#[test]
declaration scope Test_BatchFCreditCastillaLaManchaArt17Bis_0:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis
scope Test_BatchFCreditCastillaLaManchaArt17Bis_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFCreditCastillaLaManchaArt17Bis_1:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis
scope Test_BatchFCreditCastillaLaManchaArt17Bis_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFCreditCastillaLaManchaArt17Bis_2:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis
scope Test_BatchFCreditCastillaLaManchaArt17Bis_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.19
```

```catala
#[test]
declaration scope Test_BatchFCreditCastillaLaManchaArt17Bis_3:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis
scope Test_BatchFCreditCastillaLaManchaArt17Bis_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $105.55
```

```catala
#[test]
declaration scope Test_BatchFCreditCastillaLaManchaArt17Bis_4:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis
scope Test_BatchFCreditCastillaLaManchaArt17Bis_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
