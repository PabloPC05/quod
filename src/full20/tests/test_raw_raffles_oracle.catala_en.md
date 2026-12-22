> Using Raw_raffles

```catala

#[test]
declaration scope Oracle_RawRaffles_1:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_1:
  definition result.game_kind equals 1
  definition result.nonprofit equals true
  definition result.prize_value equals $0.00
  assertion result.regional_exemption = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawRaffles_2:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_2:
  definition result.game_kind equals 1
  definition result.nonprofit equals true
  definition result.prize_value equals $2,999.99
  assertion result.regional_exemption = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawRaffles_3:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_3:
  definition result.game_kind equals 1
  definition result.nonprofit equals true
  definition result.prize_value equals $3,000.00
  assertion result.regional_exemption = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawRaffles_4:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_4:
  definition result.game_kind equals 1
  definition result.nonprofit equals true
  definition result.prize_value equals $3,000.01
  assertion result.regional_exemption = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawRaffles_5:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_5:
  definition result.game_kind equals 2
  definition result.nonprofit equals true
  definition result.prize_value equals $0.00
  assertion result.regional_exemption = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawRaffles_6:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_6:
  definition result.game_kind equals 2
  definition result.nonprofit equals true
  definition result.prize_value equals $2,999.99
  assertion result.regional_exemption = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawRaffles_7:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_7:
  definition result.game_kind equals 2
  definition result.nonprofit equals true
  definition result.prize_value equals $3,000.00
  assertion result.regional_exemption = true
  assertion result.needs_review = false

#[test]
declaration scope Oracle_RawRaffles_8:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_8:
  definition result.game_kind equals 2
  definition result.nonprofit equals true
  definition result.prize_value equals $3,000.01
  assertion result.regional_exemption = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawRaffles_9:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_9:
  definition result.game_kind equals 0
  definition result.nonprofit equals true
  definition result.prize_value equals $500.00
  assertion result.regional_exemption = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawRaffles_10:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_10:
  definition result.game_kind equals 1
  definition result.nonprofit equals false
  definition result.prize_value equals $500.00
  assertion result.regional_exemption = false
  assertion result.needs_review = true

#[test]
declaration scope Oracle_RawRaffles_11:
  output result scope Raw_raffles.RawRaffles

scope Oracle_RawRaffles_11:
  definition result.game_kind equals 2
  definition result.nonprofit equals false
  definition result.prize_value equals $500.00
  assertion result.regional_exemption = false
  assertion result.needs_review = true
```
