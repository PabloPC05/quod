> Using Fifty_farmdivision

```catala
#[test]
declaration scope OracleFiftyFarmDivisionCase1:
  result scope Fifty_farmdivision.FiftyFarmDivision

scope OracleFiftyFarmDivisionCase1:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $11,111.10

#[test]
declaration scope OracleFiftyFarmDivisionCase2:
  result scope Fifty_farmdivision.FiftyFarmDivision

scope OracleFiftyFarmDivisionCase2:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmDivisionCase3:
  result scope Fifty_farmdivision.FiftyFarmDivision

scope OracleFiftyFarmDivisionCase3:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals false
  definition result.farm_property equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmDivisionCase4:
  result scope Fifty_farmdivision.FiftyFarmDivision

scope OracleFiftyFarmDivisionCase4:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_reorganisation equals false
  definition result.farm_property equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmDivisionCase5:
  result scope Fifty_farmdivision.FiftyFarmDivision

scope OracleFiftyFarmDivisionCase5:
  definition result.gross_tax equals $0.00
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmDivisionCase6:
  result scope Fifty_farmdivision.FiftyFarmDivision

scope OracleFiftyFarmDivisionCase6:
  definition result.gross_tax equals $0.01
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyFarmDivisionCase7:
  result scope Fifty_farmdivision.FiftyFarmDivision

scope OracleFiftyFarmDivisionCase7:
  definition result.gross_tax equals $0.04
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $0.04

#[test]
declaration scope OracleFiftyFarmDivisionCase8:
  result scope Fifty_farmdivision.FiftyFarmDivision

scope OracleFiftyFarmDivisionCase8:
  definition result.gross_tax equals $0.05
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $0.05

#[test]
declaration scope OracleFiftyFarmDivisionCase9:
  result scope Fifty_farmdivision.FiftyFarmDivision

scope OracleFiftyFarmDivisionCase9:
  definition result.gross_tax equals $0.06
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $0.05

#[test]
declaration scope OracleFiftyFarmDivisionCase10:
  result scope Fifty_farmdivision.FiftyFarmDivision

scope OracleFiftyFarmDivisionCase10:
  definition result.gross_tax equals $100.00
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $90.00

```
