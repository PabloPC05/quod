> Using Batch_bsettlementpenalty

```catala
#[test]
declaration scope Oracle_BatchBSettlementPenalty_1:
  output result scope Batch_bsettlementpenalty.BatchBSettlementPenalty

scope Oracle_BatchBSettlementPenalty_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBSettlementPenalty_2:
  output result scope Batch_bsettlementpenalty.BatchBSettlementPenalty

scope Oracle_BatchBSettlementPenalty_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchBSettlementPenalty_3:
  output result scope Batch_bsettlementpenalty.BatchBSettlementPenalty

scope Oracle_BatchBSettlementPenalty_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $61.74

#[test]
declaration scope Oracle_BatchBSettlementPenalty_4:
  output result scope Batch_bsettlementpenalty.BatchBSettlementPenalty

scope Oracle_BatchBSettlementPenalty_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $50.00

#[test]
declaration scope Oracle_BatchBSettlementPenalty_5:
  output result scope Batch_bsettlementpenalty.BatchBSettlementPenalty

scope Oracle_BatchBSettlementPenalty_5:
  definition result.eligible_amount equals $0.02
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchBSettlementPenalty_6:
  output result scope Batch_bsettlementpenalty.BatchBSettlementPenalty

scope Oracle_BatchBSettlementPenalty_6:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
