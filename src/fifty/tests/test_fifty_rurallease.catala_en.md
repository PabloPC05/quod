> Using Fifty_rurallease

```catala
#[test]
declaration scope Test_FiftyRuralLease_0:
  output result scope Fifty_rurallease.FiftyRuralLease
scope Test_FiftyRuralLease_0:
  definition result.gross_tax equals $0.00
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyRuralLease_1:
  output result scope Fifty_rurallease.FiftyRuralLease
scope Test_FiftyRuralLease_1:
  definition result.gross_tax equals $0.01
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyRuralLease_2:
  output result scope Fifty_rurallease.FiftyRuralLease
scope Test_FiftyRuralLease_2:
  definition result.gross_tax equals $100.50
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftyRuralLease_3:
  output result scope Fifty_rurallease.FiftyRuralLease
scope Test_FiftyRuralLease_3:
  definition result.gross_tax equals $1,234.56
  definition result.rural_lease equals true
  definition result.farmer equals true
  definition result.agricultural_registration equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftyRuralLease_4:
  output result scope Fifty_rurallease.FiftyRuralLease
scope Test_FiftyRuralLease_4:
  definition result.gross_tax equals $100.00
  definition result.rural_lease equals false
  definition result.farmer equals false
  definition result.agricultural_registration equals false
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00
```
