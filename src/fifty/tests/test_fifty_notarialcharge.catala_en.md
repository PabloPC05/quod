> Using Fifty_notarialcharge

```catala
#[test]
declaration scope Test_FiftyNotarialCharge_0:
  output result scope Fifty_notarialcharge.FiftyNotarialCharge
scope Test_FiftyNotarialCharge_0:
  definition result.taxable_base equals $0.00
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyNotarialCharge_1:
  output result scope Fifty_notarialcharge.FiftyNotarialCharge
scope Test_FiftyNotarialCharge_1:
  definition result.taxable_base equals $0.01
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyNotarialCharge_2:
  output result scope Fifty_notarialcharge.FiftyNotarialCharge
scope Test_FiftyNotarialCharge_2:
  definition result.taxable_base equals $100.50
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $1.51
```

```catala
#[test]
declaration scope Test_FiftyNotarialCharge_3:
  output result scope Fifty_notarialcharge.FiftyNotarialCharge
scope Test_FiftyNotarialCharge_3:
  definition result.taxable_base equals $1,234.56
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $18.52
```

```catala
#[test]
declaration scope Test_FiftyNotarialCharge_4:
  output result scope Fifty_notarialcharge.FiftyNotarialCharge
scope Test_FiftyNotarialCharge_4:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals false
  definition result.valuable_object equals false
  definition result.registrable equals false
  definition result.outside_other_taxes equals false
  assertion result.tax_amount = $0.00
```
