> Using Balears_vat_waiver_rate

# Pruebas de CCAA_ILLES_BALEARS:2026:art-19

```catala
#[test]
declaration scope Test_BalearsVatWaiverRate_1:
  output result scope Balears_vat_waiver_rate.BalearsVatWaiverRate

scope Test_BalearsVatWaiverRate_1:
  definition result.notarial_document equals true
  definition result.vat_waiver_under_20_two equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.025

#[test]
declaration scope Test_BalearsVatWaiverRate_2:
  output result scope Balears_vat_waiver_rate.BalearsVatWaiverRate

scope Test_BalearsVatWaiverRate_2:
  definition result.notarial_document equals false
  definition result.vat_waiver_under_20_two equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsVatWaiverRate_3:
  output result scope Balears_vat_waiver_rate.BalearsVatWaiverRate

scope Test_BalearsVatWaiverRate_3:
  definition result.notarial_document equals true
  definition result.vat_waiver_under_20_two equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsVatWaiverRate_4:
  output result scope Balears_vat_waiver_rate.BalearsVatWaiverRate

scope Test_BalearsVatWaiverRate_4:
  definition result.notarial_document equals false
  definition result.vat_waiver_under_20_two equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
