> Using Fifty_prizedraw

```catala
#[test]
declaration scope OracleFiftyPrizeDrawCase1:
  result scope Fifty_prizedraw.FiftyPrizeDraw

scope OracleFiftyPrizeDrawCase1:
  definition result.prize_value equals $12,345.67
  definition result.promotional_draw equals true
  assertion result.tax_amount = $1,234.57

#[test]
declaration scope OracleFiftyPrizeDrawCase2:
  result scope Fifty_prizedraw.FiftyPrizeDraw

scope OracleFiftyPrizeDrawCase2:
  definition result.prize_value equals $12,345.67
  definition result.promotional_draw equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPrizeDrawCase3:
  result scope Fifty_prizedraw.FiftyPrizeDraw

scope OracleFiftyPrizeDrawCase3:
  definition result.prize_value equals $0.00
  definition result.promotional_draw equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPrizeDrawCase4:
  result scope Fifty_prizedraw.FiftyPrizeDraw

scope OracleFiftyPrizeDrawCase4:
  definition result.prize_value equals $0.01
  definition result.promotional_draw equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPrizeDrawCase5:
  result scope Fifty_prizedraw.FiftyPrizeDraw

scope OracleFiftyPrizeDrawCase5:
  definition result.prize_value equals $0.04
  definition result.promotional_draw equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPrizeDrawCase6:
  result scope Fifty_prizedraw.FiftyPrizeDraw

scope OracleFiftyPrizeDrawCase6:
  definition result.prize_value equals $0.05
  definition result.promotional_draw equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyPrizeDrawCase7:
  result scope Fifty_prizedraw.FiftyPrizeDraw

scope OracleFiftyPrizeDrawCase7:
  definition result.prize_value equals $0.06
  definition result.promotional_draw equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyPrizeDrawCase8:
  result scope Fifty_prizedraw.FiftyPrizeDraw

scope OracleFiftyPrizeDrawCase8:
  definition result.prize_value equals $100.00
  definition result.promotional_draw equals true
  assertion result.tax_amount = $10.00

```
