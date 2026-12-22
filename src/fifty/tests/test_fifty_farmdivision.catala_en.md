> Using Fifty_farmdivision

```catala
#[test]
declaration scope Test_FiftyFarmDivision_0:
  output result scope Fifty_farmdivision.FiftyFarmDivision
scope Test_FiftyFarmDivision_0:
  definition result.gross_tax equals $0.00
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyFarmDivision_1:
  output result scope Fifty_farmdivision.FiftyFarmDivision
scope Test_FiftyFarmDivision_1:
  definition result.gross_tax equals $0.01
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyFarmDivision_2:
  output result scope Fifty_farmdivision.FiftyFarmDivision
scope Test_FiftyFarmDivision_2:
  definition result.gross_tax equals $100.50
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $90.45
```

```catala
#[test]
declaration scope Test_FiftyFarmDivision_3:
  output result scope Fifty_farmdivision.FiftyFarmDivision
scope Test_FiftyFarmDivision_3:
  definition result.gross_tax equals $1,234.56
  definition result.qualifying_reorganisation equals true
  definition result.farm_property equals true
  assertion result.relief_amount = $1,111.10
```

```catala
#[test]
declaration scope Test_FiftyFarmDivision_4:
  output result scope Fifty_farmdivision.FiftyFarmDivision
scope Test_FiftyFarmDivision_4:
  definition result.gross_tax equals $100.00
  definition result.qualifying_reorganisation equals false
  definition result.farm_property equals false
  assertion result.relief_amount = $0.00
```
