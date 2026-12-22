> Using Fifty_protectedwealth

```catala
#[test]
declaration scope Test_FiftyProtectedWealth_0:
  output result scope Fifty_protectedwealth.FiftyProtectedWealth
scope Test_FiftyProtectedWealth_0:
  definition result.gross_tax equals $0.00
  definition result.protected_assets equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyProtectedWealth_1:
  output result scope Fifty_protectedwealth.FiftyProtectedWealth
scope Test_FiftyProtectedWealth_1:
  definition result.gross_tax equals $0.01
  definition result.protected_assets equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyProtectedWealth_2:
  output result scope Fifty_protectedwealth.FiftyProtectedWealth
scope Test_FiftyProtectedWealth_2:
  definition result.gross_tax equals $100.50
  definition result.protected_assets equals true
  assertion result.relief_amount = $99.50
```

```catala
#[test]
declaration scope Test_FiftyProtectedWealth_3:
  output result scope Fifty_protectedwealth.FiftyProtectedWealth
scope Test_FiftyProtectedWealth_3:
  definition result.gross_tax equals $1,234.56
  definition result.protected_assets equals true
  assertion result.relief_amount = $1,222.21
```

```catala
#[test]
declaration scope Test_FiftyProtectedWealth_4:
  output result scope Fifty_protectedwealth.FiftyProtectedWealth
scope Test_FiftyProtectedWealth_4:
  definition result.gross_tax equals $100.00
  definition result.protected_assets equals false
  assertion result.relief_amount = $0.00
```
