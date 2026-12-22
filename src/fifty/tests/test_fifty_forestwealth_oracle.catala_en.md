> Using Fifty_forestwealth

```catala
#[test]
declaration scope OracleFiftyForestWealthCase1:
  result scope Fifty_forestwealth.FiftyForestWealth

scope OracleFiftyForestWealthCase1:
  definition result.gross_tax equals $12,345.67
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $11,728.39

#[test]
declaration scope OracleFiftyForestWealthCase2:
  result scope Fifty_forestwealth.FiftyForestWealth

scope OracleFiftyForestWealthCase2:
  definition result.gross_tax equals $12,345.67
  definition result.forest_property equals true
  definition result.approved_management_plan equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestWealthCase3:
  result scope Fifty_forestwealth.FiftyForestWealth

scope OracleFiftyForestWealthCase3:
  definition result.gross_tax equals $12,345.67
  definition result.forest_property equals false
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestWealthCase4:
  result scope Fifty_forestwealth.FiftyForestWealth

scope OracleFiftyForestWealthCase4:
  definition result.gross_tax equals $12,345.67
  definition result.forest_property equals false
  definition result.approved_management_plan equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestWealthCase5:
  result scope Fifty_forestwealth.FiftyForestWealth

scope OracleFiftyForestWealthCase5:
  definition result.gross_tax equals $0.00
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestWealthCase6:
  result scope Fifty_forestwealth.FiftyForestWealth

scope OracleFiftyForestWealthCase6:
  definition result.gross_tax equals $0.01
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyForestWealthCase7:
  result scope Fifty_forestwealth.FiftyForestWealth

scope OracleFiftyForestWealthCase7:
  definition result.gross_tax equals $0.09
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.09

#[test]
declaration scope OracleFiftyForestWealthCase8:
  result scope Fifty_forestwealth.FiftyForestWealth

scope OracleFiftyForestWealthCase8:
  definition result.gross_tax equals $0.10
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.10

#[test]
declaration scope OracleFiftyForestWealthCase9:
  result scope Fifty_forestwealth.FiftyForestWealth

scope OracleFiftyForestWealthCase9:
  definition result.gross_tax equals $0.11
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.10

#[test]
declaration scope OracleFiftyForestWealthCase10:
  result scope Fifty_forestwealth.FiftyForestWealth

scope OracleFiftyForestWealthCase10:
  definition result.gross_tax equals $100.00
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $95.00

```
