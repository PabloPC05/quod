> Using General_liquidable_base

# Pruebas de LGT_58_2003:2026:art-54

```catala
#[test]
declaration scope Test_GeneralLiquidableBase_1:
  output result scope General_liquidable_base.GeneralLiquidableBase

scope Test_GeneralLiquidableBase_1:
  definition result.taxable_base equals $100.00
  definition result.reductions equals $0.00
  assertion result.liquidable_base = $100.00

#[test]
declaration scope Test_GeneralLiquidableBase_2:
  output result scope General_liquidable_base.GeneralLiquidableBase

scope Test_GeneralLiquidableBase_2:
  definition result.taxable_base equals $100.00
  definition result.reductions equals $10.00
  assertion result.liquidable_base = $90.00

#[test]
declaration scope Test_GeneralLiquidableBase_3:
  output result scope General_liquidable_base.GeneralLiquidableBase

scope Test_GeneralLiquidableBase_3:
  definition result.taxable_base equals $100.00
  definition result.reductions equals $99.99
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_GeneralLiquidableBase_4:
  output result scope General_liquidable_base.GeneralLiquidableBase

scope Test_GeneralLiquidableBase_4:
  definition result.taxable_base equals $100.00
  definition result.reductions equals $100.00
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_GeneralLiquidableBase_5:
  output result scope General_liquidable_base.GeneralLiquidableBase

scope Test_GeneralLiquidableBase_5:
  definition result.taxable_base equals $0.00
  definition result.reductions equals $0.00
  assertion result.liquidable_base = $0.00
```
