> Using Fifty_rentaltransfer

```catala
#[test]
declaration scope OracleFiftyRentalTransferCase1:
  result scope Fifty_rentaltransfer.FiftyRentalTransfer

scope OracleFiftyRentalTransferCase1:
  definition result.taxable_base equals $12,345.67
  definition result.lease equals true
  assertion result.tax_amount = $61.73

#[test]
declaration scope OracleFiftyRentalTransferCase2:
  result scope Fifty_rentaltransfer.FiftyRentalTransfer

scope OracleFiftyRentalTransferCase2:
  definition result.taxable_base equals $12,345.67
  definition result.lease equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyRentalTransferCase3:
  result scope Fifty_rentaltransfer.FiftyRentalTransfer

scope OracleFiftyRentalTransferCase3:
  definition result.taxable_base equals $0.00
  definition result.lease equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyRentalTransferCase4:
  result scope Fifty_rentaltransfer.FiftyRentalTransfer

scope OracleFiftyRentalTransferCase4:
  definition result.taxable_base equals $0.01
  definition result.lease equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyRentalTransferCase5:
  result scope Fifty_rentaltransfer.FiftyRentalTransfer

scope OracleFiftyRentalTransferCase5:
  definition result.taxable_base equals $0.99
  definition result.lease equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyRentalTransferCase6:
  result scope Fifty_rentaltransfer.FiftyRentalTransfer

scope OracleFiftyRentalTransferCase6:
  definition result.taxable_base equals $1.00
  definition result.lease equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyRentalTransferCase7:
  result scope Fifty_rentaltransfer.FiftyRentalTransfer

scope OracleFiftyRentalTransferCase7:
  definition result.taxable_base equals $1.01
  definition result.lease equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyRentalTransferCase8:
  result scope Fifty_rentaltransfer.FiftyRentalTransfer

scope OracleFiftyRentalTransferCase8:
  definition result.taxable_base equals $100.00
  definition result.lease equals true
  assertion result.tax_amount = $0.50

```
