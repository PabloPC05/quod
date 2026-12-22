> Using Fifty_sportsgoods

```catala
#[test]
declaration scope Test_FiftySportsGoods_0:
  output result scope Fifty_sportsgoods.FiftySportsGoods
scope Test_FiftySportsGoods_0:
  definition result.taxable_base equals $0.00
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftySportsGoods_1:
  output result scope Fifty_sportsgoods.FiftySportsGoods
scope Test_FiftySportsGoods_1:
  definition result.taxable_base equals $0.01
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftySportsGoods_2:
  output result scope Fifty_sportsgoods.FiftySportsGoods
scope Test_FiftySportsGoods_2:
  definition result.taxable_base equals $100.50
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $1.01
```

```catala
#[test]
declaration scope Test_FiftySportsGoods_3:
  output result scope Fifty_sportsgoods.FiftySportsGoods
scope Test_FiftySportsGoods_3:
  definition result.taxable_base equals $1,234.56
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $12.35
```

```catala
#[test]
declaration scope Test_FiftySportsGoods_4:
  output result scope Fifty_sportsgoods.FiftySportsGoods
scope Test_FiftySportsGoods_4:
  definition result.taxable_base equals $100.00
  definition result.essential_sports_goods equals false
  definition result.sports_project equals false
  definition result.holding_years equals 5
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftySportsGoods_5:
  output result scope Fifty_sportsgoods.FiftySportsGoods
scope Test_FiftySportsGoods_5:
  definition result.taxable_base equals $100.00
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 0
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftySportsGoods_6:
  output result scope Fifty_sportsgoods.FiftySportsGoods
scope Test_FiftySportsGoods_6:
  definition result.taxable_base equals $100.00
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 4
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftySportsGoods_7:
  output result scope Fifty_sportsgoods.FiftySportsGoods
scope Test_FiftySportsGoods_7:
  definition result.taxable_base equals $100.00
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $1.00
```

```catala
#[test]
declaration scope Test_FiftySportsGoods_8:
  output result scope Fifty_sportsgoods.FiftySportsGoods
scope Test_FiftySportsGoods_8:
  definition result.taxable_base equals $100.00
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 6
  assertion result.tax_amount = $1.00
```
