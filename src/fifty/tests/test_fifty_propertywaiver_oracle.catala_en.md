> Using Fifty_propertywaiver

```catala
#[test]
declaration scope OracleFiftyPropertyWaiverCase1:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase1:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $185.19

#[test]
declaration scope OracleFiftyPropertyWaiverCase2:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase2:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPropertyWaiverCase3:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase3:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPropertyWaiverCase4:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase4:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPropertyWaiverCase5:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase5:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPropertyWaiverCase6:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase6:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPropertyWaiverCase7:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase7:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPropertyWaiverCase8:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase8:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPropertyWaiverCase9:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase9:
  definition result.taxable_base equals $0.00
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPropertyWaiverCase10:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase10:
  definition result.taxable_base equals $0.01
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPropertyWaiverCase11:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase11:
  definition result.taxable_base equals $0.99
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyPropertyWaiverCase12:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase12:
  definition result.taxable_base equals $1.00
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.02

#[test]
declaration scope OracleFiftyPropertyWaiverCase13:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase13:
  definition result.taxable_base equals $1.01
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.02

#[test]
declaration scope OracleFiftyPropertyWaiverCase14:
  result scope Fifty_propertywaiver.FiftyPropertyWaiver

scope OracleFiftyPropertyWaiverCase14:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $1.50

```
