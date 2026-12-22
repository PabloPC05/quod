> Using Batch_eimportpayment

```catala
#[test]
declaration scope Test_BatchEImportPayment_0:
  output result scope Batch_eimportpayment.BatchEImportPayment
scope Test_BatchEImportPayment_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEImportPayment_1:
  output result scope Batch_eimportpayment.BatchEImportPayment
scope Test_BatchEImportPayment_1:
  definition result.measure equals $149.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEImportPayment_2:
  output result scope Batch_eimportpayment.BatchEImportPayment
scope Test_BatchEImportPayment_2:
  definition result.measure equals $150.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEImportPayment_3:
  output result scope Batch_eimportpayment.BatchEImportPayment
scope Test_BatchEImportPayment_3:
  definition result.measure equals $150.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEImportPayment_4:
  output result scope Batch_eimportpayment.BatchEImportPayment
scope Test_BatchEImportPayment_4:
  definition result.measure equals $150.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
