> Using Batch_fcreditcanariasart26sexies

```catala
#[test]
declaration scope Oracle_BatchFCreditCanariasArt26Sexies_1:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies

scope Oracle_BatchFCreditCanariasArt26Sexies_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFCreditCanariasArt26Sexies_2:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies

scope Oracle_BatchFCreditCanariasArt26Sexies_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFCreditCanariasArt26Sexies_3:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies

scope Oracle_BatchFCreditCanariasArt26Sexies_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $123.35

#[test]
declaration scope Oracle_BatchFCreditCanariasArt26Sexies_4:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies

scope Oracle_BatchFCreditCanariasArt26Sexies_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $99.90

#[test]
declaration scope Oracle_BatchFCreditCanariasArt26Sexies_5:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies

scope Oracle_BatchFCreditCanariasArt26Sexies_5:
  definition result.eligible_amount equals $4.99
  definition result.conditions_met equals true
  assertion result.amount = $4.99

#[test]
declaration scope Oracle_BatchFCreditCanariasArt26Sexies_6:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies

scope Oracle_BatchFCreditCanariasArt26Sexies_6:
  definition result.eligible_amount equals $5.00
  definition result.conditions_met equals true
  assertion result.amount = $5.00

#[test]
declaration scope Oracle_BatchFCreditCanariasArt26Sexies_7:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies

scope Oracle_BatchFCreditCanariasArt26Sexies_7:
  definition result.eligible_amount equals $5.01
  definition result.conditions_met equals true
  assertion result.amount = $5.00

#[test]
declaration scope Oracle_BatchFCreditCanariasArt26Sexies_8:
  output result scope Batch_fcreditcanariasart26sexies.BatchFCreditCanariasArt26Sexies

scope Oracle_BatchFCreditCanariasArt26Sexies_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
