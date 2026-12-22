> Using Fifty_ruralland

```catala
#[test]
declaration scope OracleFiftyRuralLandCase1:
  result scope Fifty_ruralland.FiftyRuralLand

scope OracleFiftyRuralLandCase1:
  definition result.gross_tax equals $12,345.67
  definition result.rural_transfer equals true
  definition result.unrelated_building equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLandCase2:
  result scope Fifty_ruralland.FiftyRuralLand

scope OracleFiftyRuralLandCase2:
  definition result.gross_tax equals $12,345.67
  definition result.rural_transfer equals true
  definition result.unrelated_building equals false
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyRuralLandCase3:
  result scope Fifty_ruralland.FiftyRuralLand

scope OracleFiftyRuralLandCase3:
  definition result.gross_tax equals $12,345.67
  definition result.rural_transfer equals false
  definition result.unrelated_building equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLandCase4:
  result scope Fifty_ruralland.FiftyRuralLand

scope OracleFiftyRuralLandCase4:
  definition result.gross_tax equals $12,345.67
  definition result.rural_transfer equals false
  definition result.unrelated_building equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLandCase5:
  result scope Fifty_ruralland.FiftyRuralLand

scope OracleFiftyRuralLandCase5:
  definition result.gross_tax equals $0.00
  definition result.rural_transfer equals true
  definition result.unrelated_building equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyRuralLandCase6:
  result scope Fifty_ruralland.FiftyRuralLand

scope OracleFiftyRuralLandCase6:
  definition result.gross_tax equals $0.01
  definition result.rural_transfer equals true
  definition result.unrelated_building equals false
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyRuralLandCase7:
  result scope Fifty_ruralland.FiftyRuralLand

scope OracleFiftyRuralLandCase7:
  definition result.gross_tax equals $100.00
  definition result.rural_transfer equals true
  definition result.unrelated_building equals false
  assertion result.relief_amount = $100.00

```
