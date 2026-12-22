> Using Batch_cbeneficiaryidentification

```catala
#[test]
declaration scope Test_BatchCBeneficiaryIdentification_0:
  output result scope Batch_cbeneficiaryidentification.BatchCBeneficiaryIdentification
scope Test_BatchCBeneficiaryIdentification_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCBeneficiaryIdentification_1:
  output result scope Batch_cbeneficiaryidentification.BatchCBeneficiaryIdentification
scope Test_BatchCBeneficiaryIdentification_1:
  definition result.measure equals 0.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCBeneficiaryIdentification_2:
  output result scope Batch_cbeneficiaryidentification.BatchCBeneficiaryIdentification
scope Test_BatchCBeneficiaryIdentification_2:
  definition result.measure equals 1.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCBeneficiaryIdentification_3:
  output result scope Batch_cbeneficiaryidentification.BatchCBeneficiaryIdentification
scope Test_BatchCBeneficiaryIdentification_3:
  definition result.measure equals 1.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCBeneficiaryIdentification_4:
  output result scope Batch_cbeneficiaryidentification.BatchCBeneficiaryIdentification
scope Test_BatchCBeneficiaryIdentification_4:
  definition result.measure equals 1.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
