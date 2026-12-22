> Using Batch_dobstructiondefaultfine

```catala
#[test]
declaration scope Test_BatchDObstructionDefaultFine_0:
  output result scope Batch_dobstructiondefaultfine.BatchDObstructionDefaultFine
scope Test_BatchDObstructionDefaultFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $150.00
```

```catala
#[test]
declaration scope Test_BatchDObstructionDefaultFine_1:
  output result scope Batch_dobstructiondefaultfine.BatchDObstructionDefaultFine
scope Test_BatchDObstructionDefaultFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
