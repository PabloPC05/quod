> Using Fifty_protectedwealth

```catala
#[test]
declaration scope OracleFiftyProtectedWealthCase1:
  result scope Fifty_protectedwealth.FiftyProtectedWealth

scope OracleFiftyProtectedWealthCase1:
  definition result.gross_tax equals $12,345.67
  definition result.protected_assets equals true
  assertion result.relief_amount = $12,222.21

#[test]
declaration scope OracleFiftyProtectedWealthCase2:
  result scope Fifty_protectedwealth.FiftyProtectedWealth

scope OracleFiftyProtectedWealthCase2:
  definition result.gross_tax equals $12,345.67
  definition result.protected_assets equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProtectedWealthCase3:
  result scope Fifty_protectedwealth.FiftyProtectedWealth

scope OracleFiftyProtectedWealthCase3:
  definition result.gross_tax equals $0.00
  definition result.protected_assets equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProtectedWealthCase4:
  result scope Fifty_protectedwealth.FiftyProtectedWealth

scope OracleFiftyProtectedWealthCase4:
  definition result.gross_tax equals $0.01
  definition result.protected_assets equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyProtectedWealthCase5:
  result scope Fifty_protectedwealth.FiftyProtectedWealth

scope OracleFiftyProtectedWealthCase5:
  definition result.gross_tax equals $0.49
  definition result.protected_assets equals true
  assertion result.relief_amount = $0.49

#[test]
declaration scope OracleFiftyProtectedWealthCase6:
  result scope Fifty_protectedwealth.FiftyProtectedWealth

scope OracleFiftyProtectedWealthCase6:
  definition result.gross_tax equals $0.50
  definition result.protected_assets equals true
  assertion result.relief_amount = $0.50

#[test]
declaration scope OracleFiftyProtectedWealthCase7:
  result scope Fifty_protectedwealth.FiftyProtectedWealth

scope OracleFiftyProtectedWealthCase7:
  definition result.gross_tax equals $0.51
  definition result.protected_assets equals true
  assertion result.relief_amount = $0.50

#[test]
declaration scope OracleFiftyProtectedWealthCase8:
  result scope Fifty_protectedwealth.FiftyProtectedWealth

scope OracleFiftyProtectedWealthCase8:
  definition result.gross_tax equals $100.00
  definition result.protected_assets equals true
  assertion result.relief_amount = $99.00

```
