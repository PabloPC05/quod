> Using Batch_fcreditasturiasart32sexies

```catala
#[test]
declaration scope Oracle_BatchFCreditAsturiasArt32Sexies_1:
  output result scope Batch_fcreditasturiasart32sexies.BatchFCreditAsturiasArt32Sexies

scope Oracle_BatchFCreditAsturiasArt32Sexies_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFCreditAsturiasArt32Sexies_2:
  output result scope Batch_fcreditasturiasart32sexies.BatchFCreditAsturiasArt32Sexies

scope Oracle_BatchFCreditAsturiasArt32Sexies_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFCreditAsturiasArt32Sexies_3:
  output result scope Batch_fcreditasturiasart32sexies.BatchFCreditAsturiasArt32Sexies

scope Oracle_BatchFCreditAsturiasArt32Sexies_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $123.47

#[test]
declaration scope Oracle_BatchFCreditAsturiasArt32Sexies_4:
  output result scope Batch_fcreditasturiasart32sexies.BatchFCreditAsturiasArt32Sexies

scope Oracle_BatchFCreditAsturiasArt32Sexies_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $100.00

#[test]
declaration scope Oracle_BatchFCreditAsturiasArt32Sexies_5:
  output result scope Batch_fcreditasturiasart32sexies.BatchFCreditAsturiasArt32Sexies

scope Oracle_BatchFCreditAsturiasArt32Sexies_5:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
