> Using Leon_transfer_charge

# Pruebas de CCAA_CASTILLA_Y_LEON:2026:art-23

```catala
#[test]
declaration scope Test_LeonTransferCharge_1:
  output result scope Leon_transfer_charge.LeonTransferCharge

scope Test_LeonTransferCharge_1:
  definition result.regional_revenue equals true
  definition result.onerous_transfer equals true
  definition result.documented_act equals false
  definition result.commercial_document equals false
  definition result.taxable_base equals $1,000.00
  definition result.applicable_rate equals 0.08
  assertion result.applicable = true
  assertion result.tax_charge = $80.00

#[test]
declaration scope Test_LeonTransferCharge_2:
  output result scope Leon_transfer_charge.LeonTransferCharge

scope Test_LeonTransferCharge_2:
  definition result.regional_revenue equals true
  definition result.onerous_transfer equals false
  definition result.documented_act equals true
  definition result.commercial_document equals false
  definition result.taxable_base equals $1,000.00
  definition result.applicable_rate equals 0.015
  assertion result.applicable = true
  assertion result.tax_charge = $15.00

#[test]
declaration scope Test_LeonTransferCharge_3:
  output result scope Leon_transfer_charge.LeonTransferCharge

scope Test_LeonTransferCharge_3:
  definition result.regional_revenue equals true
  definition result.onerous_transfer equals false
  definition result.documented_act equals true
  definition result.commercial_document equals true
  definition result.taxable_base equals $1,000.00
  definition result.applicable_rate equals 0.01
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_LeonTransferCharge_4:
  output result scope Leon_transfer_charge.LeonTransferCharge

scope Test_LeonTransferCharge_4:
  definition result.regional_revenue equals false
  definition result.onerous_transfer equals true
  definition result.documented_act equals false
  definition result.commercial_document equals false
  definition result.taxable_base equals $500.00
  definition result.applicable_rate equals 0.08
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_LeonTransferCharge_5:
  output result scope Leon_transfer_charge.LeonTransferCharge

scope Test_LeonTransferCharge_5:
  definition result.regional_revenue equals false
  definition result.onerous_transfer equals false
  definition result.documented_act equals true
  definition result.commercial_document equals false
  definition result.taxable_base equals $500.00
  definition result.applicable_rate equals 0.015
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_LeonTransferCharge_6:
  output result scope Leon_transfer_charge.LeonTransferCharge

scope Test_LeonTransferCharge_6:
  definition result.regional_revenue equals true
  definition result.onerous_transfer equals false
  definition result.documented_act equals false
  definition result.commercial_document equals false
  definition result.taxable_base equals $200.00
  definition result.applicable_rate equals 0.01
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_LeonTransferCharge_7:
  output result scope Leon_transfer_charge.LeonTransferCharge

scope Test_LeonTransferCharge_7:
  definition result.regional_revenue equals true
  definition result.onerous_transfer equals true
  definition result.documented_act equals false
  definition result.commercial_document equals false
  definition result.taxable_base equals $0.00
  definition result.applicable_rate equals 0.05
  assertion result.applicable = true
  assertion result.tax_charge = $0.00
```
