> Using Raw_casino

```catala
#[test]
declaration scope Check_RawCasino_0:
  output result scope Raw_casino.RawCasino
scope Check_RawCasino_0:
  definition result.casino_game equals true
  definition result.base_amount equals $0.00
  assertion result.applicable_rate = 0.18000000
  assertion result.scale_gross_tax = $0.00

#[test]
declaration scope Check_RawCasino_1:
  output result scope Raw_casino.RawCasino
scope Check_RawCasino_1:
  definition result.casino_game equals true
  definition result.base_amount equals $1,999,999.99
  assertion result.applicable_rate = 0.18000000
  assertion result.scale_gross_tax = $360,000.00

#[test]
declaration scope Check_RawCasino_2:
  output result scope Raw_casino.RawCasino
scope Check_RawCasino_2:
  definition result.casino_game equals true
  definition result.base_amount equals $2,000,000.00
  assertion result.applicable_rate = 0.18000000
  assertion result.scale_gross_tax = $360,000.00

#[test]
declaration scope Check_RawCasino_3:
  output result scope Raw_casino.RawCasino
scope Check_RawCasino_3:
  definition result.casino_game equals true
  definition result.base_amount equals $2,000,000.01
  assertion result.applicable_rate = 0.30000000
  assertion result.scale_gross_tax = $360,000.00

#[test]
declaration scope Check_RawCasino_4:
  output result scope Raw_casino.RawCasino
scope Check_RawCasino_4:
  definition result.casino_game equals true
  definition result.base_amount equals $2,999,999.99
  assertion result.applicable_rate = 0.30000000
  assertion result.scale_gross_tax = $660,000.00

#[test]
declaration scope Check_RawCasino_5:
  output result scope Raw_casino.RawCasino
scope Check_RawCasino_5:
  definition result.casino_game equals true
  definition result.base_amount equals $3,000,000.00
  assertion result.applicable_rate = 0.30000000
  assertion result.scale_gross_tax = $660,000.00

#[test]
declaration scope Check_RawCasino_6:
  output result scope Raw_casino.RawCasino
scope Check_RawCasino_6:
  definition result.casino_game equals true
  definition result.base_amount equals $3,000,000.01
  assertion result.applicable_rate = 0.40000000
  assertion result.scale_gross_tax = $660,000.00

#[test]
declaration scope Check_RawCasino_7:
  output result scope Raw_casino.RawCasino
scope Check_RawCasino_7:
  definition result.casino_game equals true
  definition result.base_amount equals $4,999,999.99
  assertion result.applicable_rate = 0.40000000
  assertion result.scale_gross_tax = $1,460,000.00

#[test]
declaration scope Check_RawCasino_8:
  output result scope Raw_casino.RawCasino
scope Check_RawCasino_8:
  definition result.casino_game equals true
  definition result.base_amount equals $5,000,000.00
  assertion result.applicable_rate = 0.40000000
  assertion result.scale_gross_tax = $1,460,000.00

#[test]
declaration scope Check_RawCasino_9:
  output result scope Raw_casino.RawCasino
scope Check_RawCasino_9:
  definition result.casino_game equals true
  definition result.base_amount equals $5,000,000.01
  assertion result.applicable_rate = 0.50000000
  assertion result.scale_gross_tax = $1,460,000.01

```
