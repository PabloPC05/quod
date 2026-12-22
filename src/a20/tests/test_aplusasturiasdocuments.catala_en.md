> Using Aplusasturiasdocuments

# Pruebas públicas AplusAsturiasDocuments

```catala
#[test]
declaration scope Check_AplusAsturiasDocuments_0:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Check_AplusAsturiasDocuments_0:
  definition result.taxable_base equals $0.00
  definition result.tax_rate equals 0.01
  assertion result.tax_charge = $0.00

#[test]
declaration scope Check_AplusAsturiasDocuments_1:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Check_AplusAsturiasDocuments_1:
  definition result.taxable_base equals $1,000.00
  definition result.tax_rate equals 0.015
  assertion result.tax_charge = $15.00

#[test]
declaration scope Check_AplusAsturiasDocuments_2:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Check_AplusAsturiasDocuments_2:
  definition result.taxable_base equals $2,500.00
  definition result.tax_rate equals 0.02
  assertion result.tax_charge = $50.00

#[test]
declaration scope Check_AplusAsturiasDocuments_3:
  output result scope Aplusasturiasdocuments.AplusAsturiasDocuments

scope Check_AplusAsturiasDocuments_3:
  definition result.taxable_base equals $1,000.00
  definition result.tax_rate equals 0.0
  assertion result.tax_charge = $0.00
```
