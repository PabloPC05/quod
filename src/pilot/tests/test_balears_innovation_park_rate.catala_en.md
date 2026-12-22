> Using Balears_innovation_park_rate

# Pruebas de CCAA_ILLES_BALEARS:2026:art-12

```catala
#[test]
declaration scope Test_BalearsInnovationParkRate_1:
  output result scope Balears_innovation_park_rate.BalearsInnovationParkRate

scope Test_BalearsInnovationParkRate_1:
  definition result.park_property equals true
  definition result.onerous_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.005

#[test]
declaration scope Test_BalearsInnovationParkRate_2:
  output result scope Balears_innovation_park_rate.BalearsInnovationParkRate

scope Test_BalearsInnovationParkRate_2:
  definition result.park_property equals true
  definition result.onerous_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.005

#[test]
declaration scope Test_BalearsInnovationParkRate_3:
  output result scope Balears_innovation_park_rate.BalearsInnovationParkRate

scope Test_BalearsInnovationParkRate_3:
  definition result.park_property equals true
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.005

#[test]
declaration scope Test_BalearsInnovationParkRate_4:
  output result scope Balears_innovation_park_rate.BalearsInnovationParkRate

scope Test_BalearsInnovationParkRate_4:
  definition result.park_property equals false
  definition result.onerous_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsInnovationParkRate_5:
  output result scope Balears_innovation_park_rate.BalearsInnovationParkRate

scope Test_BalearsInnovationParkRate_5:
  definition result.park_property equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsInnovationParkRate_6:
  output result scope Balears_innovation_park_rate.BalearsInnovationParkRate

scope Test_BalearsInnovationParkRate_6:
  definition result.park_property equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsInnovationParkRate_7:
  output result scope Balears_innovation_park_rate.BalearsInnovationParkRate

scope Test_BalearsInnovationParkRate_7:
  definition result.park_property equals true
  definition result.onerous_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsInnovationParkRate_8:
  output result scope Balears_innovation_park_rate.BalearsInnovationParkRate

scope Test_BalearsInnovationParkRate_8:
  definition result.park_property equals true
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsInnovationParkRate_9:
  output result scope Balears_innovation_park_rate.BalearsInnovationParkRate

scope Test_BalearsInnovationParkRate_9:
  definition result.park_property equals true
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
