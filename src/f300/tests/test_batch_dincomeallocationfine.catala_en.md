> Using Batch_dincomeallocationfine

```catala
#[test]
declaration scope Test_BatchDIncomeAllocationFine_0:
  output result scope Batch_dincomeallocationfine.BatchDIncomeAllocationFine
scope Test_BatchDIncomeAllocationFine_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchDIncomeAllocationFine_1:
  output result scope Batch_dincomeallocationfine.BatchDIncomeAllocationFine
scope Test_BatchDIncomeAllocationFine_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchDIncomeAllocationFine_2:
  output result scope Batch_dincomeallocationfine.BatchDIncomeAllocationFine
scope Test_BatchDIncomeAllocationFine_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.50
```

```catala
#[test]
declaration scope Test_BatchDIncomeAllocationFine_3:
  output result scope Batch_dincomeallocationfine.BatchDIncomeAllocationFine
scope Test_BatchDIncomeAllocationFine_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $44.44
```

```catala
#[test]
declaration scope Test_BatchDIncomeAllocationFine_4:
  output result scope Batch_dincomeallocationfine.BatchDIncomeAllocationFine
scope Test_BatchDIncomeAllocationFine_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
