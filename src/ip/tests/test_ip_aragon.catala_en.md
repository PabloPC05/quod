> Using Ip_aragon
> Using Fiscal_types
> Using Fiscal_math

# Tests (Coder) — W7-IPC-02 — Ip_aragon

```catala

#[test]
declaration scope Test_Ip_aragon_Boundary_0:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_0:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_1:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_1:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_2:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_2:
  definition result.net_gross_tax equals $299,999.99
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_3:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_3:
  definition result.net_gross_tax equals $300,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_4:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_4:
  definition result.net_gross_tax equals $300,000.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_5:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_5:
  definition result.net_gross_tax equals $699,999.99
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_6:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_6:
  definition result.net_gross_tax equals $700,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_7:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_7:
  definition result.net_gross_tax equals $700,000.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00
#[test]
declaration scope Test_Ip_aragon_ZeroDivisor:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_ZeroDivisor:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $300,000.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_NegativeMoney:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_NegativeMoney:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals -$0.01
  definition result.ceuta_melilla_bonus equals -$0.01
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_ProportionalBonus:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_ProportionalBonus:
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $200.00
  definition result.protected_assets_value equals $100.00
  assertion result.regional_bonus_amount = $495.00

```
