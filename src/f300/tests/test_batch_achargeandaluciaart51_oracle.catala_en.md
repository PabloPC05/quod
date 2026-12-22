> Using Batch_achargeandaluciaart51

```catala
#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt51_1:
  output result scope Batch_achargeandaluciaart51.BatchAChargeAndaluciaArt51

scope Oracle_BatchAChargeAndaluciaArt51_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt51_2:
  output result scope Batch_achargeandaluciaart51.BatchAChargeAndaluciaArt51

scope Oracle_BatchAChargeAndaluciaArt51_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt51_3:
  output result scope Batch_achargeandaluciaart51.BatchAChargeAndaluciaArt51

scope Oracle_BatchAChargeAndaluciaArt51_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $0.12

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt51_4:
  output result scope Batch_achargeandaluciaart51.BatchAChargeAndaluciaArt51

scope Oracle_BatchAChargeAndaluciaArt51_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $0.10

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt51_5:
  output result scope Batch_achargeandaluciaart51.BatchAChargeAndaluciaArt51

scope Oracle_BatchAChargeAndaluciaArt51_5:
  definition result.eligible_amount equals $4.99
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt51_6:
  output result scope Batch_achargeandaluciaart51.BatchAChargeAndaluciaArt51

scope Oracle_BatchAChargeAndaluciaArt51_6:
  definition result.eligible_amount equals $5.00
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt51_7:
  output result scope Batch_achargeandaluciaart51.BatchAChargeAndaluciaArt51

scope Oracle_BatchAChargeAndaluciaArt51_7:
  definition result.eligible_amount equals $5.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt51_8:
  output result scope Batch_achargeandaluciaart51.BatchAChargeAndaluciaArt51

scope Oracle_BatchAChargeAndaluciaArt51_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
