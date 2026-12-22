> Using Batch_dmissinginvoicefine

```catala
#[test]
declaration scope Oracle_BatchDMissingInvoiceFine_1:
  output result scope Batch_dmissinginvoicefine.BatchDMissingInvoiceFine

scope Oracle_BatchDMissingInvoiceFine_1:
  definition result.conditions_met equals true
  assertion result.amount = $300.00

#[test]
declaration scope Oracle_BatchDMissingInvoiceFine_2:
  output result scope Batch_dmissinginvoicefine.BatchDMissingInvoiceFine

scope Oracle_BatchDMissingInvoiceFine_2:
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
