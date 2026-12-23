> Using Ip_liquidable_base

# Tests (Coder) — W5-IP-16 — Base liquidable y mínimo exento estatal del art. 28

```catala
#[test]
declaration scope Test_Liquidable_Base_Zero:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_Liquidable_Base_Zero:
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals $700,000.00
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_Liquidable_Base_Below:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_Liquidable_Base_Below:
  definition result.taxable_base equals $699999.99
  definition result.exempt_minimum equals $700,000.00
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_Liquidable_Base_At:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_Liquidable_Base_At:
  definition result.taxable_base equals $700000.00
  definition result.exempt_minimum equals $700,000.00
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_Liquidable_Base_Above:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_Liquidable_Base_Above:
  definition result.taxable_base equals $700000.01
  definition result.exempt_minimum equals $700,000.00
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_Regional_Minimum_Personal:
  output result scope Ip_liquidable_base.IpExemptMinimum

scope Test_Regional_Minimum_Personal:
  definition result.regional_minimum_approved equals true
  definition result.regional_minimum_amount equals $500,000.00
  definition result.taxes_under_real_obligation equals false
  assertion result.exempt_minimum = $500,000.00
  assertion result.statutory_minimum_applied = false

#[test]
declaration scope Test_Real_Obligation_State_Minimum:
  output result scope Ip_liquidable_base.IpExemptMinimum

scope Test_Real_Obligation_State_Minimum:
  definition result.regional_minimum_approved equals true
  definition result.regional_minimum_amount equals $500,000.00
  definition result.taxes_under_real_obligation equals true
  assertion result.exempt_minimum = $700,000.00
  assertion result.statutory_minimum_applied = true

#[test]
declaration scope Test_Negative_Taxable_Base_Floor:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_Negative_Taxable_Base_Floor:
  definition result.taxable_base equals -$1.00
  definition result.exempt_minimum equals $700,000.00
  assertion result.liquidable_base = $0.00
```
