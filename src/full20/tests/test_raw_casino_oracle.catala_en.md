> Using Raw_casino

```catala

#[test]
declaration scope Oracle_RawCasino_1:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_1:
  definition result.casino_game equals false
  definition result.base_amount equals $6,000,000.00
  assertion result.applicable_rate = 0.0
  assertion result.scale_gross_tax = $0.00

#[test]
declaration scope Oracle_RawCasino_2:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_2:
  definition result.casino_game equals true
  definition result.base_amount equals $0.00
  assertion result.applicable_rate = 0.18
  assertion result.scale_gross_tax = $0.00

#[test]
declaration scope Oracle_RawCasino_3:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_3:
  definition result.casino_game equals true
  definition result.base_amount equals $1,999,999.99
  assertion result.applicable_rate = 0.18
  assertion result.scale_gross_tax = $360,000.00

#[test]
declaration scope Oracle_RawCasino_4:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_4:
  definition result.casino_game equals true
  definition result.base_amount equals $2,000,000.00
  assertion result.applicable_rate = 0.18
  assertion result.scale_gross_tax = $360,000.00

#[test]
declaration scope Oracle_RawCasino_5:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_5:
  definition result.casino_game equals true
  definition result.base_amount equals $2,000,000.01
  assertion result.applicable_rate = 0.3
  assertion result.scale_gross_tax = $360,000.00

#[test]
declaration scope Oracle_RawCasino_6:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_6:
  definition result.casino_game equals true
  definition result.base_amount equals $2,999,999.99
  assertion result.applicable_rate = 0.3
  assertion result.scale_gross_tax = $660,000.00

#[test]
declaration scope Oracle_RawCasino_7:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_7:
  definition result.casino_game equals true
  definition result.base_amount equals $3,000,000.00
  assertion result.applicable_rate = 0.3
  assertion result.scale_gross_tax = $660,000.00

#[test]
declaration scope Oracle_RawCasino_8:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_8:
  definition result.casino_game equals true
  definition result.base_amount equals $3,000,000.01
  assertion result.applicable_rate = 0.4
  assertion result.scale_gross_tax = $660,000.00

#[test]
declaration scope Oracle_RawCasino_9:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_9:
  definition result.casino_game equals true
  definition result.base_amount equals $4,999,999.99
  assertion result.applicable_rate = 0.4
  assertion result.scale_gross_tax = $1,460,000.00

#[test]
declaration scope Oracle_RawCasino_10:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_10:
  definition result.casino_game equals true
  definition result.base_amount equals $5,000,000.00
  assertion result.applicable_rate = 0.4
  assertion result.scale_gross_tax = $1,460,000.00

#[test]
declaration scope Oracle_RawCasino_11:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_11:
  definition result.casino_game equals true
  definition result.base_amount equals $5,000,000.01
  assertion result.applicable_rate = 0.5
  assertion result.scale_gross_tax = $1,460,000.01

#[test]
declaration scope Oracle_RawCasino_12:
  output result scope Raw_casino.RawCasino

scope Oracle_RawCasino_12:
  definition result.casino_game equals true
  definition result.base_amount equals $6,000,000.00
  assertion result.applicable_rate = 0.5
  assertion result.scale_gross_tax = $1,960,000.00
```
