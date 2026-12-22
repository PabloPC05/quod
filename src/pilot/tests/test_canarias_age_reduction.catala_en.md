> Using Canarias_age_reduction

# Pruebas de CCAA_CANARIAS:2026:art-20-ter

```catala
#[test]
declaration scope Test_CanariasAgeReduction_1:
  output result scope Canarias_age_reduction.CanariasAgeReduction

scope Test_CanariasAgeReduction_1:
  definition result.inheritance equals true
  definition result.completed_years equals 0
  definition result.disability_reduction_applied equals false
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope Test_CanariasAgeReduction_2:
  output result scope Canarias_age_reduction.CanariasAgeReduction

scope Test_CanariasAgeReduction_2:
  definition result.inheritance equals true
  definition result.completed_years equals 74
  definition result.disability_reduction_applied equals false
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope Test_CanariasAgeReduction_3:
  output result scope Canarias_age_reduction.CanariasAgeReduction

scope Test_CanariasAgeReduction_3:
  definition result.inheritance equals true
  definition result.completed_years equals 75
  definition result.disability_reduction_applied equals false
  assertion result.applicable = true
  assertion result.reduction_amount = $125,000.00

#[test]
declaration scope Test_CanariasAgeReduction_4:
  output result scope Canarias_age_reduction.CanariasAgeReduction

scope Test_CanariasAgeReduction_4:
  definition result.inheritance equals true
  definition result.completed_years equals 76
  definition result.disability_reduction_applied equals false
  assertion result.applicable = true
  assertion result.reduction_amount = $125,000.00

#[test]
declaration scope Test_CanariasAgeReduction_5:
  output result scope Canarias_age_reduction.CanariasAgeReduction

scope Test_CanariasAgeReduction_5:
  definition result.inheritance equals true
  definition result.completed_years equals 90
  definition result.disability_reduction_applied equals true
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope Test_CanariasAgeReduction_6:
  output result scope Canarias_age_reduction.CanariasAgeReduction

scope Test_CanariasAgeReduction_6:
  definition result.inheritance equals false
  definition result.completed_years equals 75
  definition result.disability_reduction_applied equals false
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00
```
