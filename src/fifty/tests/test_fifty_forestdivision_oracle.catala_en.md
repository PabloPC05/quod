> Using Fifty_forestdivision

```catala
#[test]
declaration scope OracleFiftyForestDivisionCase1:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase1:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $11,111.10

#[test]
declaration scope OracleFiftyForestDivisionCase2:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase2:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestDivisionCase3:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase3:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals false
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestDivisionCase4:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase4:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals false
  definition result.approved_management_plan equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestDivisionCase5:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase5:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals false
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestDivisionCase6:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase6:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals false
  definition result.forest_land equals true
  definition result.approved_management_plan equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestDivisionCase7:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase7:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals false
  definition result.forest_land equals false
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestDivisionCase8:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase8:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals false
  definition result.forest_land equals false
  definition result.approved_management_plan equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestDivisionCase9:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase9:
  definition result.gross_tax equals $0.00
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyForestDivisionCase10:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase10:
  definition result.gross_tax equals $0.01
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyForestDivisionCase11:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase11:
  definition result.gross_tax equals $0.04
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.04

#[test]
declaration scope OracleFiftyForestDivisionCase12:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase12:
  definition result.gross_tax equals $0.05
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.05

#[test]
declaration scope OracleFiftyForestDivisionCase13:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase13:
  definition result.gross_tax equals $0.06
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.05

#[test]
declaration scope OracleFiftyForestDivisionCase14:
  result scope Fifty_forestdivision.FiftyForestDivision

scope OracleFiftyForestDivisionCase14:
  definition result.gross_tax equals $100.00
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $90.00

```
