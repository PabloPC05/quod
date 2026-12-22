> Using Batch_erentalincomerelief

```catala
#[test]
declaration scope Oracle_BatchERentalIncomeRelief_1:
  output result scope Batch_erentalincomerelief.BatchERentalIncomeRelief

scope Oracle_BatchERentalIncomeRelief_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchERentalIncomeRelief_2:
  output result scope Batch_erentalincomerelief.BatchERentalIncomeRelief

scope Oracle_BatchERentalIncomeRelief_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchERentalIncomeRelief_3:
  output result scope Batch_erentalincomerelief.BatchERentalIncomeRelief

scope Oracle_BatchERentalIncomeRelief_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $49.39

#[test]
declaration scope Oracle_BatchERentalIncomeRelief_4:
  output result scope Batch_erentalincomerelief.BatchERentalIncomeRelief

scope Oracle_BatchERentalIncomeRelief_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $40.00

#[test]
declaration scope Oracle_BatchERentalIncomeRelief_5:
  output result scope Batch_erentalincomerelief.BatchERentalIncomeRelief

scope Oracle_BatchERentalIncomeRelief_5:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
