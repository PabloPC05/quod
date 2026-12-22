> Using Fifty_successionagreement

```catala
#[test]
declaration scope Test_FiftySuccessionAgreement_0:
  output result scope Fifty_successionagreement.FiftySuccessionAgreement
scope Test_FiftySuccessionAgreement_0:
  definition result.gross_tax equals $0.00
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftySuccessionAgreement_1:
  output result scope Fifty_successionagreement.FiftySuccessionAgreement
scope Test_FiftySuccessionAgreement_1:
  definition result.gross_tax equals $0.01
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftySuccessionAgreement_2:
  output result scope Fifty_successionagreement.FiftySuccessionAgreement
scope Test_FiftySuccessionAgreement_2:
  definition result.gross_tax equals $100.50
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $75.38
```

```catala
#[test]
declaration scope Test_FiftySuccessionAgreement_3:
  output result scope Fifty_successionagreement.FiftySuccessionAgreement
scope Test_FiftySuccessionAgreement_3:
  definition result.gross_tax equals $1,234.56
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $925.92
```

```catala
#[test]
declaration scope Test_FiftySuccessionAgreement_4:
  output result scope Fifty_successionagreement.FiftySuccessionAgreement
scope Test_FiftySuccessionAgreement_4:
  definition result.gross_tax equals $100.00
  definition result.first_copy equals false
  definition result.post_death_succession_agreement equals false
  assertion result.relief_amount = $0.00
```
