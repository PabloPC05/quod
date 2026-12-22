> Using Raw_raffles

```catala
#[test]
declaration scope Check_RawRaffles_0:
  output result scope Raw_raffles.RawRaffles
scope Check_RawRaffles_0:
  definition result.game_kind equals 2
  definition result.nonprofit equals true
  definition result.prize_value equals $0.00
  assertion result.regional_exemption = true

#[test]
declaration scope Check_RawRaffles_1:
  output result scope Raw_raffles.RawRaffles
scope Check_RawRaffles_1:
  definition result.game_kind equals 2
  definition result.nonprofit equals true
  definition result.prize_value equals $2,999.99
  assertion result.regional_exemption = true

#[test]
declaration scope Check_RawRaffles_2:
  output result scope Raw_raffles.RawRaffles
scope Check_RawRaffles_2:
  definition result.game_kind equals 2
  definition result.nonprofit equals true
  definition result.prize_value equals $3,000.00
  assertion result.regional_exemption = true

#[test]
declaration scope Check_RawRaffles_3:
  output result scope Raw_raffles.RawRaffles
scope Check_RawRaffles_3:
  definition result.game_kind equals 2
  definition result.nonprofit equals true
  definition result.prize_value equals $3,000.01
  assertion result.regional_exemption = false

```
