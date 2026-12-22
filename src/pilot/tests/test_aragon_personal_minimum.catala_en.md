> Using Aragon_personal_minimum

# Pruebas de CCAA_ARAGON:2026:art-150-2

```catala
#[test]
declaration scope Test_AragonPersonalMinimum_1:
  output result scope Aragon_personal_minimum.AragonPersonalMinimum

scope Test_AragonPersonalMinimum_1:
  definition result.personal_liability equals true
  assertion result.applicable = true
  assertion result.minimum_amount = $700,000.00

#[test]
declaration scope Test_AragonPersonalMinimum_2:
  output result scope Aragon_personal_minimum.AragonPersonalMinimum

scope Test_AragonPersonalMinimum_2:
  definition result.personal_liability equals false
  assertion result.applicable = false
  assertion result.minimum_amount = $0.00
```
