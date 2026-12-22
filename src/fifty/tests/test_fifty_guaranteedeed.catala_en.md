> Using Fifty_guaranteedeed

```catala
#[test]
declaration scope Test_FiftyGuaranteeDeed_0:
  output result scope Fifty_guaranteedeed.FiftyGuaranteeDeed
scope Test_FiftyGuaranteeDeed_0:
  definition result.taxable_base equals $0.00
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyGuaranteeDeed_1:
  output result scope Fifty_guaranteedeed.FiftyGuaranteeDeed
scope Test_FiftyGuaranteeDeed_1:
  definition result.taxable_base equals $0.01
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyGuaranteeDeed_2:
  output result scope Fifty_guaranteedeed.FiftyGuaranteeDeed
scope Test_FiftyGuaranteeDeed_2:
  definition result.taxable_base equals $100.50
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $0.10
```

```catala
#[test]
declaration scope Test_FiftyGuaranteeDeed_3:
  output result scope Fifty_guaranteedeed.FiftyGuaranteeDeed
scope Test_FiftyGuaranteeDeed_3:
  definition result.taxable_base equals $1,234.56
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $1.23
```

```catala
#[test]
declaration scope Test_FiftyGuaranteeDeed_4:
  output result scope Fifty_guaranteedeed.FiftyGuaranteeDeed
scope Test_FiftyGuaranteeDeed_4:
  definition result.taxable_base equals $100.00
  definition result.qualifying_guarantee equals false
  definition result.qualifying_priority_change equals false
  assertion result.tax_amount = $0.00
```
