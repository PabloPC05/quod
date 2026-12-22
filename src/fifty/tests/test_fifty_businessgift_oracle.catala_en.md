> Using Fifty_businessgift

```catala
#[test]
declaration scope OracleFiftyBusinessGiftCase1:
  result scope Fifty_businessgift.FiftyBusinessGift

scope OracleFiftyBusinessGiftCase1:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $11,728.39

#[test]
declaration scope OracleFiftyBusinessGiftCase2:
  result scope Fifty_businessgift.FiftyBusinessGift

scope OracleFiftyBusinessGiftCase2:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyBusinessGiftCase3:
  result scope Fifty_businessgift.FiftyBusinessGift

scope OracleFiftyBusinessGiftCase3:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.exempt_business equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyBusinessGiftCase4:
  result scope Fifty_businessgift.FiftyBusinessGift

scope OracleFiftyBusinessGiftCase4:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.exempt_business equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyBusinessGiftCase5:
  result scope Fifty_businessgift.FiftyBusinessGift

scope OracleFiftyBusinessGiftCase5:
  definition result.qualifying_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyBusinessGiftCase6:
  result scope Fifty_businessgift.FiftyBusinessGift

scope OracleFiftyBusinessGiftCase6:
  definition result.qualifying_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $0.01

#[test]
declaration scope OracleFiftyBusinessGiftCase7:
  result scope Fifty_businessgift.FiftyBusinessGift

scope OracleFiftyBusinessGiftCase7:
  definition result.qualifying_value equals $0.09
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $0.09

#[test]
declaration scope OracleFiftyBusinessGiftCase8:
  result scope Fifty_businessgift.FiftyBusinessGift

scope OracleFiftyBusinessGiftCase8:
  definition result.qualifying_value equals $0.10
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $0.10

#[test]
declaration scope OracleFiftyBusinessGiftCase9:
  result scope Fifty_businessgift.FiftyBusinessGift

scope OracleFiftyBusinessGiftCase9:
  definition result.qualifying_value equals $0.11
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $0.10

#[test]
declaration scope OracleFiftyBusinessGiftCase10:
  result scope Fifty_businessgift.FiftyBusinessGift

scope OracleFiftyBusinessGiftCase10:
  definition result.qualifying_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $95.00

```
