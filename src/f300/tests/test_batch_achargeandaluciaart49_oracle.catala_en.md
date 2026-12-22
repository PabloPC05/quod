> Using Batch_achargeandaluciaart49

```catala
#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt49_1:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49

scope Oracle_BatchAChargeAndaluciaArt49_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt49_2:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49

scope Oracle_BatchAChargeAndaluciaArt49_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt49_3:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49

scope Oracle_BatchAChargeAndaluciaArt49_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $1.48

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt49_4:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49

scope Oracle_BatchAChargeAndaluciaArt49_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $1.20

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt49_5:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49

scope Oracle_BatchAChargeAndaluciaArt49_5:
  definition result.eligible_amount equals $1.24
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt49_6:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49

scope Oracle_BatchAChargeAndaluciaArt49_6:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt49_7:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49

scope Oracle_BatchAChargeAndaluciaArt49_7:
  definition result.eligible_amount equals $1.26
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt49_8:
  output result scope Batch_achargeandaluciaart49.BatchAChargeAndaluciaArt49

scope Oracle_BatchAChargeAndaluciaArt49_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
