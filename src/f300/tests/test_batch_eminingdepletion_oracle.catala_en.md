> Using Batch_eminingdepletion

```catala
#[test]
declaration scope Oracle_BatchEMiningDepletion_1:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion

scope Oracle_BatchEMiningDepletion_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchEMiningDepletion_2:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion

scope Oracle_BatchEMiningDepletion_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchEMiningDepletion_3:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion

scope Oracle_BatchEMiningDepletion_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $37.04

#[test]
declaration scope Oracle_BatchEMiningDepletion_4:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion

scope Oracle_BatchEMiningDepletion_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $30.00

#[test]
declaration scope Oracle_BatchEMiningDepletion_5:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion

scope Oracle_BatchEMiningDepletion_5:
  definition result.eligible_amount equals $0.04
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchEMiningDepletion_6:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion

scope Oracle_BatchEMiningDepletion_6:
  definition result.eligible_amount equals $0.05
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchEMiningDepletion_7:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion

scope Oracle_BatchEMiningDepletion_7:
  definition result.eligible_amount equals $0.06
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchEMiningDepletion_8:
  output result scope Batch_eminingdepletion.BatchEMiningDepletion

scope Oracle_BatchEMiningDepletion_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
