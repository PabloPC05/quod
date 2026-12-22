> Using Fifty_vatwaiver

```catala
#[test]
declaration scope Test_FiftyVatWaiver_0:
  output result scope Fifty_vatwaiver.FiftyVatWaiver
scope Test_FiftyVatWaiver_0:
  definition result.taxable_base equals $0.00
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVatWaiver_1:
  output result scope Fifty_vatwaiver.FiftyVatWaiver
scope Test_FiftyVatWaiver_1:
  definition result.taxable_base equals $0.01
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVatWaiver_2:
  output result scope Fifty_vatwaiver.FiftyVatWaiver
scope Test_FiftyVatWaiver_2:
  definition result.taxable_base equals $100.50
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $3.02
```

```catala
#[test]
declaration scope Test_FiftyVatWaiver_3:
  output result scope Fifty_vatwaiver.FiftyVatWaiver
scope Test_FiftyVatWaiver_3:
  definition result.taxable_base equals $1,234.56
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  assertion result.tax_amount = $37.04
```

```catala
#[test]
declaration scope Test_FiftyVatWaiver_4:
  output result scope Fifty_vatwaiver.FiftyVatWaiver
scope Test_FiftyVatWaiver_4:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  assertion result.tax_amount = $0.00
```
