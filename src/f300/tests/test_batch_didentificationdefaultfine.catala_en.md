> Using Batch_didentificationdefaultfine

```catala
#[test]
declaration scope Test_BatchDIdentificationDefaultFine_0:
  output result scope Batch_didentificationdefaultfine.BatchDIdentificationDefaultFine
scope Test_BatchDIdentificationDefaultFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $150.00
```

```catala
#[test]
declaration scope Test_BatchDIdentificationDefaultFine_1:
  output result scope Batch_didentificationdefaultfine.BatchDIdentificationDefaultFine
scope Test_BatchDIdentificationDefaultFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
