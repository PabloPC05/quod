> Using Ip_cataluna_bonuses

# W7-IPC-17 · Coder · Ip_cataluna_bonuses

```catala

#[test]
declaration scope Test_IPC17_Quota_Below:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_Quota_Below:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $0.00
  definition result.forest_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC17_Quota_At:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_Quota_At:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $0.00
  definition result.forest_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC17_Quota_Above:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_Quota_Above:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $0.00
  definition result.forest_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.01

#[test]
declaration scope Test_IPC17_Protected:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_Protected:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $100.00
  definition result.forest_assets_value equals $0.00
  assertion result.regional_bonus_amount = $79.20
  assertion result.deductions_and_bonuses_amount = $99.20

#[test]
declaration scope Test_IPC17_Forest:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_Forest:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $0.00
  definition result.forest_assets_value equals $100.00
  assertion result.regional_bonus_amount = $76.00
  assertion result.deductions_and_bonuses_amount = $96.00

#[test]
declaration scope Test_IPC17_Both:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_Both:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $10.00
  definition result.forest_assets_value equals $40.00
  assertion result.regional_bonus_amount = $38.32
  assertion result.deductions_and_bonuses_amount = $58.32

#[test]
declaration scope Test_IPC17_ZeroWealth:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_ZeroWealth:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $15.00
  definition result.forest_assets_value equals $10.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC17_NegativeWealth:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_NegativeWealth:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals -$1.00
  definition result.protected_assets_value equals $15.00
  definition result.forest_assets_value equals $10.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC17_NegativeAssets:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_NegativeAssets:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals -$10.00
  definition result.forest_assets_value equals $25.00
  assertion result.regional_bonus_amount = $19.00
  assertion result.deductions_and_bonuses_amount = $39.00

#[test]
declaration scope Test_IPC17_Exhausted:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_Exhausted:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $120.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $0.00
  definition result.forest_assets_value equals $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC17_SingleRounding:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_SingleRounding:
  definition result.net_gross_tax equals $20.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $50.00
  definition result.forest_assets_value equals $50.00
  assertion result.regional_bonus_amount = $0.01
  assertion result.deductions_and_bonuses_amount = $20.01

#[test]
declaration scope Test_IPC17_CombinedCap:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_CombinedCap:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $80.00
  definition result.forest_assets_value equals $80.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC17_ProtectedCap_Below:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_ProtectedCap_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $99.99
  definition result.forest_assets_value equals $0.00
  assertion result.regional_bonus_amount = $98.99
  assertion result.deductions_and_bonuses_amount = $98.99

#[test]
declaration scope Test_IPC17_ForestCap_Below:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_ForestCap_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $0.00
  definition result.forest_assets_value equals $99.99
  assertion result.regional_bonus_amount = $94.99
  assertion result.deductions_and_bonuses_amount = $94.99

#[test]
declaration scope Test_IPC17_ProtectedCap_At:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_ProtectedCap_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $100.00
  definition result.forest_assets_value equals $0.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.deductions_and_bonuses_amount = $99.00

#[test]
declaration scope Test_IPC17_ForestCap_At:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_ForestCap_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $0.00
  definition result.forest_assets_value equals $100.00
  assertion result.regional_bonus_amount = $95.00
  assertion result.deductions_and_bonuses_amount = $95.00

#[test]
declaration scope Test_IPC17_ProtectedCap_Above:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_ProtectedCap_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $100.01
  definition result.forest_assets_value equals $0.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.deductions_and_bonuses_amount = $99.00

#[test]
declaration scope Test_IPC17_ForestCap_Above:
  result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_IPC17_ForestCap_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $100.00
  definition result.protected_assets_value equals $0.00
  definition result.forest_assets_value equals $100.01
  assertion result.regional_bonus_amount = $95.00
  assertion result.deductions_and_bonuses_amount = $95.00
```
