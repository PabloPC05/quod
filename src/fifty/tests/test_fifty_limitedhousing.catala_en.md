> Using Fifty_limitedhousing

```catala
#[test]
declaration scope Test_FiftyLimitedHousing_0:
  output result scope Fifty_limitedhousing.FiftyLimitedHousing
scope Test_FiftyLimitedHousing_0:
  definition result.gross_tax equals $0.00
  definition result.property_transfer equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyLimitedHousing_1:
  output result scope Fifty_limitedhousing.FiftyLimitedHousing
scope Test_FiftyLimitedHousing_1:
  definition result.gross_tax equals $0.01
  definition result.property_transfer equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyLimitedHousing_2:
  output result scope Fifty_limitedhousing.FiftyLimitedHousing
scope Test_FiftyLimitedHousing_2:
  definition result.gross_tax equals $100.50
  definition result.property_transfer equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $50.25
```

```catala
#[test]
declaration scope Test_FiftyLimitedHousing_3:
  output result scope Fifty_limitedhousing.FiftyLimitedHousing
scope Test_FiftyLimitedHousing_3:
  definition result.gross_tax equals $1,234.56
  definition result.property_transfer equals true
  definition result.limited_price_housing equals true
  assertion result.relief_amount = $617.28
```

```catala
#[test]
declaration scope Test_FiftyLimitedHousing_4:
  output result scope Fifty_limitedhousing.FiftyLimitedHousing
scope Test_FiftyLimitedHousing_4:
  definition result.gross_tax equals $100.00
  definition result.property_transfer equals false
  definition result.limited_price_housing equals false
  assertion result.relief_amount = $0.00
```
