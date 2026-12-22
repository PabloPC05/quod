> Using Fifty_publicpolicy

```catala
#[test]
declaration scope Test_FiftyPublicPolicy_0:
  output result scope Fifty_publicpolicy.FiftyPublicPolicy
scope Test_FiftyPublicPolicy_0:
  definition result.gross_tax equals $0.00
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyPublicPolicy_1:
  output result scope Fifty_publicpolicy.FiftyPublicPolicy
scope Test_FiftyPublicPolicy_1:
  definition result.gross_tax equals $0.01
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyPublicPolicy_2:
  output result scope Fifty_publicpolicy.FiftyPublicPolicy
scope Test_FiftyPublicPolicy_2:
  definition result.gross_tax equals $100.50
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftyPublicPolicy_3:
  output result scope Fifty_publicpolicy.FiftyPublicPolicy
scope Test_FiftyPublicPolicy_3:
  definition result.gross_tax equals $1,234.56
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftyPublicPolicy_4:
  output result scope Fifty_publicpolicy.FiftyPublicPolicy
scope Test_FiftyPublicPolicy_4:
  definition result.gross_tax equals $100.00
  definition result.notarial_deed equals false
  definition result.public_company equals false
  definition result.public_policy equals false
  definition result.certificate equals false
  assertion result.relief_amount = $0.00
```
