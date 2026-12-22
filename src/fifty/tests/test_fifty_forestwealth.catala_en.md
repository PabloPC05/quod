> Using Fifty_forestwealth

```catala
#[test]
declaration scope Test_FiftyForestWealth_0:
  output result scope Fifty_forestwealth.FiftyForestWealth
scope Test_FiftyForestWealth_0:
  definition result.gross_tax equals $0.00
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyForestWealth_1:
  output result scope Fifty_forestwealth.FiftyForestWealth
scope Test_FiftyForestWealth_1:
  definition result.gross_tax equals $0.01
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyForestWealth_2:
  output result scope Fifty_forestwealth.FiftyForestWealth
scope Test_FiftyForestWealth_2:
  definition result.gross_tax equals $100.50
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $95.48
```

```catala
#[test]
declaration scope Test_FiftyForestWealth_3:
  output result scope Fifty_forestwealth.FiftyForestWealth
scope Test_FiftyForestWealth_3:
  definition result.gross_tax equals $1,234.56
  definition result.forest_property equals true
  definition result.approved_management_plan equals true
  assertion result.relief_amount = $1,172.83
```

```catala
#[test]
declaration scope Test_FiftyForestWealth_4:
  output result scope Fifty_forestwealth.FiftyForestWealth
scope Test_FiftyForestWealth_4:
  definition result.gross_tax equals $100.00
  definition result.forest_property equals false
  definition result.approved_management_plan equals false
  assertion result.relief_amount = $0.00
```
