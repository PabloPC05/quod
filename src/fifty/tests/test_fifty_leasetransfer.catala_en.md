> Using Fifty_leasetransfer

```catala
#[test]
declaration scope Test_FiftyLeaseTransfer_0:
  output result scope Fifty_leasetransfer.FiftyLeaseTransfer
scope Test_FiftyLeaseTransfer_0:
  definition result.taxable_base equals $0.00
  definition result.lease equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyLeaseTransfer_1:
  output result scope Fifty_leasetransfer.FiftyLeaseTransfer
scope Test_FiftyLeaseTransfer_1:
  definition result.taxable_base equals $0.01
  definition result.lease equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyLeaseTransfer_2:
  output result scope Fifty_leasetransfer.FiftyLeaseTransfer
scope Test_FiftyLeaseTransfer_2:
  definition result.taxable_base equals $100.50
  definition result.lease equals true
  assertion result.tax_amount = $0.30
```

```catala
#[test]
declaration scope Test_FiftyLeaseTransfer_3:
  output result scope Fifty_leasetransfer.FiftyLeaseTransfer
scope Test_FiftyLeaseTransfer_3:
  definition result.taxable_base equals $1,234.56
  definition result.lease equals true
  assertion result.tax_amount = $3.70
```

```catala
#[test]
declaration scope Test_FiftyLeaseTransfer_4:
  output result scope Fifty_leasetransfer.FiftyLeaseTransfer
scope Test_FiftyLeaseTransfer_4:
  definition result.taxable_base equals $100.00
  definition result.lease equals false
  assertion result.tax_amount = $0.00
```
