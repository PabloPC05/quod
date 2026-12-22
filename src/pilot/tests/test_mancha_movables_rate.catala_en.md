> Using Mancha_movables_rate

# Pruebas de CCAA_CASTILLA_LA_MANCHA:2026:art-20

```catala
#[test]
declaration scope Test_ManchaMovablesRate_1:
  output result scope Mancha_movables_rate.ManchaMovablesRate

scope Test_ManchaMovablesRate_1:
  definition result.movable equals true
  definition result.livestock equals false
  definition result.onerous_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.06

#[test]
declaration scope Test_ManchaMovablesRate_2:
  output result scope Mancha_movables_rate.ManchaMovablesRate

scope Test_ManchaMovablesRate_2:
  definition result.movable equals false
  definition result.livestock equals true
  definition result.onerous_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.06

#[test]
declaration scope Test_ManchaMovablesRate_3:
  output result scope Mancha_movables_rate.ManchaMovablesRate

scope Test_ManchaMovablesRate_3:
  definition result.movable equals true
  definition result.livestock equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.06

#[test]
declaration scope Test_ManchaMovablesRate_4:
  output result scope Mancha_movables_rate.ManchaMovablesRate

scope Test_ManchaMovablesRate_4:
  definition result.movable equals false
  definition result.livestock equals true
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.06

#[test]
declaration scope Test_ManchaMovablesRate_5:
  output result scope Mancha_movables_rate.ManchaMovablesRate

scope Test_ManchaMovablesRate_5:
  definition result.movable equals false
  definition result.livestock equals false
  definition result.onerous_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ManchaMovablesRate_6:
  output result scope Mancha_movables_rate.ManchaMovablesRate

scope Test_ManchaMovablesRate_6:
  definition result.movable equals true
  definition result.livestock equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ManchaMovablesRate_7:
  output result scope Mancha_movables_rate.ManchaMovablesRate

scope Test_ManchaMovablesRate_7:
  definition result.movable equals false
  definition result.livestock equals true
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ManchaMovablesRate_8:
  output result scope Mancha_movables_rate.ManchaMovablesRate

scope Test_ManchaMovablesRate_8:
  definition result.movable equals true
  definition result.livestock equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_ManchaMovablesRate_9:
  output result scope Mancha_movables_rate.ManchaMovablesRate

scope Test_ManchaMovablesRate_9:
  definition result.movable equals false
  definition result.livestock equals false
  definition result.onerous_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
