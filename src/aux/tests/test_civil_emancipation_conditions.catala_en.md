> Using Civil_emancipation_conditions

# Pruebas del artículo 241 del Código Civil

```catala
#[test]
declaration scope Test_CivilEmancipationConditions_1:
  output result scope Civil_emancipation_conditions.CivilEmancipationConditions

scope Test_CivilEmancipationConditions_1:
  definition result.completed_years equals 15
  definition result.minor_consents equals true
  definition result.public_deed equals true
  definition result.registry_appearance equals true
  assertion result.meets_conditions = false

#[test]
declaration scope Test_CivilEmancipationConditions_2:
  output result scope Civil_emancipation_conditions.CivilEmancipationConditions

scope Test_CivilEmancipationConditions_2:
  definition result.completed_years equals 16
  definition result.minor_consents equals true
  definition result.public_deed equals true
  definition result.registry_appearance equals false
  assertion result.meets_conditions = true

#[test]
declaration scope Test_CivilEmancipationConditions_3:
  output result scope Civil_emancipation_conditions.CivilEmancipationConditions

scope Test_CivilEmancipationConditions_3:
  definition result.completed_years equals 16
  definition result.minor_consents equals true
  definition result.public_deed equals false
  definition result.registry_appearance equals true
  assertion result.meets_conditions = true

#[test]
declaration scope Test_CivilEmancipationConditions_4:
  output result scope Civil_emancipation_conditions.CivilEmancipationConditions

scope Test_CivilEmancipationConditions_4:
  definition result.completed_years equals 17
  definition result.minor_consents equals false
  definition result.public_deed equals true
  definition result.registry_appearance equals true
  assertion result.meets_conditions = false

#[test]
declaration scope Test_CivilEmancipationConditions_5:
  output result scope Civil_emancipation_conditions.CivilEmancipationConditions

scope Test_CivilEmancipationConditions_5:
  definition result.completed_years equals 17
  definition result.minor_consents equals true
  definition result.public_deed equals false
  definition result.registry_appearance equals false
  assertion result.meets_conditions = false

#[test]
declaration scope Test_CivilEmancipationConditions_6:
  output result scope Civil_emancipation_conditions.CivilEmancipationConditions

scope Test_CivilEmancipationConditions_6:
  definition result.completed_years equals 17
  definition result.minor_consents equals true
  definition result.public_deed equals true
  definition result.registry_appearance equals true
  assertion result.meets_conditions = true
```
