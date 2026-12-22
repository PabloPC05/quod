> Using Batch_dobstructiondefaultfine

```catala
#[test]
declaration scope Oracle_BatchDObstructionDefaultFine_1:
  output result scope Batch_dobstructiondefaultfine.BatchDObstructionDefaultFine

scope Oracle_BatchDObstructionDefaultFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $150.00

#[test]
declaration scope Oracle_BatchDObstructionDefaultFine_2:
  output result scope Batch_dobstructiondefaultfine.BatchDObstructionDefaultFine

scope Oracle_BatchDObstructionDefaultFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
