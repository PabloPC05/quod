> Using Fifty_socialrental

```catala
#[test]
declaration scope Test_FiftySocialRental_0:
  output result scope Fifty_socialrental.FiftySocialRental
scope Test_FiftySocialRental_0:
  definition result.gross_tax equals $0.00
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftySocialRental_1:
  output result scope Fifty_socialrental.FiftySocialRental
scope Test_FiftySocialRental_1:
  definition result.gross_tax equals $0.01
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftySocialRental_2:
  output result scope Fifty_socialrental.FiftySocialRental
scope Test_FiftySocialRental_2:
  definition result.gross_tax equals $100.50
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $99.50
```

```catala
#[test]
declaration scope Test_FiftySocialRental_3:
  output result scope Fifty_socialrental.FiftySocialRental
scope Test_FiftySocialRental_3:
  definition result.gross_tax equals $1,234.56
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $1,222.21
```

```catala
#[test]
declaration scope Test_FiftySocialRental_4:
  output result scope Fifty_socialrental.FiftySocialRental
scope Test_FiftySocialRental_4:
  definition result.gross_tax equals $100.00
  definition result.lease equals false
  definition result.public_social_housing equals false
  assertion result.relief_amount = $0.00
```
