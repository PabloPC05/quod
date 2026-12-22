> Using Batch_dinaccuratereturnfine

```catala
#[test]
declaration scope Oracle_BatchDInaccurateReturnFine_1:
  output result scope Batch_dinaccuratereturnfine.BatchDInaccurateReturnFine

scope Oracle_BatchDInaccurateReturnFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $150.00

#[test]
declaration scope Oracle_BatchDInaccurateReturnFine_2:
  output result scope Batch_dinaccuratereturnfine.BatchDInaccurateReturnFine

scope Oracle_BatchDInaccurateReturnFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
