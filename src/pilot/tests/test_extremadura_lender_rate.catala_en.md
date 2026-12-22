> Using Extremadura_lender_rate

# Pruebas de CCAA_EXTREMADURA:2026:art-49

```catala
#[test]
declaration scope Test_ExtremaduraLenderRate_1:
  output result scope Extremadura_lender_rate.ExtremaduraLenderRate

scope Test_ExtremaduraLenderRate_1:
  definition result.public_deed equals true
  definition result.loan equals true
  definition result.credit equals false
  definition result.mortgage equals true
  definition result.lender_is_taxpayer equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.02

#[test]
declaration scope Test_ExtremaduraLenderRate_2:
  output result scope Extremadura_lender_rate.ExtremaduraLenderRate

scope Test_ExtremaduraLenderRate_2:
  definition result.public_deed equals true
  definition result.loan equals false
  definition result.credit equals true
  definition result.mortgage equals true
  definition result.lender_is_taxpayer equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.02

#[test]
declaration scope Test_ExtremaduraLenderRate_3:
  output result scope Extremadura_lender_rate.ExtremaduraLenderRate

scope Test_ExtremaduraLenderRate_3:
  definition result.public_deed equals false
  definition result.loan equals true
  definition result.credit equals false
  definition result.mortgage equals true
  definition result.lender_is_taxpayer equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraLenderRate_4:
  output result scope Extremadura_lender_rate.ExtremaduraLenderRate

scope Test_ExtremaduraLenderRate_4:
  definition result.public_deed equals true
  definition result.loan equals false
  definition result.credit equals false
  definition result.mortgage equals true
  definition result.lender_is_taxpayer equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraLenderRate_5:
  output result scope Extremadura_lender_rate.ExtremaduraLenderRate

scope Test_ExtremaduraLenderRate_5:
  definition result.public_deed equals true
  definition result.loan equals true
  definition result.credit equals false
  definition result.mortgage equals false
  definition result.lender_is_taxpayer equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraLenderRate_6:
  output result scope Extremadura_lender_rate.ExtremaduraLenderRate

scope Test_ExtremaduraLenderRate_6:
  definition result.public_deed equals true
  definition result.loan equals true
  definition result.credit equals false
  definition result.mortgage equals true
  definition result.lender_is_taxpayer equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraLenderRate_7:
  output result scope Extremadura_lender_rate.ExtremaduraLenderRate

scope Test_ExtremaduraLenderRate_7:
  definition result.public_deed equals true
  definition result.loan equals false
  definition result.credit equals true
  definition result.mortgage equals true
  definition result.lender_is_taxpayer equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraLenderRate_8:
  output result scope Extremadura_lender_rate.ExtremaduraLenderRate

scope Test_ExtremaduraLenderRate_8:
  definition result.public_deed equals false
  definition result.loan equals false
  definition result.credit equals false
  definition result.mortgage equals false
  definition result.lender_is_taxpayer equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
