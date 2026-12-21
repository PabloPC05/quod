> Using Madrid_notarial_residual_rate

# Pruebas de CCAA_MADRID:2026:art-36

```catala
#[test]
declaration scope Test_MadridNotarialResidualRate_1:
  output result scope Madrid_notarial_residual_rate.MadridNotarialResidualRate

scope Test_MadridNotarialResidualRate_1:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.covered_by_previous_article equals false
  assertion result.applicable = true
  assertion result.rate = Present content 0.0075

#[test]
declaration scope Test_MadridNotarialResidualRate_2:
  output result scope Madrid_notarial_residual_rate.MadridNotarialResidualRate

scope Test_MadridNotarialResidualRate_2:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals true
  definition result.covered_by_previous_article equals false
  assertion result.applicable = true
  assertion result.rate = Present content 0.0075

#[test]
declaration scope Test_MadridNotarialResidualRate_3:
  output result scope Madrid_notarial_residual_rate.MadridNotarialResidualRate

scope Test_MadridNotarialResidualRate_3:
  definition result.first_copy equals false
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.covered_by_previous_article equals false
  assertion result.applicable = false
  assertion result.rate = Absent

#[test]
declaration scope Test_MadridNotarialResidualRate_4:
  output result scope Madrid_notarial_residual_rate.MadridNotarialResidualRate

scope Test_MadridNotarialResidualRate_4:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals false
  definition result.covered_by_previous_article equals false
  assertion result.applicable = false
  assertion result.rate = Absent

#[test]
declaration scope Test_MadridNotarialResidualRate_5:
  output result scope Madrid_notarial_residual_rate.MadridNotarialResidualRate

scope Test_MadridNotarialResidualRate_5:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals true
  definition result.covered_by_previous_article equals true
  assertion result.applicable = false
  assertion result.rate = Absent
```
