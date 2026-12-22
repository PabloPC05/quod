> Using Batch_achargeandaluciaart44

```catala
#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt44_1:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44

scope Oracle_BatchAChargeAndaluciaArt44_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt44_2:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44

scope Oracle_BatchAChargeAndaluciaArt44_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt44_3:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44

scope Oracle_BatchAChargeAndaluciaArt44_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $2.47

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt44_4:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44

scope Oracle_BatchAChargeAndaluciaArt44_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $2.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt44_5:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44

scope Oracle_BatchAChargeAndaluciaArt44_5:
  definition result.eligible_amount equals $0.24
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt44_6:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44

scope Oracle_BatchAChargeAndaluciaArt44_6:
  definition result.eligible_amount equals $0.25
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt44_7:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44

scope Oracle_BatchAChargeAndaluciaArt44_7:
  definition result.eligible_amount equals $0.26
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchAChargeAndaluciaArt44_8:
  output result scope Batch_achargeandaluciaart44.BatchAChargeAndaluciaArt44

scope Oracle_BatchAChargeAndaluciaArt44_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
