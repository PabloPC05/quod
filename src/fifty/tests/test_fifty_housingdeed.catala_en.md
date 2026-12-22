> Using Fifty_housingdeed

```catala
#[test]
declaration scope Test_FiftyHousingDeed_0:
  output result scope Fifty_housingdeed.FiftyHousingDeed
scope Test_FiftyHousingDeed_0:
  definition result.gross_tax equals $0.00
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyHousingDeed_1:
  output result scope Fifty_housingdeed.FiftyHousingDeed
scope Test_FiftyHousingDeed_1:
  definition result.gross_tax equals $0.01
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyHousingDeed_2:
  output result scope Fifty_housingdeed.FiftyHousingDeed
scope Test_FiftyHousingDeed_2:
  definition result.gross_tax equals $100.50
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $50.25
```

```catala
#[test]
declaration scope Test_FiftyHousingDeed_3:
  output result scope Fifty_housingdeed.FiftyHousingDeed
scope Test_FiftyHousingDeed_3:
  definition result.gross_tax equals $1,234.56
  definition result.first_copy equals true
  definition result.property_transfer equals true
  definition result.assessed_price_housing equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $617.28
```

```catala
#[test]
declaration scope Test_FiftyHousingDeed_4:
  output result scope Fifty_housingdeed.FiftyHousingDeed
scope Test_FiftyHousingDeed_4:
  definition result.gross_tax equals $100.00
  definition result.first_copy equals false
  definition result.property_transfer equals false
  definition result.assessed_price_housing equals false
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00
```
