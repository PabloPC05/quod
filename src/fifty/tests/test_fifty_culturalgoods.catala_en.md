> Using Fifty_culturalgoods

```catala
#[test]
declaration scope Test_FiftyCulturalGoods_0:
  output result scope Fifty_culturalgoods.FiftyCulturalGoods
scope Test_FiftyCulturalGoods_0:
  definition result.taxable_base equals $0.00
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyCulturalGoods_1:
  output result scope Fifty_culturalgoods.FiftyCulturalGoods
scope Test_FiftyCulturalGoods_1:
  definition result.taxable_base equals $0.01
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyCulturalGoods_2:
  output result scope Fifty_culturalgoods.FiftyCulturalGoods
scope Test_FiftyCulturalGoods_2:
  definition result.taxable_base equals $100.50
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $1.01
```

```catala
#[test]
declaration scope Test_FiftyCulturalGoods_3:
  output result scope Fifty_culturalgoods.FiftyCulturalGoods
scope Test_FiftyCulturalGoods_3:
  definition result.taxable_base equals $1,234.56
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $12.35
```

```catala
#[test]
declaration scope Test_FiftyCulturalGoods_4:
  output result scope Fifty_culturalgoods.FiftyCulturalGoods
scope Test_FiftyCulturalGoods_4:
  definition result.taxable_base equals $100.00
  definition result.registered_goods equals false
  definition result.cultural_project equals false
  assertion result.tax_amount = $0.00
```
