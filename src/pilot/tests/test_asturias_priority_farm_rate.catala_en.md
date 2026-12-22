> Using Asturias_priority_farm_rate

# Pruebas de CCAA_ASTURIAS:2026:art-30

```catala
#[test]
declaration scope Test_AsturiasPriorityFarmRate_1:
  output result scope Asturias_priority_farm_rate.AsturiasPriorityFarmRate

scope Test_AsturiasPriorityFarmRate_1:
  definition result.onerous_transfer equals true
  definition result.priority_holding equals true
  definition result.family_holding equals true
  definition result.associative_holding equals false
  definition result.in_asturias equals true
  definition result.formal_requirements equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.03

#[test]
declaration scope Test_AsturiasPriorityFarmRate_2:
  output result scope Asturias_priority_farm_rate.AsturiasPriorityFarmRate

scope Test_AsturiasPriorityFarmRate_2:
  definition result.onerous_transfer equals true
  definition result.priority_holding equals true
  definition result.family_holding equals false
  definition result.associative_holding equals true
  definition result.in_asturias equals true
  definition result.formal_requirements equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.03

#[test]
declaration scope Test_AsturiasPriorityFarmRate_3:
  output result scope Asturias_priority_farm_rate.AsturiasPriorityFarmRate

scope Test_AsturiasPriorityFarmRate_3:
  definition result.onerous_transfer equals false
  definition result.priority_holding equals true
  definition result.family_holding equals true
  definition result.associative_holding equals false
  definition result.in_asturias equals true
  definition result.formal_requirements equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasPriorityFarmRate_4:
  output result scope Asturias_priority_farm_rate.AsturiasPriorityFarmRate

scope Test_AsturiasPriorityFarmRate_4:
  definition result.onerous_transfer equals true
  definition result.priority_holding equals false
  definition result.family_holding equals true
  definition result.associative_holding equals false
  definition result.in_asturias equals true
  definition result.formal_requirements equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasPriorityFarmRate_5:
  output result scope Asturias_priority_farm_rate.AsturiasPriorityFarmRate

scope Test_AsturiasPriorityFarmRate_5:
  definition result.onerous_transfer equals true
  definition result.priority_holding equals true
  definition result.family_holding equals false
  definition result.associative_holding equals false
  definition result.in_asturias equals true
  definition result.formal_requirements equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasPriorityFarmRate_6:
  output result scope Asturias_priority_farm_rate.AsturiasPriorityFarmRate

scope Test_AsturiasPriorityFarmRate_6:
  definition result.onerous_transfer equals true
  definition result.priority_holding equals true
  definition result.family_holding equals true
  definition result.associative_holding equals false
  definition result.in_asturias equals false
  definition result.formal_requirements equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasPriorityFarmRate_7:
  output result scope Asturias_priority_farm_rate.AsturiasPriorityFarmRate

scope Test_AsturiasPriorityFarmRate_7:
  definition result.onerous_transfer equals true
  definition result.priority_holding equals true
  definition result.family_holding equals true
  definition result.associative_holding equals false
  definition result.in_asturias equals true
  definition result.formal_requirements equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasPriorityFarmRate_8:
  output result scope Asturias_priority_farm_rate.AsturiasPriorityFarmRate

scope Test_AsturiasPriorityFarmRate_8:
  definition result.onerous_transfer equals false
  definition result.priority_holding equals false
  definition result.family_holding equals false
  definition result.associative_holding equals false
  definition result.in_asturias equals false
  definition result.formal_requirements equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
