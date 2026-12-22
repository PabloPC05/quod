> Using Balears_guarantee_rate

# Pruebas de CCAA_ILLES_BALEARS:2026:art-16

```catala
#[test]
declaration scope Test_BalearsGuaranteeRate_1:
  output result scope Balears_guarantee_rate.BalearsGuaranteeRate

scope Test_BalearsGuaranteeRate_1:
  definition result.security_creation equals true
  definition result.security_cancellation equals false
  definition result.beneficiary_sgr equals true
  definition result.registered_in_balears equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.001

#[test]
declaration scope Test_BalearsGuaranteeRate_2:
  output result scope Balears_guarantee_rate.BalearsGuaranteeRate

scope Test_BalearsGuaranteeRate_2:
  definition result.security_creation equals false
  definition result.security_cancellation equals true
  definition result.beneficiary_sgr equals true
  definition result.registered_in_balears equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.001

#[test]
declaration scope Test_BalearsGuaranteeRate_3:
  output result scope Balears_guarantee_rate.BalearsGuaranteeRate

scope Test_BalearsGuaranteeRate_3:
  definition result.security_creation equals false
  definition result.security_cancellation equals false
  definition result.beneficiary_sgr equals true
  definition result.registered_in_balears equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsGuaranteeRate_4:
  output result scope Balears_guarantee_rate.BalearsGuaranteeRate

scope Test_BalearsGuaranteeRate_4:
  definition result.security_creation equals true
  definition result.security_cancellation equals false
  definition result.beneficiary_sgr equals false
  definition result.registered_in_balears equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsGuaranteeRate_5:
  output result scope Balears_guarantee_rate.BalearsGuaranteeRate

scope Test_BalearsGuaranteeRate_5:
  definition result.security_creation equals true
  definition result.security_cancellation equals false
  definition result.beneficiary_sgr equals true
  definition result.registered_in_balears equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsGuaranteeRate_6:
  output result scope Balears_guarantee_rate.BalearsGuaranteeRate

scope Test_BalearsGuaranteeRate_6:
  definition result.security_creation equals false
  definition result.security_cancellation equals true
  definition result.beneficiary_sgr equals true
  definition result.registered_in_balears equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsGuaranteeRate_7:
  output result scope Balears_guarantee_rate.BalearsGuaranteeRate

scope Test_BalearsGuaranteeRate_7:
  definition result.security_creation equals false
  definition result.security_cancellation equals true
  definition result.beneficiary_sgr equals false
  definition result.registered_in_balears equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
