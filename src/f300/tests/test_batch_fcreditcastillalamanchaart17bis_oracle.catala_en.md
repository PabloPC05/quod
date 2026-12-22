> Using Batch_fcreditcastillalamanchaart17bis

```catala
#[test]
declaration scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_1:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis

scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_2:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis

scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_3:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis

scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $117.30

#[test]
declaration scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_4:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis

scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $95.00

#[test]
declaration scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_5:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis

scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_5:
  definition result.eligible_amount equals $0.09
  definition result.conditions_met equals true
  assertion result.amount = $0.09

#[test]
declaration scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_6:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis

scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_6:
  definition result.eligible_amount equals $0.10
  definition result.conditions_met equals true
  assertion result.amount = $0.10

#[test]
declaration scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_7:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis

scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_7:
  definition result.eligible_amount equals $0.11
  definition result.conditions_met equals true
  assertion result.amount = $0.10

#[test]
declaration scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_8:
  output result scope Batch_fcreditcastillalamanchaart17bis.BatchFCreditCastillaLaManchaArt17Bis

scope Oracle_BatchFCreditCastillaLaManchaArt17Bis_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
