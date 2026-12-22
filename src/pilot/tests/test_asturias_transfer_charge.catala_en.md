> Using Asturias_transfer_charge

# Pruebas de CCAA_ASTURIAS:2026:art-25

```catala
#[test]
declaration scope Test_AsturiasTransferCharge_1:
  output result scope Asturias_transfer_charge.AsturiasTransferCharge

scope Test_AsturiasTransferCharge_1:
  definition result.liquidable_base equals $0.00
  definition result.applicable_rate equals 0.08
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AsturiasTransferCharge_2:
  output result scope Asturias_transfer_charge.AsturiasTransferCharge

scope Test_AsturiasTransferCharge_2:
  definition result.liquidable_base equals $1,000.00
  definition result.applicable_rate equals 0.08
  assertion result.tax_charge = $80.00

#[test]
declaration scope Test_AsturiasTransferCharge_3:
  output result scope Asturias_transfer_charge.AsturiasTransferCharge

scope Test_AsturiasTransferCharge_3:
  definition result.liquidable_base equals $1,000.00
  definition result.applicable_rate equals 0.03
  assertion result.tax_charge = $30.00

#[test]
declaration scope Test_AsturiasTransferCharge_4:
  output result scope Asturias_transfer_charge.AsturiasTransferCharge

scope Test_AsturiasTransferCharge_4:
  definition result.liquidable_base equals $250.00
  definition result.applicable_rate equals 0.1
  assertion result.tax_charge = $25.00

#[test]
declaration scope Test_AsturiasTransferCharge_5:
  output result scope Asturias_transfer_charge.AsturiasTransferCharge

scope Test_AsturiasTransferCharge_5:
  definition result.liquidable_base equals $100.50
  definition result.applicable_rate equals 0.08
  assertion result.tax_charge = $8.04
```
