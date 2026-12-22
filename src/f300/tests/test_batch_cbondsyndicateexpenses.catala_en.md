> Using Batch_cbondsyndicateexpenses

```catala
#[test]
declaration scope Test_BatchCBondSyndicateExpenses_0:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses
scope Test_BatchCBondSyndicateExpenses_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchCBondSyndicateExpenses_1:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses
scope Test_BatchCBondSyndicateExpenses_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchCBondSyndicateExpenses_2:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses
scope Test_BatchCBondSyndicateExpenses_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.03
```

```catala
#[test]
declaration scope Test_BatchCBondSyndicateExpenses_3:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses
scope Test_BatchCBondSyndicateExpenses_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $2.22
```

```catala
#[test]
declaration scope Test_BatchCBondSyndicateExpenses_4:
  output result scope Batch_cbondsyndicateexpenses.BatchCBondSyndicateExpenses
scope Test_BatchCBondSyndicateExpenses_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
