> Using Fifty_rentaltransfer

```catala
#[test]
declaration scope Test_FiftyRentalTransfer_0:
  output result scope Fifty_rentaltransfer.FiftyRentalTransfer
scope Test_FiftyRentalTransfer_0:
  definition result.taxable_base equals $0.00
  definition result.lease equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyRentalTransfer_1:
  output result scope Fifty_rentaltransfer.FiftyRentalTransfer
scope Test_FiftyRentalTransfer_1:
  definition result.taxable_base equals $0.01
  definition result.lease equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyRentalTransfer_2:
  output result scope Fifty_rentaltransfer.FiftyRentalTransfer
scope Test_FiftyRentalTransfer_2:
  definition result.taxable_base equals $100.50
  definition result.lease equals true
  assertion result.tax_amount = $0.50
```

```catala
#[test]
declaration scope Test_FiftyRentalTransfer_3:
  output result scope Fifty_rentaltransfer.FiftyRentalTransfer
scope Test_FiftyRentalTransfer_3:
  definition result.taxable_base equals $1,234.56
  definition result.lease equals true
  assertion result.tax_amount = $6.17
```

```catala
#[test]
declaration scope Test_FiftyRentalTransfer_4:
  output result scope Fifty_rentaltransfer.FiftyRentalTransfer
scope Test_FiftyRentalTransfer_4:
  definition result.taxable_base equals $100.00
  definition result.lease equals false
  assertion result.tax_amount = $0.00
```
