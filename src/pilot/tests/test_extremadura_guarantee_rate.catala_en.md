> Using Extremadura_guarantee_rate

# Pruebas de CCAA_EXTREMADURA:2026:art-48

```catala
#[test]
declaration scope Test_ExtremaduraGuaranteeRate_1:
  output result scope Extremadura_guarantee_rate.ExtremaduraGuaranteeRate

scope Test_ExtremaduraGuaranteeRate_1:
  definition result.notarial_document equals true
  definition result.creation equals true
  definition result.cancellation equals false
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.activity_in_extremadura equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.001

#[test]
declaration scope Test_ExtremaduraGuaranteeRate_2:
  output result scope Extremadura_guarantee_rate.ExtremaduraGuaranteeRate

scope Test_ExtremaduraGuaranteeRate_2:
  definition result.notarial_document equals true
  definition result.creation equals false
  definition result.cancellation equals true
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.activity_in_extremadura equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.001

#[test]
declaration scope Test_ExtremaduraGuaranteeRate_3:
  output result scope Extremadura_guarantee_rate.ExtremaduraGuaranteeRate

scope Test_ExtremaduraGuaranteeRate_3:
  definition result.notarial_document equals false
  definition result.creation equals true
  definition result.cancellation equals false
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.activity_in_extremadura equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraGuaranteeRate_4:
  output result scope Extremadura_guarantee_rate.ExtremaduraGuaranteeRate

scope Test_ExtremaduraGuaranteeRate_4:
  definition result.notarial_document equals true
  definition result.creation equals false
  definition result.cancellation equals false
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.activity_in_extremadura equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraGuaranteeRate_5:
  output result scope Extremadura_guarantee_rate.ExtremaduraGuaranteeRate

scope Test_ExtremaduraGuaranteeRate_5:
  definition result.notarial_document equals true
  definition result.creation equals true
  definition result.cancellation equals false
  definition result.real_security_right equals false
  definition result.taxpayer_guarantee_society equals true
  definition result.activity_in_extremadura equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraGuaranteeRate_6:
  output result scope Extremadura_guarantee_rate.ExtremaduraGuaranteeRate

scope Test_ExtremaduraGuaranteeRate_6:
  definition result.notarial_document equals true
  definition result.creation equals true
  definition result.cancellation equals false
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals false
  definition result.activity_in_extremadura equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraGuaranteeRate_7:
  output result scope Extremadura_guarantee_rate.ExtremaduraGuaranteeRate

scope Test_ExtremaduraGuaranteeRate_7:
  definition result.notarial_document equals true
  definition result.creation equals true
  definition result.cancellation equals false
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.activity_in_extremadura equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraGuaranteeRate_8:
  output result scope Extremadura_guarantee_rate.ExtremaduraGuaranteeRate

scope Test_ExtremaduraGuaranteeRate_8:
  definition result.notarial_document equals true
  definition result.creation equals false
  definition result.cancellation equals true
  definition result.real_security_right equals true
  definition result.taxpayer_guarantee_society equals true
  definition result.activity_in_extremadura equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraGuaranteeRate_9:
  output result scope Extremadura_guarantee_rate.ExtremaduraGuaranteeRate

scope Test_ExtremaduraGuaranteeRate_9:
  definition result.notarial_document equals false
  definition result.creation equals false
  definition result.cancellation equals false
  definition result.real_security_right equals false
  definition result.taxpayer_guarantee_society equals false
  definition result.activity_in_extremadura equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
