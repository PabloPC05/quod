> Using Cataluna_age_reduction

# Pruebas de CCAA_CATALUNA:2026:art-631-4

```catala
#[test]
declaration scope Test_CatalunaAgeReduction_1:
  output result scope Cataluna_age_reduction.CatalunaAgeReduction

scope Test_CatalunaAgeReduction_1:
  definition result.inheritance equals true
  definition result.group_two equals true
  definition result.completed_years equals 0
  definition result.disability_reduction_applied equals false
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope Test_CatalunaAgeReduction_2:
  output result scope Cataluna_age_reduction.CatalunaAgeReduction

scope Test_CatalunaAgeReduction_2:
  definition result.inheritance equals true
  definition result.group_two equals true
  definition result.completed_years equals 74
  definition result.disability_reduction_applied equals false
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope Test_CatalunaAgeReduction_3:
  output result scope Cataluna_age_reduction.CatalunaAgeReduction

scope Test_CatalunaAgeReduction_3:
  definition result.inheritance equals true
  definition result.group_two equals true
  definition result.completed_years equals 75
  definition result.disability_reduction_applied equals false
  assertion result.applicable = true
  assertion result.reduction_amount = $275,000.00

#[test]
declaration scope Test_CatalunaAgeReduction_4:
  output result scope Cataluna_age_reduction.CatalunaAgeReduction

scope Test_CatalunaAgeReduction_4:
  definition result.inheritance equals true
  definition result.group_two equals true
  definition result.completed_years equals 76
  definition result.disability_reduction_applied equals false
  assertion result.applicable = true
  assertion result.reduction_amount = $275,000.00

#[test]
declaration scope Test_CatalunaAgeReduction_5:
  output result scope Cataluna_age_reduction.CatalunaAgeReduction

scope Test_CatalunaAgeReduction_5:
  definition result.inheritance equals true
  definition result.group_two equals true
  definition result.completed_years equals 80
  definition result.disability_reduction_applied equals true
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope Test_CatalunaAgeReduction_6:
  output result scope Cataluna_age_reduction.CatalunaAgeReduction

scope Test_CatalunaAgeReduction_6:
  definition result.inheritance equals false
  definition result.group_two equals true
  definition result.completed_years equals 75
  definition result.disability_reduction_applied equals false
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope Test_CatalunaAgeReduction_7:
  output result scope Cataluna_age_reduction.CatalunaAgeReduction

scope Test_CatalunaAgeReduction_7:
  definition result.inheritance equals true
  definition result.group_two equals false
  definition result.completed_years equals 75
  definition result.disability_reduction_applied equals false
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00
```
