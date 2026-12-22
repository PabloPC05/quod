> Using Madrid_transfer_charge

# Pruebas de CCAA_MADRID:2026:art-27

```catala
#[test]
declaration scope Test_MadridTransferCharge_0:
  output result scope Madrid_transfer_charge.MadridTransferCharge

scope Test_MadridTransferCharge_0:
  definition result.taxable_base equals $0.00
  definition result.applicable_rate equals 0.06
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_MadridTransferCharge_1:
  output result scope Madrid_transfer_charge.MadridTransferCharge

scope Test_MadridTransferCharge_1:
  definition result.taxable_base equals $100.00
  definition result.applicable_rate equals 0.06
  assertion result.tax_charge = $6.00

#[test]
declaration scope Test_MadridTransferCharge_2:
  output result scope Madrid_transfer_charge.MadridTransferCharge

scope Test_MadridTransferCharge_2:
  definition result.taxable_base equals $150000.00
  definition result.applicable_rate equals 0.04
  assertion result.tax_charge = $6000.00

#[test]
declaration scope Test_MadridTransferCharge_3:
  output result scope Madrid_transfer_charge.MadridTransferCharge

scope Test_MadridTransferCharge_3:
  definition result.taxable_base equals $200000.00
  definition result.applicable_rate equals 0.02
  assertion result.tax_charge = $4000.00

#[test]
declaration scope Test_MadridTransferCharge_4:
  output result scope Madrid_transfer_charge.MadridTransferCharge

scope Test_MadridTransferCharge_4:
  definition result.taxable_base equals $100.50
  definition result.applicable_rate equals 0.06
  assertion result.tax_charge = $6.03
```
