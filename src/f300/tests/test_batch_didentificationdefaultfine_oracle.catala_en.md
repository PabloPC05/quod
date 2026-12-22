> Using Batch_didentificationdefaultfine

```catala
#[test]
declaration scope Oracle_BatchDIdentificationDefaultFine_1:
  output result scope Batch_didentificationdefaultfine.BatchDIdentificationDefaultFine

scope Oracle_BatchDIdentificationDefaultFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $150.00

#[test]
declaration scope Oracle_BatchDIdentificationDefaultFine_2:
  output result scope Batch_didentificationdefaultfine.BatchDIdentificationDefaultFine

scope Oracle_BatchDIdentificationDefaultFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
