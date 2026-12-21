> Using Civil_majority_age

# Pruebas del artículo 240 del Código Civil

```catala
#[test]
declaration scope Test_CivilMajorityAge_1:
  output result scope Civil_majority_age.CivilMajorityAge

scope Test_CivilMajorityAge_1:
  definition result.completed_years equals 0
  assertion result.meets_age_threshold = false

#[test]
declaration scope Test_CivilMajorityAge_2:
  output result scope Civil_majority_age.CivilMajorityAge

scope Test_CivilMajorityAge_2:
  definition result.completed_years equals 17
  assertion result.meets_age_threshold = false

#[test]
declaration scope Test_CivilMajorityAge_3:
  output result scope Civil_majority_age.CivilMajorityAge

scope Test_CivilMajorityAge_3:
  definition result.completed_years equals 18
  assertion result.meets_age_threshold = true

#[test]
declaration scope Test_CivilMajorityAge_4:
  output result scope Civil_majority_age.CivilMajorityAge

scope Test_CivilMajorityAge_4:
  definition result.completed_years equals 19
  assertion result.meets_age_threshold = true
```
