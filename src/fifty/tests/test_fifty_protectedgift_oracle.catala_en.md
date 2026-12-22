> Using Fifty_protectedgift

```catala
#[test]
declaration scope OracleFiftyProtectedGiftCase1:
  result scope Fifty_protectedgift.FiftyProtectedGift

scope OracleFiftyProtectedGiftCase1:
  definition result.qualifying_value equals $12,345.67
  definition result.protected_estate equals true
  definition result.article_48_applied equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyProtectedGiftCase2:
  result scope Fifty_protectedgift.FiftyProtectedGift

scope OracleFiftyProtectedGiftCase2:
  definition result.qualifying_value equals $12,345.67
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $12,222.21

#[test]
declaration scope OracleFiftyProtectedGiftCase3:
  result scope Fifty_protectedgift.FiftyProtectedGift

scope OracleFiftyProtectedGiftCase3:
  definition result.qualifying_value equals $12,345.67
  definition result.protected_estate equals false
  definition result.article_48_applied equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyProtectedGiftCase4:
  result scope Fifty_protectedgift.FiftyProtectedGift

scope OracleFiftyProtectedGiftCase4:
  definition result.qualifying_value equals $12,345.67
  definition result.protected_estate equals false
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyProtectedGiftCase5:
  result scope Fifty_protectedgift.FiftyProtectedGift

scope OracleFiftyProtectedGiftCase5:
  definition result.qualifying_value equals $0.00
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyProtectedGiftCase6:
  result scope Fifty_protectedgift.FiftyProtectedGift

scope OracleFiftyProtectedGiftCase6:
  definition result.qualifying_value equals $0.01
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $0.01

#[test]
declaration scope OracleFiftyProtectedGiftCase7:
  result scope Fifty_protectedgift.FiftyProtectedGift

scope OracleFiftyProtectedGiftCase7:
  definition result.qualifying_value equals $0.49
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $0.49

#[test]
declaration scope OracleFiftyProtectedGiftCase8:
  result scope Fifty_protectedgift.FiftyProtectedGift

scope OracleFiftyProtectedGiftCase8:
  definition result.qualifying_value equals $0.50
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $0.50

#[test]
declaration scope OracleFiftyProtectedGiftCase9:
  result scope Fifty_protectedgift.FiftyProtectedGift

scope OracleFiftyProtectedGiftCase9:
  definition result.qualifying_value equals $0.51
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $0.50

#[test]
declaration scope OracleFiftyProtectedGiftCase10:
  result scope Fifty_protectedgift.FiftyProtectedGift

scope OracleFiftyProtectedGiftCase10:
  definition result.qualifying_value equals $100.00
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $99.00

```
