> Using Fifty_depositdeed

```catala
#[test]
declaration scope OracleFiftyDepositDeedCase1:
  result scope Fifty_depositdeed.FiftyDepositDeed

scope OracleFiftyDepositDeedCase1:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_deposit equals true
  definition result.registry_cancellation equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyDepositDeedCase2:
  result scope Fifty_depositdeed.FiftyDepositDeed

scope OracleFiftyDepositDeedCase2:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_deposit equals true
  definition result.registry_cancellation equals false
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyDepositDeedCase3:
  result scope Fifty_depositdeed.FiftyDepositDeed

scope OracleFiftyDepositDeedCase3:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_deposit equals false
  definition result.registry_cancellation equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyDepositDeedCase4:
  result scope Fifty_depositdeed.FiftyDepositDeed

scope OracleFiftyDepositDeedCase4:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_deposit equals false
  definition result.registry_cancellation equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyDepositDeedCase5:
  result scope Fifty_depositdeed.FiftyDepositDeed

scope OracleFiftyDepositDeedCase5:
  definition result.gross_tax equals $0.00
  definition result.qualifying_deposit equals true
  definition result.registry_cancellation equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyDepositDeedCase6:
  result scope Fifty_depositdeed.FiftyDepositDeed

scope OracleFiftyDepositDeedCase6:
  definition result.gross_tax equals $0.01
  definition result.qualifying_deposit equals true
  definition result.registry_cancellation equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyDepositDeedCase7:
  result scope Fifty_depositdeed.FiftyDepositDeed

scope OracleFiftyDepositDeedCase7:
  definition result.gross_tax equals $100.00
  definition result.qualifying_deposit equals true
  definition result.registry_cancellation equals true
  assertion result.relief_amount = $100.00

```
