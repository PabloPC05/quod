> Using Cantabria_concession_rate

# Pruebas de CCAA_CANTABRIA:2026:art-10

```catala
#[test]
declaration scope Test_CantabriaConcessionRate_1:
  output result scope Cantabria_concession_rate.CantabriaConcessionRate

scope Test_CantabriaConcessionRate_1:
  definition result.concession_grant equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.equivalent_act equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.09

#[test]
declaration scope Test_CantabriaConcessionRate_2:
  output result scope Cantabria_concession_rate.CantabriaConcessionRate

scope Test_CantabriaConcessionRate_2:
  definition result.concession_grant equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.equivalent_act equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.09

#[test]
declaration scope Test_CantabriaConcessionRate_3:
  output result scope Cantabria_concession_rate.CantabriaConcessionRate

scope Test_CantabriaConcessionRate_3:
  definition result.concession_grant equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals false
  definition result.equivalent_act equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.09

#[test]
declaration scope Test_CantabriaConcessionRate_4:
  output result scope Cantabria_concession_rate.CantabriaConcessionRate

scope Test_CantabriaConcessionRate_4:
  definition result.concession_grant equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals true
  definition result.equivalent_act equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.09

#[test]
declaration scope Test_CantabriaConcessionRate_5:
  output result scope Cantabria_concession_rate.CantabriaConcessionRate

scope Test_CantabriaConcessionRate_5:
  definition result.concession_grant equals false
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.equivalent_act equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.09

#[test]
declaration scope Test_CantabriaConcessionRate_6:
  output result scope Cantabria_concession_rate.CantabriaConcessionRate

scope Test_CantabriaConcessionRate_6:
  definition result.concession_grant equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals true
  definition result.equivalent_act equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CantabriaConcessionRate_7:
  output result scope Cantabria_concession_rate.CantabriaConcessionRate

scope Test_CantabriaConcessionRate_7:
  definition result.concession_grant equals false
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.equivalent_act equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
