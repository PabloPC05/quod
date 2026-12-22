> Using Batch_esymbolicbenefit

```catala
#[test]
declaration scope Oracle_BatchESymbolicBenefit_1:
  output result scope Batch_esymbolicbenefit.BatchESymbolicBenefit

scope Oracle_BatchESymbolicBenefit_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchESymbolicBenefit_2:
  output result scope Batch_esymbolicbenefit.BatchESymbolicBenefit

scope Oracle_BatchESymbolicBenefit_2:
  definition result.measure equals 14.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchESymbolicBenefit_3:
  output result scope Batch_esymbolicbenefit.BatchESymbolicBenefit

scope Oracle_BatchESymbolicBenefit_3:
  definition result.measure equals 15.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchESymbolicBenefit_4:
  output result scope Batch_esymbolicbenefit.BatchESymbolicBenefit

scope Oracle_BatchESymbolicBenefit_4:
  definition result.measure equals 15.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchESymbolicBenefit_5:
  output result scope Batch_esymbolicbenefit.BatchESymbolicBenefit

scope Oracle_BatchESymbolicBenefit_5:
  definition result.measure equals 0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
