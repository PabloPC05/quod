> Using Fifty_limitedhousing

```catala
#[test]
declaration scope OracleFiftyLimitedHousingCase1:
  result scope Fifty_limitedhousing.FiftyLimitedHousing

scope OracleFiftyLimitedHousingCase1:
  definition result.gross_tax equals $12,345.67
  definition result.property_transfer equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $6,172.84

#[test]
declaration scope OracleFiftyLimitedHousingCase2:
  result scope Fifty_limitedhousing.FiftyLimitedHousing

scope OracleFiftyLimitedHousingCase2:
  definition result.gross_tax equals $12,345.67
  definition result.property_transfer equals true
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyLimitedHousingCase3:
  result scope Fifty_limitedhousing.FiftyLimitedHousing

scope OracleFiftyLimitedHousingCase3:
  definition result.gross_tax equals $12,345.67
  definition result.property_transfer equals false
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyLimitedHousingCase4:
  result scope Fifty_limitedhousing.FiftyLimitedHousing

scope OracleFiftyLimitedHousingCase4:
  definition result.gross_tax equals $12,345.67
  definition result.property_transfer equals false
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyLimitedHousingCase5:
  result scope Fifty_limitedhousing.FiftyLimitedHousing

scope OracleFiftyLimitedHousingCase5:
  definition result.gross_tax equals $0.00
  definition result.property_transfer equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyLimitedHousingCase6:
  result scope Fifty_limitedhousing.FiftyLimitedHousing

scope OracleFiftyLimitedHousingCase6:
  definition result.gross_tax equals $0.01
  definition result.property_transfer equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyLimitedHousingCase7:
  result scope Fifty_limitedhousing.FiftyLimitedHousing

scope OracleFiftyLimitedHousingCase7:
  definition result.gross_tax equals $0.02
  definition result.property_transfer equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyLimitedHousingCase8:
  result scope Fifty_limitedhousing.FiftyLimitedHousing

scope OracleFiftyLimitedHousingCase8:
  definition result.gross_tax equals $100.00
  definition result.property_transfer equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $50.00

```
