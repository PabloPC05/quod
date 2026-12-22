> Using Batch_eresearchexpense

```catala
#[test]
declaration scope Oracle_BatchEResearchExpense_1:
  output result scope Batch_eresearchexpense.BatchEResearchExpense

scope Oracle_BatchEResearchExpense_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchEResearchExpense_2:
  output result scope Batch_eresearchexpense.BatchEResearchExpense

scope Oracle_BatchEResearchExpense_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchEResearchExpense_3:
  output result scope Batch_eresearchexpense.BatchEResearchExpense

scope Oracle_BatchEResearchExpense_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $30.87

#[test]
declaration scope Oracle_BatchEResearchExpense_4:
  output result scope Batch_eresearchexpense.BatchEResearchExpense

scope Oracle_BatchEResearchExpense_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $25.00

#[test]
declaration scope Oracle_BatchEResearchExpense_5:
  output result scope Batch_eresearchexpense.BatchEResearchExpense

scope Oracle_BatchEResearchExpense_5:
  definition result.eligible_amount equals $0.02
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchEResearchExpense_6:
  output result scope Batch_eresearchexpense.BatchEResearchExpense

scope Oracle_BatchEResearchExpense_6:
  definition result.eligible_amount equals $0.03
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchEResearchExpense_7:
  output result scope Batch_eresearchexpense.BatchEResearchExpense

scope Oracle_BatchEResearchExpense_7:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
