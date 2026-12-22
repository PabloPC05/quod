> Using Asturias_mortgage_deed

# Pruebas de CCAA_ASTURIAS:2026:art-34-bis

```catala
#[test]
declaration scope Test_AsturiasMortgageDeed_1:
  output result scope Asturias_mortgage_deed.AsturiasMortgageDeed

scope Test_AsturiasMortgageDeed_1:
  definition result.deed equals true
  definition result.loan equals true
  definition result.mortgage_security equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.015

#[test]
declaration scope Test_AsturiasMortgageDeed_2:
  output result scope Asturias_mortgage_deed.AsturiasMortgageDeed

scope Test_AsturiasMortgageDeed_2:
  definition result.deed equals false
  definition result.loan equals true
  definition result.mortgage_security equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasMortgageDeed_3:
  output result scope Asturias_mortgage_deed.AsturiasMortgageDeed

scope Test_AsturiasMortgageDeed_3:
  definition result.deed equals true
  definition result.loan equals false
  definition result.mortgage_security equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasMortgageDeed_4:
  output result scope Asturias_mortgage_deed.AsturiasMortgageDeed

scope Test_AsturiasMortgageDeed_4:
  definition result.deed equals true
  definition result.loan equals true
  definition result.mortgage_security equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasMortgageDeed_5:
  output result scope Asturias_mortgage_deed.AsturiasMortgageDeed

scope Test_AsturiasMortgageDeed_5:
  definition result.deed equals false
  definition result.loan equals false
  definition result.mortgage_security equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
