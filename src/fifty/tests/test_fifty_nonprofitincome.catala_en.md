> Using Fifty_nonprofitincome

```catala
#[test]
declaration scope Test_FiftyNonprofitIncome_0:
  output result scope Fifty_nonprofitincome.FiftyNonprofitIncome
scope Test_FiftyNonprofitIncome_0:
  definition result.taxable_base equals $0.00
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyNonprofitIncome_1:
  output result scope Fifty_nonprofitincome.FiftyNonprofitIncome
scope Test_FiftyNonprofitIncome_1:
  definition result.taxable_base equals $0.01
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyNonprofitIncome_2:
  output result scope Fifty_nonprofitincome.FiftyNonprofitIncome
scope Test_FiftyNonprofitIncome_2:
  definition result.taxable_base equals $100.50
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $10.05
```

```catala
#[test]
declaration scope Test_FiftyNonprofitIncome_3:
  output result scope Fifty_nonprofitincome.FiftyNonprofitIncome
scope Test_FiftyNonprofitIncome_3:
  definition result.taxable_base equals $1,234.56
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $123.46
```

```catala
#[test]
declaration scope Test_FiftyNonprofitIncome_4:
  output result scope Fifty_nonprofitincome.FiftyNonprofitIncome
scope Test_FiftyNonprofitIncome_4:
  definition result.taxable_base equals $100.00
  definition result.non_exempt_business equals false
  assertion result.tax_amount = $0.00
```
