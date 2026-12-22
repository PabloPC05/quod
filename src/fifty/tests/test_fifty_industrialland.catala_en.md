> Using Fifty_industrialland

```catala
#[test]
declaration scope Test_FiftyIndustrialLand_0:
  output result scope Fifty_industrialland.FiftyIndustrialLand
scope Test_FiftyIndustrialLand_0:
  definition result.gross_tax equals $0.00
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyIndustrialLand_1:
  output result scope Fifty_industrialland.FiftyIndustrialLand
scope Test_FiftyIndustrialLand_1:
  definition result.gross_tax equals $0.01
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyIndustrialLand_2:
  output result scope Fifty_industrialland.FiftyIndustrialLand
scope Test_FiftyIndustrialLand_2:
  definition result.gross_tax equals $100.50
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $50.25
```

```catala
#[test]
declaration scope Test_FiftyIndustrialLand_3:
  output result scope Fifty_industrialland.FiftyIndustrialLand
scope Test_FiftyIndustrialLand_3:
  definition result.gross_tax equals $1,234.56
  definition result.first_copy equals true
  definition result.qualifying_reorganisation equals true
  definition result.industrial_or_tertiary_use equals true
  definition result.expressly_recorded equals true
  assertion result.relief_amount = $617.28
```

```catala
#[test]
declaration scope Test_FiftyIndustrialLand_4:
  output result scope Fifty_industrialland.FiftyIndustrialLand
scope Test_FiftyIndustrialLand_4:
  definition result.gross_tax equals $100.00
  definition result.first_copy equals false
  definition result.qualifying_reorganisation equals false
  definition result.industrial_or_tertiary_use equals false
  definition result.expressly_recorded equals false
  assertion result.relief_amount = $0.00
```
