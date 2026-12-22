> Using Leon_gaming_exemption

# Pruebas de CCAA_CASTILLA_Y_LEON:2026:art-36

```catala
#[test]
declaration scope Test_LeonGamingExemption_1:
  output result scope Leon_gaming_exemption.LeonGamingExemption

scope Test_LeonGamingExemption_1:
  definition result.state_exemption equals false
  definition result.raffle equals true
  definition result.tombola equals false
  definition result.nonprofit equals true
  definition result.prizes equals $0.00
  assertion result.exempt = true

#[test]
declaration scope Test_LeonGamingExemption_2:
  output result scope Leon_gaming_exemption.LeonGamingExemption

scope Test_LeonGamingExemption_2:
  definition result.state_exemption equals false
  definition result.raffle equals false
  definition result.tombola equals true
  definition result.nonprofit equals true
  definition result.prizes equals $2,999.99
  assertion result.exempt = true

#[test]
declaration scope Test_LeonGamingExemption_3:
  output result scope Leon_gaming_exemption.LeonGamingExemption

scope Test_LeonGamingExemption_3:
  definition result.state_exemption equals false
  definition result.raffle equals true
  definition result.tombola equals false
  definition result.nonprofit equals true
  definition result.prizes equals $3,000.00
  assertion result.exempt = true

#[test]
declaration scope Test_LeonGamingExemption_4:
  output result scope Leon_gaming_exemption.LeonGamingExemption

scope Test_LeonGamingExemption_4:
  definition result.state_exemption equals false
  definition result.raffle equals false
  definition result.tombola equals true
  definition result.nonprofit equals true
  definition result.prizes equals $3,000.01
  assertion result.exempt = false

#[test]
declaration scope Test_LeonGamingExemption_5:
  output result scope Leon_gaming_exemption.LeonGamingExemption

scope Test_LeonGamingExemption_5:
  definition result.state_exemption equals false
  definition result.raffle equals true
  definition result.tombola equals false
  definition result.nonprofit equals false
  definition result.prizes equals $500.00
  assertion result.exempt = false

#[test]
declaration scope Test_LeonGamingExemption_6:
  output result scope Leon_gaming_exemption.LeonGamingExemption

scope Test_LeonGamingExemption_6:
  definition result.state_exemption equals false
  definition result.raffle equals false
  definition result.tombola equals false
  definition result.nonprofit equals true
  definition result.prizes equals $100.00
  assertion result.exempt = false

#[test]
declaration scope Test_LeonGamingExemption_7:
  output result scope Leon_gaming_exemption.LeonGamingExemption

scope Test_LeonGamingExemption_7:
  definition result.state_exemption equals true
  definition result.raffle equals false
  definition result.tombola equals false
  definition result.nonprofit equals false
  definition result.prizes equals $10,000.00
  assertion result.exempt = true

#[test]
declaration scope Test_LeonGamingExemption_8:
  output result scope Leon_gaming_exemption.LeonGamingExemption

scope Test_LeonGamingExemption_8:
  definition result.state_exemption equals true
  definition result.raffle equals true
  definition result.tombola equals false
  definition result.nonprofit equals true
  definition result.prizes equals $4,000.00
  assertion result.exempt = true
```
