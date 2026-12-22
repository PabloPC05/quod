> Using Batch_binitialunemploymentbenefit

```catala
#[test]
declaration scope Oracle_BatchBInitialUnemploymentBenefit_1:
  output result scope Batch_binitialunemploymentbenefit.BatchBInitialUnemploymentBenefit

scope Oracle_BatchBInitialUnemploymentBenefit_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBInitialUnemploymentBenefit_2:
  output result scope Batch_binitialunemploymentbenefit.BatchBInitialUnemploymentBenefit

scope Oracle_BatchBInitialUnemploymentBenefit_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchBInitialUnemploymentBenefit_3:
  output result scope Batch_binitialunemploymentbenefit.BatchBInitialUnemploymentBenefit

scope Oracle_BatchBInitialUnemploymentBenefit_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $86.43

#[test]
declaration scope Oracle_BatchBInitialUnemploymentBenefit_4:
  output result scope Batch_binitialunemploymentbenefit.BatchBInitialUnemploymentBenefit

scope Oracle_BatchBInitialUnemploymentBenefit_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $70.00

#[test]
declaration scope Oracle_BatchBInitialUnemploymentBenefit_5:
  output result scope Batch_binitialunemploymentbenefit.BatchBInitialUnemploymentBenefit

scope Oracle_BatchBInitialUnemploymentBenefit_5:
  definition result.eligible_amount equals $0.04
  definition result.conditions_met equals true
  assertion result.amount = $0.03

#[test]
declaration scope Oracle_BatchBInitialUnemploymentBenefit_6:
  output result scope Batch_binitialunemploymentbenefit.BatchBInitialUnemploymentBenefit

scope Oracle_BatchBInitialUnemploymentBenefit_6:
  definition result.eligible_amount equals $0.05
  definition result.conditions_met equals true
  assertion result.amount = $0.04

#[test]
declaration scope Oracle_BatchBInitialUnemploymentBenefit_7:
  output result scope Batch_binitialunemploymentbenefit.BatchBInitialUnemploymentBenefit

scope Oracle_BatchBInitialUnemploymentBenefit_7:
  definition result.eligible_amount equals $0.06
  definition result.conditions_met equals true
  assertion result.amount = $0.04

#[test]
declaration scope Oracle_BatchBInitialUnemploymentBenefit_8:
  output result scope Batch_binitialunemploymentbenefit.BatchBInitialUnemploymentBenefit

scope Oracle_BatchBInitialUnemploymentBenefit_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
