> Using Batch_cacquisitionagreementterm

```catala
#[test]
declaration scope Test_BatchCAcquisitionAgreementTerm_0:
  output result scope Batch_cacquisitionagreementterm.BatchCAcquisitionAgreementTerm
scope Test_BatchCAcquisitionAgreementTerm_0:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCAcquisitionAgreementTerm_1:
  output result scope Batch_cacquisitionagreementterm.BatchCAcquisitionAgreementTerm
scope Test_BatchCAcquisitionAgreementTerm_1:
  definition result.measure equals 35
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCAcquisitionAgreementTerm_2:
  output result scope Batch_cacquisitionagreementterm.BatchCAcquisitionAgreementTerm
scope Test_BatchCAcquisitionAgreementTerm_2:
  definition result.measure equals 36
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCAcquisitionAgreementTerm_3:
  output result scope Batch_cacquisitionagreementterm.BatchCAcquisitionAgreementTerm
scope Test_BatchCAcquisitionAgreementTerm_3:
  definition result.measure equals 37
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCAcquisitionAgreementTerm_4:
  output result scope Batch_cacquisitionagreementterm.BatchCAcquisitionAgreementTerm
scope Test_BatchCAcquisitionAgreementTerm_4:
  definition result.measure equals 37
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
