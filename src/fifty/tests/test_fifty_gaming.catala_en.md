> Using Fifty_gaming

```catala
#[test]
declaration scope Test_FiftyGaming_0:
  output result scope Fifty_gaming.FiftyGaming
scope Test_FiftyGaming_0:
  definition result.taxable_base equals $0.00
  definition result.general_gaming equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyGaming_1:
  output result scope Fifty_gaming.FiftyGaming
scope Test_FiftyGaming_1:
  definition result.taxable_base equals $0.01
  definition result.general_gaming equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyGaming_2:
  output result scope Fifty_gaming.FiftyGaming
scope Test_FiftyGaming_2:
  definition result.taxable_base equals $100.50
  definition result.general_gaming equals true
  assertion result.tax_amount = $21.11
```

```catala
#[test]
declaration scope Test_FiftyGaming_3:
  output result scope Fifty_gaming.FiftyGaming
scope Test_FiftyGaming_3:
  definition result.taxable_base equals $1,234.56
  definition result.general_gaming equals true
  assertion result.tax_amount = $259.26
```

```catala
#[test]
declaration scope Test_FiftyGaming_4:
  output result scope Fifty_gaming.FiftyGaming
scope Test_FiftyGaming_4:
  definition result.taxable_base equals $100.00
  definition result.general_gaming equals false
  assertion result.tax_amount = $0.00
```
