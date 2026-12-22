> Using Fifty_culturalwealth

```catala
#[test]
declaration scope Test_FiftyCulturalWealth_0:
  output result scope Fifty_culturalwealth.FiftyCulturalWealth
scope Test_FiftyCulturalWealth_0:
  definition result.gross_tax equals $0.00
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyCulturalWealth_1:
  output result scope Fifty_culturalwealth.FiftyCulturalWealth
scope Test_FiftyCulturalWealth_1:
  definition result.gross_tax equals $0.01
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyCulturalWealth_2:
  output result scope Fifty_culturalwealth.FiftyCulturalWealth
scope Test_FiftyCulturalWealth_2:
  definition result.gross_tax equals $100.50
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $90.45
```

```catala
#[test]
declaration scope Test_FiftyCulturalWealth_3:
  output result scope Fifty_culturalwealth.FiftyCulturalWealth
scope Test_FiftyCulturalWealth_3:
  definition result.gross_tax equals $1,234.56
  definition result.full_ownership equals true
  definition result.qualifying_cultural_goods equals true
  assertion result.relief_amount = $1,111.10
```

```catala
#[test]
declaration scope Test_FiftyCulturalWealth_4:
  output result scope Fifty_culturalwealth.FiftyCulturalWealth
scope Test_FiftyCulturalWealth_4:
  definition result.gross_tax equals $100.00
  definition result.full_ownership equals false
  definition result.qualifying_cultural_goods equals false
  assertion result.relief_amount = $0.00
```
