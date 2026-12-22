> Using Batch_eimportsales

```catala
#[test]
declaration scope Test_BatchEImportSales_0:
  output result scope Batch_eimportsales.BatchEImportSales
scope Test_BatchEImportSales_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEImportSales_1:
  output result scope Batch_eimportsales.BatchEImportSales
scope Test_BatchEImportSales_1:
  definition result.measure equals $149.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEImportSales_2:
  output result scope Batch_eimportsales.BatchEImportSales
scope Test_BatchEImportSales_2:
  definition result.measure equals $150.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEImportSales_3:
  output result scope Batch_eimportsales.BatchEImportSales
scope Test_BatchEImportSales_3:
  definition result.measure equals $150.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEImportSales_4:
  output result scope Batch_eimportsales.BatchEImportSales
scope Test_BatchEImportSales_4:
  definition result.measure equals $150.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
