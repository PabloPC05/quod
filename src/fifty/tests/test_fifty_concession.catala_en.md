> Using Fifty_concession

```catala
#[test]
declaration scope Test_FiftyConcession_0:
  output result scope Fifty_concession.FiftyConcession
scope Test_FiftyConcession_0:
  definition result.taxable_base equals $0.00
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyConcession_1:
  output result scope Fifty_concession.FiftyConcession
scope Test_FiftyConcession_1:
  definition result.taxable_base equals $0.01
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyConcession_2:
  output result scope Fifty_concession.FiftyConcession
scope Test_FiftyConcession_2:
  definition result.taxable_base equals $100.50
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $8.04
```

```catala
#[test]
declaration scope Test_FiftyConcession_3:
  output result scope Fifty_concession.FiftyConcession
scope Test_FiftyConcession_3:
  definition result.taxable_base equals $1,234.56
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $98.76
```

```catala
#[test]
declaration scope Test_FiftyConcession_4:
  output result scope Fifty_concession.FiftyConcession
scope Test_FiftyConcession_4:
  definition result.taxable_base equals $100.00
  definition result.qualifying_concession equals false
  definition result.subsequent_transfer equals false
  assertion result.tax_amount = $0.00
```
