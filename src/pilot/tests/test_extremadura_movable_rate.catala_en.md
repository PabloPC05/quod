> Using Extremadura_movable_rate

# Pruebas de CCAA_EXTREMADURA:2026:art-38

```catala
#[test]
declaration scope Test_ExtremaduraMovableRate_1:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_1:
  definition result.movable equals true
  definition result.livestock equals false
  definition result.onerous_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.06

#[test]
declaration scope Test_ExtremaduraMovableRate_2:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_2:
  definition result.movable equals false
  definition result.livestock equals true
  definition result.onerous_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.06

#[test]
declaration scope Test_ExtremaduraMovableRate_3:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_3:
  definition result.movable equals true
  definition result.livestock equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.06

#[test]
declaration scope Test_ExtremaduraMovableRate_4:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_4:
  definition result.movable equals false
  definition result.livestock equals true
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.06

#[test]
declaration scope Test_ExtremaduraMovableRate_5:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_5:
  definition result.movable equals false
  definition result.livestock equals true
  definition result.onerous_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.06

#[test]
declaration scope Test_ExtremaduraMovableRate_6:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_6:
  definition result.movable equals true
  definition result.livestock equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.06

#[test]
declaration scope Test_ExtremaduraMovableRate_7:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_7:
  definition result.movable equals false
  definition result.livestock equals false
  definition result.onerous_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraMovableRate_8:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_8:
  definition result.movable equals true
  definition result.livestock equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraMovableRate_9:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_9:
  definition result.movable equals false
  definition result.livestock equals true
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraMovableRate_10:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_10:
  definition result.movable equals true
  definition result.livestock equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ExtremaduraMovableRate_11:
  output result scope Extremadura_movable_rate.ExtremaduraMovableRate

scope Test_ExtremaduraMovableRate_11:
  definition result.movable equals false
  definition result.livestock equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
