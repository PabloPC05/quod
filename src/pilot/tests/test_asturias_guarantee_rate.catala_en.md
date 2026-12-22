> Using Asturias_guarantee_rate

# Pruebas de CCAA_ASTURIAS:2026:art-39

```catala
#[test]
declaration scope Test_AsturiasGuaranteeRate_1:
  output result scope Asturias_guarantee_rate.AsturiasGuaranteeRate

scope Test_AsturiasGuaranteeRate_1:
  definition result.notarial_document equals true
  definition result.creation equals true
  definition result.cancellation equals false
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.registered_office_asturias equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.001

#[test]
declaration scope Test_AsturiasGuaranteeRate_2:
  output result scope Asturias_guarantee_rate.AsturiasGuaranteeRate

scope Test_AsturiasGuaranteeRate_2:
  definition result.notarial_document equals true
  definition result.creation equals false
  definition result.cancellation equals true
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.registered_office_asturias equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.001

#[test]
declaration scope Test_AsturiasGuaranteeRate_3:
  output result scope Asturias_guarantee_rate.AsturiasGuaranteeRate

scope Test_AsturiasGuaranteeRate_3:
  definition result.notarial_document equals false
  definition result.creation equals true
  definition result.cancellation equals false
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.registered_office_asturias equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasGuaranteeRate_4:
  output result scope Asturias_guarantee_rate.AsturiasGuaranteeRate

scope Test_AsturiasGuaranteeRate_4:
  definition result.notarial_document equals true
  definition result.creation equals false
  definition result.cancellation equals false
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.registered_office_asturias equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasGuaranteeRate_5:
  output result scope Asturias_guarantee_rate.AsturiasGuaranteeRate

scope Test_AsturiasGuaranteeRate_5:
  definition result.notarial_document equals true
  definition result.creation equals true
  definition result.cancellation equals false
  definition result.real_security_right equals false
  definition result.taxpayer_guarantee_society equals true
  definition result.registered_office_asturias equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasGuaranteeRate_6:
  output result scope Asturias_guarantee_rate.AsturiasGuaranteeRate

scope Test_AsturiasGuaranteeRate_6:
  definition result.notarial_document equals true
  definition result.creation equals true
  definition result.cancellation equals false
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals false
  definition result.registered_office_asturias equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasGuaranteeRate_7:
  output result scope Asturias_guarantee_rate.AsturiasGuaranteeRate

scope Test_AsturiasGuaranteeRate_7:
  definition result.notarial_document equals true
  definition result.creation equals true
  definition result.cancellation equals false
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.registered_office_asturias equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasGuaranteeRate_8:
  output result scope Asturias_guarantee_rate.AsturiasGuaranteeRate

scope Test_AsturiasGuaranteeRate_8:
  definition result.notarial_document equals true
  definition result.creation equals false
  definition result.cancellation equals true
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.registered_office_asturias equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasGuaranteeRate_9:
  output result scope Asturias_guarantee_rate.AsturiasGuaranteeRate

scope Test_AsturiasGuaranteeRate_9:
  definition result.notarial_document equals false
  definition result.creation equals false
  definition result.cancellation equals false
  definition result.real_security_right equals false
  definition result.taxpayer_guarantee_society equals false
  definition result.registered_office_asturias equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
