> Using Fifty_sharesgift

```catala
#[test]
declaration scope OracleFiftySharesGiftCase1:
  result scope Fifty_sharesgift.FiftySharesGift

scope OracleFiftySharesGiftCase1:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.exempt_shares equals true
  assertion result.reduction_amount = $11,728.39

#[test]
declaration scope OracleFiftySharesGiftCase2:
  result scope Fifty_sharesgift.FiftySharesGift

scope OracleFiftySharesGiftCase2:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.exempt_shares equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftySharesGiftCase3:
  result scope Fifty_sharesgift.FiftySharesGift

scope OracleFiftySharesGiftCase3:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.exempt_shares equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftySharesGiftCase4:
  result scope Fifty_sharesgift.FiftySharesGift

scope OracleFiftySharesGiftCase4:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.exempt_shares equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftySharesGiftCase5:
  result scope Fifty_sharesgift.FiftySharesGift

scope OracleFiftySharesGiftCase5:
  definition result.qualifying_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.exempt_shares equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftySharesGiftCase6:
  result scope Fifty_sharesgift.FiftySharesGift

scope OracleFiftySharesGiftCase6:
  definition result.qualifying_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.exempt_shares equals true
  assertion result.reduction_amount = $0.01

#[test]
declaration scope OracleFiftySharesGiftCase7:
  result scope Fifty_sharesgift.FiftySharesGift

scope OracleFiftySharesGiftCase7:
  definition result.qualifying_value equals $0.09
  definition result.spouse_or_descendant equals true
  definition result.exempt_shares equals true
  assertion result.reduction_amount = $0.09

#[test]
declaration scope OracleFiftySharesGiftCase8:
  result scope Fifty_sharesgift.FiftySharesGift

scope OracleFiftySharesGiftCase8:
  definition result.qualifying_value equals $0.10
  definition result.spouse_or_descendant equals true
  definition result.exempt_shares equals true
  assertion result.reduction_amount = $0.10

#[test]
declaration scope OracleFiftySharesGiftCase9:
  result scope Fifty_sharesgift.FiftySharesGift

scope OracleFiftySharesGiftCase9:
  definition result.qualifying_value equals $0.11
  definition result.spouse_or_descendant equals true
  definition result.exempt_shares equals true
  assertion result.reduction_amount = $0.10

#[test]
declaration scope OracleFiftySharesGiftCase10:
  result scope Fifty_sharesgift.FiftySharesGift

scope OracleFiftySharesGiftCase10:
  definition result.qualifying_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.exempt_shares equals true
  assertion result.reduction_amount = $95.00

```
