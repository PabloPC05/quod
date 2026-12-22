> Using Fifty_culturalwealth

```catala
#[test]
declaration scope OracleFiftyCulturalWealthCase1:
  result scope Fifty_culturalwealth.FiftyCulturalWealth

scope OracleFiftyCulturalWealthCase1:
  definition result.gross_tax equals $12,345.67
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $11,111.10

#[test]
declaration scope OracleFiftyCulturalWealthCase2:
  result scope Fifty_culturalwealth.FiftyCulturalWealth

scope OracleFiftyCulturalWealthCase2:
  definition result.gross_tax equals $12,345.67
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCulturalWealthCase3:
  result scope Fifty_culturalwealth.FiftyCulturalWealth

scope OracleFiftyCulturalWealthCase3:
  definition result.gross_tax equals $12,345.67
  definition result.full_ownership equals false
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCulturalWealthCase4:
  result scope Fifty_culturalwealth.FiftyCulturalWealth

scope OracleFiftyCulturalWealthCase4:
  definition result.gross_tax equals $12,345.67
  definition result.full_ownership equals false
  definition result.qualifying_cultural_goods equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCulturalWealthCase5:
  result scope Fifty_culturalwealth.FiftyCulturalWealth

scope OracleFiftyCulturalWealthCase5:
  definition result.gross_tax equals $0.00
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyCulturalWealthCase6:
  result scope Fifty_culturalwealth.FiftyCulturalWealth

scope OracleFiftyCulturalWealthCase6:
  definition result.gross_tax equals $0.01
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyCulturalWealthCase7:
  result scope Fifty_culturalwealth.FiftyCulturalWealth

scope OracleFiftyCulturalWealthCase7:
  definition result.gross_tax equals $0.04
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $0.04

#[test]
declaration scope OracleFiftyCulturalWealthCase8:
  result scope Fifty_culturalwealth.FiftyCulturalWealth

scope OracleFiftyCulturalWealthCase8:
  definition result.gross_tax equals $0.05
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $0.05

#[test]
declaration scope OracleFiftyCulturalWealthCase9:
  result scope Fifty_culturalwealth.FiftyCulturalWealth

scope OracleFiftyCulturalWealthCase9:
  definition result.gross_tax equals $0.06
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $0.05

#[test]
declaration scope OracleFiftyCulturalWealthCase10:
  result scope Fifty_culturalwealth.FiftyCulturalWealth

scope OracleFiftyCulturalWealthCase10:
  definition result.gross_tax equals $100.00
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $90.00

```
