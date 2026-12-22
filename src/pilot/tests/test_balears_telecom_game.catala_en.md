> Using Balears_telecom_game

# Pruebas de CCAA_ILLES_BALEARS:2026:art-71

```catala
#[test]
declaration scope Test_BalearsTelecomGame_1:
  output result scope Balears_telecom_game.BalearsTelecomGame

scope Test_BalearsTelecomGame_1:
  definition result.taxed_game equals true
  definition result.premium_service equals true
  definition result.additional_tariff equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.12

#[test]
declaration scope Test_BalearsTelecomGame_2:
  output result scope Balears_telecom_game.BalearsTelecomGame

scope Test_BalearsTelecomGame_2:
  definition result.taxed_game equals true
  definition result.premium_service equals false
  definition result.additional_tariff equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.12

#[test]
declaration scope Test_BalearsTelecomGame_3:
  output result scope Balears_telecom_game.BalearsTelecomGame

scope Test_BalearsTelecomGame_3:
  definition result.taxed_game equals true
  definition result.premium_service equals true
  definition result.additional_tariff equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.12

#[test]
declaration scope Test_BalearsTelecomGame_4:
  output result scope Balears_telecom_game.BalearsTelecomGame

scope Test_BalearsTelecomGame_4:
  definition result.taxed_game equals true
  definition result.premium_service equals false
  definition result.additional_tariff equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsTelecomGame_5:
  output result scope Balears_telecom_game.BalearsTelecomGame

scope Test_BalearsTelecomGame_5:
  definition result.taxed_game equals false
  definition result.premium_service equals true
  definition result.additional_tariff equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsTelecomGame_6:
  output result scope Balears_telecom_game.BalearsTelecomGame

scope Test_BalearsTelecomGame_6:
  definition result.taxed_game equals false
  definition result.premium_service equals false
  definition result.additional_tariff equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsTelecomGame_7:
  output result scope Balears_telecom_game.BalearsTelecomGame

scope Test_BalearsTelecomGame_7:
  definition result.taxed_game equals false
  definition result.premium_service equals false
  definition result.additional_tariff equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
