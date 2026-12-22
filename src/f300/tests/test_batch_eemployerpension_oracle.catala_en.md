> Using Batch_eemployerpension

```catala
#[test]
declaration scope Oracle_BatchEEmployerPension_1:
  output result scope Batch_eemployerpension.BatchEEmployerPension

scope Oracle_BatchEEmployerPension_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchEEmployerPension_2:
  output result scope Batch_eemployerpension.BatchEEmployerPension

scope Oracle_BatchEEmployerPension_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchEEmployerPension_3:
  output result scope Batch_eemployerpension.BatchEEmployerPension

scope Oracle_BatchEEmployerPension_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $12.35

#[test]
declaration scope Oracle_BatchEEmployerPension_4:
  output result scope Batch_eemployerpension.BatchEEmployerPension

scope Oracle_BatchEEmployerPension_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $10.00

#[test]
declaration scope Oracle_BatchEEmployerPension_5:
  output result scope Batch_eemployerpension.BatchEEmployerPension

scope Oracle_BatchEEmployerPension_5:
  definition result.eligible_amount equals $0.04
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchEEmployerPension_6:
  output result scope Batch_eemployerpension.BatchEEmployerPension

scope Oracle_BatchEEmployerPension_6:
  definition result.eligible_amount equals $0.05
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchEEmployerPension_7:
  output result scope Batch_eemployerpension.BatchEEmployerPension

scope Oracle_BatchEEmployerPension_7:
  definition result.eligible_amount equals $0.06
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchEEmployerPension_8:
  output result scope Batch_eemployerpension.BatchEEmployerPension

scope Oracle_BatchEEmployerPension_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
