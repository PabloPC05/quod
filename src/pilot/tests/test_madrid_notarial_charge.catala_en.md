> Using Madrid_notarial_charge

# Pruebas de CCAA_MADRID:2026:art-31

```catala
#[test]
declaration scope Test_MadridNotarialCharge_0:
  output result scope Madrid_notarial_charge.MadridNotarialCharge

scope Test_MadridNotarialCharge_0:
  definition result.taxable_base equals $0.00
  definition result.applicable_rate equals 0.015
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_MadridNotarialCharge_1:
  output result scope Madrid_notarial_charge.MadridNotarialCharge

scope Test_MadridNotarialCharge_1:
  definition result.taxable_base equals $1000.00
  definition result.applicable_rate equals 0.001
  assertion result.tax_charge = $1.00

#[test]
declaration scope Test_MadridNotarialCharge_2:
  output result scope Madrid_notarial_charge.MadridNotarialCharge

scope Test_MadridNotarialCharge_2:
  definition result.taxable_base equals $100000.00
  definition result.applicable_rate equals 0.015
  assertion result.tax_charge = $1500.00

#[test]
declaration scope Test_MadridNotarialCharge_3:
  output result scope Madrid_notarial_charge.MadridNotarialCharge

scope Test_MadridNotarialCharge_3:
  definition result.taxable_base equals $200000.00
  definition result.applicable_rate equals 0.0075
  assertion result.tax_charge = $1500.00

#[test]
declaration scope Test_MadridNotarialCharge_4:
  output result scope Madrid_notarial_charge.MadridNotarialCharge

scope Test_MadridNotarialCharge_4:
  definition result.taxable_base equals $102.00
  definition result.applicable_rate equals 0.015
  assertion result.tax_charge = $1.53
```
