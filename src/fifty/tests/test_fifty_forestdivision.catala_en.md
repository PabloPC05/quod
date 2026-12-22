> Using Fifty_forestdivision

```catala
#[test]
declaration scope Test_FiftyForestDivision_0:
  output result scope Fifty_forestdivision.FiftyForestDivision
scope Test_FiftyForestDivision_0:
  definition result.gross_tax equals $0.00
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyForestDivision_1:
  output result scope Fifty_forestdivision.FiftyForestDivision
scope Test_FiftyForestDivision_1:
  definition result.gross_tax equals $0.01
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyForestDivision_2:
  output result scope Fifty_forestdivision.FiftyForestDivision
scope Test_FiftyForestDivision_2:
  definition result.gross_tax equals $100.50
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $90.45
```

```catala
#[test]
declaration scope Test_FiftyForestDivision_3:
  output result scope Fifty_forestdivision.FiftyForestDivision
scope Test_FiftyForestDivision_3:
  definition result.gross_tax equals $1,234.56
  definition result.qualifying_reorganisation equals true
  definition result.forest_land equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $1,111.10
```

```catala
#[test]
declaration scope Test_FiftyForestDivision_4:
  output result scope Fifty_forestdivision.FiftyForestDivision
scope Test_FiftyForestDivision_4:
  definition result.gross_tax equals $100.00
  definition result.qualifying_reorganisation equals false
  definition result.forest_land equals false
  definition result.approved_management_plan equals false
  assertion result.relief_amount = $0.00
```
