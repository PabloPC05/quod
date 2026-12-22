> Using Fifty_localheritagegift

```catala
#[test]
declaration scope OracleFiftyLocalHeritageGiftCase1:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase1:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $12,222.21

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase2:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase2:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.reduction_amount = $12,222.21

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase3:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase3:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals false
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $12,222.21

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase4:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase4:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals false
  definition result.qualifying_public_donation equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase5:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase5:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals false
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase6:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase6:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals false
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase7:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase7:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals false
  definition result.retention_met equals false
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase8:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase8:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals false
  definition result.retention_met equals false
  definition result.qualifying_public_donation equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase9:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase9:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase10:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase10:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase11:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase11:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals true
  definition result.retention_met equals false
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase12:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase12:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals true
  definition result.retention_met equals false
  definition result.qualifying_public_donation equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase13:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase13:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals false
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase14:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase14:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals false
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase15:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase15:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals false
  definition result.retention_met equals false
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase16:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase16:
  definition result.qualifying_value equals $12,345.67
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals false
  definition result.retention_met equals false
  definition result.qualifying_public_donation equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase17:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase17:
  definition result.qualifying_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase18:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase18:
  definition result.qualifying_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.01

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase19:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase19:
  definition result.qualifying_value equals $0.49
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.49

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase20:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase20:
  definition result.qualifying_value equals $0.50
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.50

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase21:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase21:
  definition result.qualifying_value equals $0.51
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.50

#[test]
declaration scope OracleFiftyLocalHeritageGiftCase22:
  result scope Fifty_localheritagegift.FiftyLocalHeritageGift

scope OracleFiftyLocalHeritageGiftCase22:
  definition result.qualifying_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $99.00

```
