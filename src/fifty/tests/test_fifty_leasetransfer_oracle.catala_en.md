> Using Fifty_leasetransfer

```catala
#[test]
declaration scope OracleFiftyLeaseTransferCase1:
  result scope Fifty_leasetransfer.FiftyLeaseTransfer

scope OracleFiftyLeaseTransferCase1:
  definition result.taxable_base equals $12,345.67
  definition result.lease equals true
  assertion result.tax_amount = $37.04

#[test]
declaration scope OracleFiftyLeaseTransferCase2:
  result scope Fifty_leasetransfer.FiftyLeaseTransfer

scope OracleFiftyLeaseTransferCase2:
  definition result.taxable_base equals $12,345.67
  definition result.lease equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLeaseTransferCase3:
  result scope Fifty_leasetransfer.FiftyLeaseTransfer

scope OracleFiftyLeaseTransferCase3:
  definition result.taxable_base equals $0.00
  definition result.lease equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLeaseTransferCase4:
  result scope Fifty_leasetransfer.FiftyLeaseTransfer

scope OracleFiftyLeaseTransferCase4:
  definition result.taxable_base equals $0.01
  definition result.lease equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLeaseTransferCase5:
  result scope Fifty_leasetransfer.FiftyLeaseTransfer

scope OracleFiftyLeaseTransferCase5:
  definition result.taxable_base equals $4.99
  definition result.lease equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyLeaseTransferCase6:
  result scope Fifty_leasetransfer.FiftyLeaseTransfer

scope OracleFiftyLeaseTransferCase6:
  definition result.taxable_base equals $5.00
  definition result.lease equals true
  assertion result.tax_amount = $0.02

#[test]
declaration scope OracleFiftyLeaseTransferCase7:
  result scope Fifty_leasetransfer.FiftyLeaseTransfer

scope OracleFiftyLeaseTransferCase7:
  definition result.taxable_base equals $5.01
  definition result.lease equals true
  assertion result.tax_amount = $0.02

#[test]
declaration scope OracleFiftyLeaseTransferCase8:
  result scope Fifty_leasetransfer.FiftyLeaseTransfer

scope OracleFiftyLeaseTransferCase8:
  definition result.taxable_base equals $100.00
  definition result.lease equals true
  assertion result.tax_amount = $0.30

```
