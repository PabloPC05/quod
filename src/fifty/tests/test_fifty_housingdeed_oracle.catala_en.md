> Using Fifty_housingdeed

```catala
#[test]
declaration scope OracleFiftyHousingDeedCase1:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase1:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $6,172.84

#[test]
declaration scope OracleFiftyHousingDeedCase2:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase2:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $6,172.84

#[test]
declaration scope OracleFiftyHousingDeedCase3:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase3:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals false
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $6,172.84

#[test]
declaration scope OracleFiftyHousingDeedCase4:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase4:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals false
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase5:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase5:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals false
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase6:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase6:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals false
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase7:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase7:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals false
  definition result.assessed_price_housing equals false
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase8:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase8:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.property_transfer equals false
  definition result.assessed_price_housing equals false
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase9:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase9:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase10:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase10:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase11:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase11:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals false
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase12:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase12:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals false
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase13:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase13:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals false
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase14:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase14:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals false
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase15:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase15:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals false
  definition result.assessed_price_housing equals false
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase16:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase16:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.property_transfer equals false
  definition result.assessed_price_housing equals false
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase17:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase17:
  definition result.gross_tax equals $0.00
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyHousingDeedCase18:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase18:
  definition result.gross_tax equals $0.01
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyHousingDeedCase19:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase19:
  definition result.gross_tax equals $0.02
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyHousingDeedCase20:
  result scope Fifty_housingdeed.FiftyHousingDeed

scope OracleFiftyHousingDeedCase20:
  definition result.gross_tax equals $100.00
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $50.00

```
