> Using Aplusasturiasdocuments

```catala
#[test]
declaration scope Oracle_AplusAsturiasDocuments_1:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Oracle_AplusAsturiasDocuments_1:
  definition result.taxable_base equals $0.00
  definition result.tax_rate equals 0.0100
  assertion result.tax_charge = $0.00

#[test]
declaration scope Oracle_AplusAsturiasDocuments_2:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Oracle_AplusAsturiasDocuments_2:
  definition result.taxable_base equals $0.01
  definition result.tax_rate equals 0.0100
  assertion result.tax_charge = $0.00

#[test]
declaration scope Oracle_AplusAsturiasDocuments_3:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Oracle_AplusAsturiasDocuments_3:
  definition result.taxable_base equals $0.49
  definition result.tax_rate equals 0.0100
  assertion result.tax_charge = $0.00

#[test]
declaration scope Oracle_AplusAsturiasDocuments_4:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Oracle_AplusAsturiasDocuments_4:
  definition result.taxable_base equals $0.50
  definition result.tax_rate equals 0.0100
  assertion result.tax_charge = $0.01

#[test]
declaration scope Oracle_AplusAsturiasDocuments_5:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Oracle_AplusAsturiasDocuments_5:
  definition result.taxable_base equals $0.51
  definition result.tax_rate equals 0.0100
  assertion result.tax_charge = $0.01

#[test]
declaration scope Oracle_AplusAsturiasDocuments_6:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Oracle_AplusAsturiasDocuments_6:
  definition result.taxable_base equals $12345.67
  definition result.tax_rate equals 0.0100
  assertion result.tax_charge = $123.46

#[test]
declaration scope Oracle_AplusAsturiasDocuments_7:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Oracle_AplusAsturiasDocuments_7:
  definition result.taxable_base equals $100.00
  definition result.tax_rate equals 0.0150
  assertion result.tax_charge = $1.50
```
