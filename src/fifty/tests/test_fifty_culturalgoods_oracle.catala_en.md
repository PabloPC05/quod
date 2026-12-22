> Using Fifty_culturalgoods

```catala
#[test]
declaration scope OracleFiftyCulturalGoodsCase1:
  result scope Fifty_culturalgoods.FiftyCulturalGoods

scope OracleFiftyCulturalGoodsCase1:
  definition result.taxable_base equals $12,345.67
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $123.46

#[test]
declaration scope OracleFiftyCulturalGoodsCase2:
  result scope Fifty_culturalgoods.FiftyCulturalGoods

scope OracleFiftyCulturalGoodsCase2:
  definition result.taxable_base equals $12,345.67
  definition result.registered_goods equals true
  definition result.cultural_project equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyCulturalGoodsCase3:
  result scope Fifty_culturalgoods.FiftyCulturalGoods

scope OracleFiftyCulturalGoodsCase3:
  definition result.taxable_base equals $12,345.67
  definition result.registered_goods equals false
  definition result.cultural_project equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyCulturalGoodsCase4:
  result scope Fifty_culturalgoods.FiftyCulturalGoods

scope OracleFiftyCulturalGoodsCase4:
  definition result.taxable_base equals $12,345.67
  definition result.registered_goods equals false
  definition result.cultural_project equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyCulturalGoodsCase5:
  result scope Fifty_culturalgoods.FiftyCulturalGoods

scope OracleFiftyCulturalGoodsCase5:
  definition result.taxable_base equals $0.00
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyCulturalGoodsCase6:
  result scope Fifty_culturalgoods.FiftyCulturalGoods

scope OracleFiftyCulturalGoodsCase6:
  definition result.taxable_base equals $0.01
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyCulturalGoodsCase7:
  result scope Fifty_culturalgoods.FiftyCulturalGoods

scope OracleFiftyCulturalGoodsCase7:
  definition result.taxable_base equals $0.49
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyCulturalGoodsCase8:
  result scope Fifty_culturalgoods.FiftyCulturalGoods

scope OracleFiftyCulturalGoodsCase8:
  definition result.taxable_base equals $0.50
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyCulturalGoodsCase9:
  result scope Fifty_culturalgoods.FiftyCulturalGoods

scope OracleFiftyCulturalGoodsCase9:
  definition result.taxable_base equals $0.51
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyCulturalGoodsCase10:
  result scope Fifty_culturalgoods.FiftyCulturalGoods

scope OracleFiftyCulturalGoodsCase10:
  definition result.taxable_base equals $100.00
  definition result.registered_goods equals true
  definition result.cultural_project equals true
  assertion result.tax_amount = $1.00

```
