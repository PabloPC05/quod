> Using Batch_dinaccuratereturnfine

```catala
#[test]
declaration scope Test_BatchDInaccurateReturnFine_0:
  output result scope Batch_dinaccuratereturnfine.BatchDInaccurateReturnFine
scope Test_BatchDInaccurateReturnFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $150.00
```

```catala
#[test]
declaration scope Test_BatchDInaccurateReturnFine_1:
  output result scope Batch_dinaccuratereturnfine.BatchDInaccurateReturnFine
scope Test_BatchDInaccurateReturnFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
