> Using Canarias_notarial_rate

# Pruebas de CCAA_CANARIAS:2026:art-36

```catala
#[test]
declaration scope Test_CanariasNotarialRate_1:
  output result scope Canarias_notarial_rate.CanariasNotarialRate

scope Test_CanariasNotarialRate_1:
  definition result.notarial_under_31_2 equals true
  definition result.subject_to_igic equals false
  definition result.subject_to_vat equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.0075

#[test]
declaration scope Test_CanariasNotarialRate_2:
  output result scope Canarias_notarial_rate.CanariasNotarialRate

scope Test_CanariasNotarialRate_2:
  definition result.notarial_under_31_2 equals true
  definition result.subject_to_igic equals true
  definition result.subject_to_vat equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.01

#[test]
declaration scope Test_CanariasNotarialRate_3:
  output result scope Canarias_notarial_rate.CanariasNotarialRate

scope Test_CanariasNotarialRate_3:
  definition result.notarial_under_31_2 equals true
  definition result.subject_to_igic equals false
  definition result.subject_to_vat equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.01

#[test]
declaration scope Test_CanariasNotarialRate_4:
  output result scope Canarias_notarial_rate.CanariasNotarialRate

scope Test_CanariasNotarialRate_4:
  definition result.notarial_under_31_2 equals false
  definition result.subject_to_igic equals false
  definition result.subject_to_vat equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CanariasNotarialRate_5:
  output result scope Canarias_notarial_rate.CanariasNotarialRate

scope Test_CanariasNotarialRate_5:
  definition result.notarial_under_31_2 equals false
  definition result.subject_to_igic equals true
  definition result.subject_to_vat equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CanariasNotarialRate_6:
  output result scope Canarias_notarial_rate.CanariasNotarialRate

scope Test_CanariasNotarialRate_6:
  definition result.notarial_under_31_2 equals false
  definition result.subject_to_igic equals false
  definition result.subject_to_vat equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
