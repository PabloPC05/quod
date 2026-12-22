> Using Fifty_housingcooperative

```catala
#[test]
declaration scope OracleFiftyHousingCooperativeCase1:
  result scope Fifty_housingcooperative.FiftyHousingCooperative

scope OracleFiftyHousingCooperativeCase1:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_cooperative equals true
  definition result.qualifying_housing_operation equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyHousingCooperativeCase2:
  result scope Fifty_housingcooperative.FiftyHousingCooperative

scope OracleFiftyHousingCooperativeCase2:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_cooperative equals true
  definition result.qualifying_housing_operation equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingCooperativeCase3:
  result scope Fifty_housingcooperative.FiftyHousingCooperative

scope OracleFiftyHousingCooperativeCase3:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_cooperative equals false
  definition result.qualifying_housing_operation equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingCooperativeCase4:
  result scope Fifty_housingcooperative.FiftyHousingCooperative

scope OracleFiftyHousingCooperativeCase4:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_cooperative equals false
  definition result.qualifying_housing_operation equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingCooperativeCase5:
  result scope Fifty_housingcooperative.FiftyHousingCooperative

scope OracleFiftyHousingCooperativeCase5:
  definition result.gross_tax equals $0.00
  definition result.qualifying_cooperative equals true
  definition result.qualifying_housing_operation equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingCooperativeCase6:
  result scope Fifty_housingcooperative.FiftyHousingCooperative

scope OracleFiftyHousingCooperativeCase6:
  definition result.gross_tax equals $0.01
  definition result.qualifying_cooperative equals true
  definition result.qualifying_housing_operation equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyHousingCooperativeCase7:
  result scope Fifty_housingcooperative.FiftyHousingCooperative

scope OracleFiftyHousingCooperativeCase7:
  definition result.gross_tax equals $100.00
  definition result.qualifying_cooperative equals true
  definition result.qualifying_housing_operation equals true
  assertion result.relief_amount = $100.00

```
