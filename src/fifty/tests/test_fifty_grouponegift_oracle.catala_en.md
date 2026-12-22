> Using Fifty_grouponegift

```catala
#[test]
declaration scope OracleFiftyGroupOneGiftCase1:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase1:
  definition result.gross_tax equals $12,345.67
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $12,222.21

#[test]
declaration scope OracleFiftyGroupOneGiftCase2:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase2:
  definition result.gross_tax equals $12,345.67
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneGiftCase3:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase3:
  definition result.gross_tax equals $12,345.67
  definition result.gift equals true
  definition result.group_one equals false
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneGiftCase4:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase4:
  definition result.gross_tax equals $12,345.67
  definition result.gift equals true
  definition result.group_one equals false
  definition result.timely_filing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneGiftCase5:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase5:
  definition result.gross_tax equals $12,345.67
  definition result.gift equals false
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneGiftCase6:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase6:
  definition result.gross_tax equals $12,345.67
  definition result.gift equals false
  definition result.group_one equals true
  definition result.timely_filing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneGiftCase7:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase7:
  definition result.gross_tax equals $12,345.67
  definition result.gift equals false
  definition result.group_one equals false
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneGiftCase8:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase8:
  definition result.gross_tax equals $12,345.67
  definition result.gift equals false
  definition result.group_one equals false
  definition result.timely_filing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneGiftCase9:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase9:
  definition result.gross_tax equals $0.00
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyGroupOneGiftCase10:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase10:
  definition result.gross_tax equals $0.01
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyGroupOneGiftCase11:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase11:
  definition result.gross_tax equals $0.49
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.49

#[test]
declaration scope OracleFiftyGroupOneGiftCase12:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase12:
  definition result.gross_tax equals $0.50
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.50

#[test]
declaration scope OracleFiftyGroupOneGiftCase13:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase13:
  definition result.gross_tax equals $0.51
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.50

#[test]
declaration scope OracleFiftyGroupOneGiftCase14:
  result scope Fifty_grouponegift.FiftyGroupOneGift

scope OracleFiftyGroupOneGiftCase14:
  definition result.gross_tax equals $100.00
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $99.00

```
