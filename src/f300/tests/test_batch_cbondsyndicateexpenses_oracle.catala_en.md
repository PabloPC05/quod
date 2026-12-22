> Using Batch_cbondsyndicateexpenses

```catala
#[test]
declaration scope Oracle_BatchCBondSyndicateExpenses_1:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses

scope Oracle_BatchCBondSyndicateExpenses_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchCBondSyndicateExpenses_2:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses

scope Oracle_BatchCBondSyndicateExpenses_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchCBondSyndicateExpenses_3:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses

scope Oracle_BatchCBondSyndicateExpenses_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $2.47

#[test]
declaration scope Oracle_BatchCBondSyndicateExpenses_4:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses

scope Oracle_BatchCBondSyndicateExpenses_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $2.00

#[test]
declaration scope Oracle_BatchCBondSyndicateExpenses_5:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses

scope Oracle_BatchCBondSyndicateExpenses_5:
  definition result.eligible_amount equals $0.24
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchCBondSyndicateExpenses_6:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses

scope Oracle_BatchCBondSyndicateExpenses_6:
  definition result.eligible_amount equals $0.25
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchCBondSyndicateExpenses_7:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses

scope Oracle_BatchCBondSyndicateExpenses_7:
  definition result.eligible_amount equals $0.26
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchCBondSyndicateExpenses_8:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses

scope Oracle_BatchCBondSyndicateExpenses_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
