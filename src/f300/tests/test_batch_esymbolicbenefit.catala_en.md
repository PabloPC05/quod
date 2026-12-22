> Using Batch_esymbolicbenefit

```catala
#[test]
declaration scope Test_BatchESymbolicBenefit_0:
  output result scope Batch_esymbolicbenefit.BatchESymbolicBenefit
scope Test_BatchESymbolicBenefit_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchESymbolicBenefit_1:
  output result scope Batch_esymbolicbenefit.BatchESymbolicBenefit
scope Test_BatchESymbolicBenefit_1:
  definition result.measure equals 14.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchESymbolicBenefit_2:
  output result scope Batch_esymbolicbenefit.BatchESymbolicBenefit
scope Test_BatchESymbolicBenefit_2:
  definition result.measure equals 15.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchESymbolicBenefit_3:
  output result scope Batch_esymbolicbenefit.BatchESymbolicBenefit
scope Test_BatchESymbolicBenefit_3:
  definition result.measure equals 15.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchESymbolicBenefit_4:
  output result scope Batch_esymbolicbenefit.BatchESymbolicBenefit
scope Test_BatchESymbolicBenefit_4:
  definition result.measure equals 15.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
