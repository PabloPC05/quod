> Using Batch_bfarmunemploymentcontribution

```catala
#[test]
declaration scope Oracle_BatchBFarmUnemploymentContribution_1:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution

scope Oracle_BatchBFarmUnemploymentContribution_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBFarmUnemploymentContribution_2:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution

scope Oracle_BatchBFarmUnemploymentContribution_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchBFarmUnemploymentContribution_3:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution

scope Oracle_BatchBFarmUnemploymentContribution_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $90.75

#[test]
declaration scope Oracle_BatchBFarmUnemploymentContribution_4:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution

scope Oracle_BatchBFarmUnemploymentContribution_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $73.50

#[test]
declaration scope Oracle_BatchBFarmUnemploymentContribution_5:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution

scope Oracle_BatchBFarmUnemploymentContribution_5:
  definition result.eligible_amount equals $0.99
  definition result.conditions_met equals true
  assertion result.amount = $0.73

#[test]
declaration scope Oracle_BatchBFarmUnemploymentContribution_6:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution

scope Oracle_BatchBFarmUnemploymentContribution_6:
  definition result.eligible_amount equals $1.00
  definition result.conditions_met equals true
  assertion result.amount = $0.74

#[test]
declaration scope Oracle_BatchBFarmUnemploymentContribution_7:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution

scope Oracle_BatchBFarmUnemploymentContribution_7:
  definition result.eligible_amount equals $1.01
  definition result.conditions_met equals true
  assertion result.amount = $0.74

#[test]
declaration scope Oracle_BatchBFarmUnemploymentContribution_8:
  output result scope Batch_bfarmunemploymentcontribution.BatchBFarmUnemploymentContribution

scope Oracle_BatchBFarmUnemploymentContribution_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
