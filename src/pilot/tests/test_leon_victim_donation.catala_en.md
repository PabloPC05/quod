> Using Leon_victim_donation

# Pruebas de CCAA_CASTILLA_Y_LEON:2026:art-18-bis

```catala
#[test]
declaration scope Test_LeonVictimDonation_1:
  output result scope Leon_victim_donation.LeonVictimDonation

scope Test_LeonVictimDonation_1:
  definition result.donation equals true
  definition result.terrorism_victim_recipient equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.99

#[test]
declaration scope Test_LeonVictimDonation_2:
  output result scope Leon_victim_donation.LeonVictimDonation

scope Test_LeonVictimDonation_2:
  definition result.donation equals false
  definition result.terrorism_victim_recipient equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_LeonVictimDonation_3:
  output result scope Leon_victim_donation.LeonVictimDonation

scope Test_LeonVictimDonation_3:
  definition result.donation equals true
  definition result.terrorism_victim_recipient equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_LeonVictimDonation_4:
  output result scope Leon_victim_donation.LeonVictimDonation

scope Test_LeonVictimDonation_4:
  definition result.donation equals false
  definition result.terrorism_victim_recipient equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
