> Using Batch_dcreditallocationfine

```catala
#[test]
declaration scope Test_BatchDCreditAllocationFine_0:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine
scope Test_BatchDCreditAllocationFine_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchDCreditAllocationFine_1:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine
scope Test_BatchDCreditAllocationFine_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchDCreditAllocationFine_2:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine
scope Test_BatchDCreditAllocationFine_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.94
```

```catala
#[test]
declaration scope Test_BatchDCreditAllocationFine_3:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine
scope Test_BatchDCreditAllocationFine_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $83.33
```

```catala
#[test]
declaration scope Test_BatchDCreditAllocationFine_4:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine
scope Test_BatchDCreditAllocationFine_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
