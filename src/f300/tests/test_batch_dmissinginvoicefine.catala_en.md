> Using Batch_dmissinginvoicefine

```catala
#[test]
declaration scope Test_BatchDMissingInvoiceFine_0:
  output result scope Batch_dmissinginvoicefine.BatchDMissingInvoiceFine
scope Test_BatchDMissingInvoiceFine_0:
  definition result.conditions_met equals true
  assertion result.amount = $300.00
```

```catala
#[test]
declaration scope Test_BatchDMissingInvoiceFine_1:
  output result scope Batch_dmissinginvoicefine.BatchDMissingInvoiceFine
scope Test_BatchDMissingInvoiceFine_1:
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
