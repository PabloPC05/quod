> Using Batch_achargeandaluciaart43

```catala
#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt43_1:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43

scope Oracle_BatchAChargeAndaluciaArt43_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt43_2:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43

scope Oracle_BatchAChargeAndaluciaArt43_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt43_3:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43

scope Oracle_BatchAChargeAndaluciaArt43_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $7.41

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt43_4:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43

scope Oracle_BatchAChargeAndaluciaArt43_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $6.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt43_5:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43

scope Oracle_BatchAChargeAndaluciaArt43_5:
  definition result.eligible_amount equals $0.24
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt43_6:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43

scope Oracle_BatchAChargeAndaluciaArt43_6:
  definition result.eligible_amount equals $0.25
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt43_7:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43

scope Oracle_BatchAChargeAndaluciaArt43_7:
  definition result.eligible_amount equals $0.26
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt43_8:
  output result scope Batch_achargeandaluciaart43.BatchAChargeAndaluciaArt43

scope Oracle_BatchAChargeAndaluciaArt43_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
