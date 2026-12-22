> Using Fifty_sportsgoods

```catala
#[test]
declaration scope OracleFiftySportsGoodsCase1:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase1:
  definition result.taxable_base equals $12,345.67
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 0
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftySportsGoodsCase2:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase2:
  definition result.taxable_base equals $12,345.67
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 4
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftySportsGoodsCase3:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase3:
  definition result.taxable_base equals $12,345.67
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $123.46

#[test]
declaration scope OracleFiftySportsGoodsCase4:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase4:
  definition result.taxable_base equals $12,345.67
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 6
  assertion result.tax_amount = $123.46

#[test]
declaration scope OracleFiftySportsGoodsCase5:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase5:
  definition result.taxable_base equals $12,345.67
  definition result.essential_sports_goods equals false
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftySportsGoodsCase6:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase6:
  definition result.taxable_base equals $12,345.67
  definition result.essential_sports_goods equals true
  definition result.sports_project equals false
  definition result.holding_years equals 5
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftySportsGoodsCase7:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase7:
  definition result.taxable_base equals $0.00
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftySportsGoodsCase8:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase8:
  definition result.taxable_base equals $0.01
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftySportsGoodsCase9:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase9:
  definition result.taxable_base equals $0.49
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftySportsGoodsCase10:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase10:
  definition result.taxable_base equals $0.50
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftySportsGoodsCase11:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase11:
  definition result.taxable_base equals $0.51
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftySportsGoodsCase12:
  result scope Fifty_sportsgoods.FiftySportsGoods

scope OracleFiftySportsGoodsCase12:
  definition result.taxable_base equals $100.00
  definition result.essential_sports_goods equals true
  definition result.sports_project equals true
  definition result.holding_years equals 5
  assertion result.tax_amount = $1.00

```
