> Using Canarias_protected_home_rate

# Pruebas de CCAA_CANARIAS:2026:art-34

```catala
#[test]
declaration scope Test_CanariasProtectedHomeRate_1:
  output result scope Canarias_protected_home_rate.CanariasProtectedHomeRate

scope Test_CanariasProtectedHomeRate_1:
  definition result.transfer equals true
  definition result.protected_public equals true
  definition result.protected_private equals false
  definition result.first_habitual_home equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CanariasProtectedHomeRate_2:
  output result scope Canarias_protected_home_rate.CanariasProtectedHomeRate

scope Test_CanariasProtectedHomeRate_2:
  definition result.transfer equals true
  definition result.protected_public equals false
  definition result.protected_private equals true
  definition result.first_habitual_home equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CanariasProtectedHomeRate_3:
  output result scope Canarias_protected_home_rate.CanariasProtectedHomeRate

scope Test_CanariasProtectedHomeRate_3:
  definition result.transfer equals false
  definition result.protected_public equals true
  definition result.protected_private equals false
  definition result.first_habitual_home equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CanariasProtectedHomeRate_4:
  output result scope Canarias_protected_home_rate.CanariasProtectedHomeRate

scope Test_CanariasProtectedHomeRate_4:
  definition result.transfer equals false
  definition result.protected_public equals false
  definition result.protected_private equals true
  definition result.first_habitual_home equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CanariasProtectedHomeRate_5:
  output result scope Canarias_protected_home_rate.CanariasProtectedHomeRate

scope Test_CanariasProtectedHomeRate_5:
  definition result.transfer equals true
  definition result.protected_public equals false
  definition result.protected_private equals false
  definition result.first_habitual_home equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CanariasProtectedHomeRate_6:
  output result scope Canarias_protected_home_rate.CanariasProtectedHomeRate

scope Test_CanariasProtectedHomeRate_6:
  definition result.transfer equals true
  definition result.protected_public equals true
  definition result.protected_private equals false
  definition result.first_habitual_home equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CanariasProtectedHomeRate_7:
  output result scope Canarias_protected_home_rate.CanariasProtectedHomeRate

scope Test_CanariasProtectedHomeRate_7:
  definition result.transfer equals true
  definition result.protected_public equals false
  definition result.protected_private equals true
  definition result.first_habitual_home equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CanariasProtectedHomeRate_8:
  output result scope Canarias_protected_home_rate.CanariasProtectedHomeRate

scope Test_CanariasProtectedHomeRate_8:
  definition result.transfer equals false
  definition result.protected_public equals false
  definition result.protected_private equals false
  definition result.first_habitual_home equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
