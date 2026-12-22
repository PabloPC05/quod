> Using Fifty_ruralland

```catala
#[test]
declaration scope Test_FiftyRuralLand_0:
  output result scope Fifty_ruralland.FiftyRuralLand
scope Test_FiftyRuralLand_0:
  definition result.gross_tax equals $0.00
  definition result.rural_transfer equals true
  definition result.unrelated_building equals false
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyRuralLand_1:
  output result scope Fifty_ruralland.FiftyRuralLand
scope Test_FiftyRuralLand_1:
  definition result.gross_tax equals $0.01
  definition result.rural_transfer equals true
  definition result.unrelated_building equals false
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyRuralLand_2:
  output result scope Fifty_ruralland.FiftyRuralLand
scope Test_FiftyRuralLand_2:
  definition result.gross_tax equals $100.50
  definition result.rural_transfer equals true
  definition result.unrelated_building equals false
  assertion result.relief_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftyRuralLand_3:
  output result scope Fifty_ruralland.FiftyRuralLand
scope Test_FiftyRuralLand_3:
  definition result.gross_tax equals $1,234.56
  definition result.rural_transfer equals true
  definition result.unrelated_building equals false
  assertion result.relief_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftyRuralLand_4:
  output result scope Fifty_ruralland.FiftyRuralLand
scope Test_FiftyRuralLand_4:
  definition result.gross_tax equals $100.00
  definition result.rural_transfer equals false
  definition result.unrelated_building equals false
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyRuralLand_5:
  output result scope Fifty_ruralland.FiftyRuralLand
scope Test_FiftyRuralLand_5:
  definition result.gross_tax equals $100.00
  definition result.rural_transfer equals true
  definition result.unrelated_building equals true
  assertion result.relief_amount = $0.00
```
