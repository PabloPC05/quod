> Using Fifty_industrialland

```catala
#[test]
declaration scope OracleFiftyIndustrialLandCase1:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase1:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $6,172.84

#[test]
declaration scope OracleFiftyIndustrialLandCase2:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase2:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase3:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase3:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals false
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase4:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase4:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals false
  definition result.expressly_recorded equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase5:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase5:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals false
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase6:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase6:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals false
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase7:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase7:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals false
  definition result.industrial_or_tertiary_use equals false
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase8:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase8:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals false
  definition result.industrial_or_tertiary_use equals false
  definition result.expressly_recorded equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase9:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase9:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase10:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase10:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase11:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase11:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals false
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase12:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase12:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals false
  definition result.expressly_recorded equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase13:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase13:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_reorganisation equals false
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase14:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase14:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_reorganisation equals false
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase15:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase15:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_reorganisation equals false
  definition result.industrial_or_tertiary_use equals false
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase16:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase16:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_reorganisation equals false
  definition result.industrial_or_tertiary_use equals false
  definition result.expressly_recorded equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase17:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase17:
  definition result.gross_tax equals $0.00
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyIndustrialLandCase18:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase18:
  definition result.gross_tax equals $0.01
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyIndustrialLandCase19:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase19:
  definition result.gross_tax equals $0.02
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyIndustrialLandCase20:
  result scope Fifty_industrialland.FiftyIndustrialLand

scope OracleFiftyIndustrialLandCase20:
  definition result.gross_tax equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $50.00

```
