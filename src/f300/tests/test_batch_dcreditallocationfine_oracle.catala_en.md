> Using Batch_dcreditallocationfine

```catala
#[test]
declaration scope Oracle_BatchDCreditAllocationFine_1:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine

scope Oracle_BatchDCreditAllocationFine_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchDCreditAllocationFine_2:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine

scope Oracle_BatchDCreditAllocationFine_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchDCreditAllocationFine_3:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine

scope Oracle_BatchDCreditAllocationFine_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $92.60

#[test]
declaration scope Oracle_BatchDCreditAllocationFine_4:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine

scope Oracle_BatchDCreditAllocationFine_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $75.00

#[test]
declaration scope Oracle_BatchDCreditAllocationFine_5:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine

scope Oracle_BatchDCreditAllocationFine_5:
  definition result.eligible_amount equals $0.02
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchDCreditAllocationFine_6:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine

scope Oracle_BatchDCreditAllocationFine_6:
  definition result.eligible_amount equals $0.03
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchDCreditAllocationFine_7:
  output result scope Batch_dcreditallocationfine.BatchDCreditAllocationFine

scope Oracle_BatchDCreditAllocationFine_7:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
