> Using Batch_bordinarycessationbenefit

```catala
#[test]
declaration scope Oracle_BatchBOrdinaryCessationBenefit_1:
  output result scope Batch_bordinarycessationbenefit.BatchBOrdinaryCessationBenefit

scope Oracle_BatchBOrdinaryCessationBenefit_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBOrdinaryCessationBenefit_2:
  output result scope Batch_bordinarycessationbenefit.BatchBOrdinaryCessationBenefit

scope Oracle_BatchBOrdinaryCessationBenefit_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchBOrdinaryCessationBenefit_3:
  output result scope Batch_bordinarycessationbenefit.BatchBOrdinaryCessationBenefit

scope Oracle_BatchBOrdinaryCessationBenefit_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $86.43

#[test]
declaration scope Oracle_BatchBOrdinaryCessationBenefit_4:
  output result scope Batch_bordinarycessationbenefit.BatchBOrdinaryCessationBenefit

scope Oracle_BatchBOrdinaryCessationBenefit_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $70.00

#[test]
declaration scope Oracle_BatchBOrdinaryCessationBenefit_5:
  output result scope Batch_bordinarycessationbenefit.BatchBOrdinaryCessationBenefit

scope Oracle_BatchBOrdinaryCessationBenefit_5:
  definition result.eligible_amount equals $0.04
  definition result.conditions_met equals true
  assertion result.amount = $0.03

#[test]
declaration scope Oracle_BatchBOrdinaryCessationBenefit_6:
  output result scope Batch_bordinarycessationbenefit.BatchBOrdinaryCessationBenefit

scope Oracle_BatchBOrdinaryCessationBenefit_6:
  definition result.eligible_amount equals $0.05
  definition result.conditions_met equals true
  assertion result.amount = $0.04

#[test]
declaration scope Oracle_BatchBOrdinaryCessationBenefit_7:
  output result scope Batch_bordinarycessationbenefit.BatchBOrdinaryCessationBenefit

scope Oracle_BatchBOrdinaryCessationBenefit_7:
  definition result.eligible_amount equals $0.06
  definition result.conditions_met equals true
  assertion result.amount = $0.04

#[test]
declaration scope Oracle_BatchBOrdinaryCessationBenefit_8:
  output result scope Batch_bordinarycessationbenefit.BatchBOrdinaryCessationBenefit

scope Oracle_BatchBOrdinaryCessationBenefit_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
