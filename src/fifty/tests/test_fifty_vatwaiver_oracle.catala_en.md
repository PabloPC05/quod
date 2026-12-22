> Using Fifty_vatwaiver

```catala
#[test]
declaration scope OracleFiftyVatWaiverCase1:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase1:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $370.37

#[test]
declaration scope OracleFiftyVatWaiverCase2:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase2:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVatWaiverCase3:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase3:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVatWaiverCase4:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase4:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVatWaiverCase5:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase5:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVatWaiverCase6:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase6:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVatWaiverCase7:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase7:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVatWaiverCase8:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase8:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVatWaiverCase9:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase9:
  definition result.taxable_base equals $0.00
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVatWaiverCase10:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase10:
  definition result.taxable_base equals $0.01
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVatWaiverCase11:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase11:
  definition result.taxable_base equals $0.49
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyVatWaiverCase12:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase12:
  definition result.taxable_base equals $0.50
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.02

#[test]
declaration scope OracleFiftyVatWaiverCase13:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase13:
  definition result.taxable_base equals $0.51
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.02

#[test]
declaration scope OracleFiftyVatWaiverCase14:
  result scope Fifty_vatwaiver.FiftyVatWaiver

scope OracleFiftyVatWaiverCase14:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $3.00

```
