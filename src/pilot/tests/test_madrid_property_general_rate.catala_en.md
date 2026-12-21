> Using Madrid_property_general_rate

# Pruebas de CCAA_MADRID:2026:art-28

```catala
#[test]
declaration scope Test_MadridPropertyGeneralRate_1:
  output result scope Madrid_property_general_rate.MadridPropertyGeneralRate

scope Test_MadridPropertyGeneralRate_1:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.special_regime equals false
  assertion result.applicable = true
  assertion result.rate = Present content 0.06

#[test]
declaration scope Test_MadridPropertyGeneralRate_2:
  output result scope Madrid_property_general_rate.MadridPropertyGeneralRate

scope Test_MadridPropertyGeneralRate_2:
  definition result.property_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.special_regime equals false
  assertion result.applicable = true
  assertion result.rate = Present content 0.06

#[test]
declaration scope Test_MadridPropertyGeneralRate_3:
  output result scope Madrid_property_general_rate.MadridPropertyGeneralRate

scope Test_MadridPropertyGeneralRate_3:
  definition result.property_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals false
  definition result.special_regime equals false
  assertion result.applicable = true
  assertion result.rate = Present content 0.06

#[test]
declaration scope Test_MadridPropertyGeneralRate_4:
  output result scope Madrid_property_general_rate.MadridPropertyGeneralRate

scope Test_MadridPropertyGeneralRate_4:
  definition result.property_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals true
  definition result.special_regime equals false
  assertion result.applicable = false
  assertion result.rate = Absent

#[test]
declaration scope Test_MadridPropertyGeneralRate_5:
  output result scope Madrid_property_general_rate.MadridPropertyGeneralRate

scope Test_MadridPropertyGeneralRate_5:
  definition result.property_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals true
  definition result.special_regime equals false
  assertion result.applicable = false
  assertion result.rate = Absent

#[test]
declaration scope Test_MadridPropertyGeneralRate_6:
  output result scope Madrid_property_general_rate.MadridPropertyGeneralRate

scope Test_MadridPropertyGeneralRate_6:
  definition result.property_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.special_regime equals false
  assertion result.applicable = false
  assertion result.rate = Absent

#[test]
declaration scope Test_MadridPropertyGeneralRate_7:
  output result scope Madrid_property_general_rate.MadridPropertyGeneralRate

scope Test_MadridPropertyGeneralRate_7:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.special_regime equals true
  assertion result.applicable = false
  assertion result.rate = Absent
```
