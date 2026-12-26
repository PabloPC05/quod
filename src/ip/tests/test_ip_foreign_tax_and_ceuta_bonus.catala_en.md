> Using Ip_foreign_tax_and_ceuta_bonus

# Tests (Coder) — W5-IP-18 Deducción por impuestos satisfechos en el extranjero y bonificación de la cuota en Ceuta y Melilla

```catala
#[test]
declaration scope Test_W5IP18_Foreign_Rate_Zero_Divisor:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Foreign_Rate_Zero_Divisor:
  definition result.foreign_tax_paid equals $10.00
  definition result.gross_tax equals $5.00
  definition result.liquidable_base equals $0.00
  definition result.foreign_taxed_liquidable_base equals $20.00
  definition result.international_treaty_provides_otherwise equals false
  definition result.treaty_deduction_amount equals $0.00
  assertion result.effective_average_rate = 0.0
  assertion result.deduction_amount = $0.00

#[test]
declaration scope Test_W5IP18_Foreign_Rate_At_Zero_Base_Below_By_Cent:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Foreign_Rate_At_Zero_Base_Below_By_Cent:
  definition result.foreign_tax_paid equals $10.00
  definition result.gross_tax equals $5.00
  definition result.liquidable_base equals -$0.01
  definition result.foreign_taxed_liquidable_base equals $20.00
  definition result.international_treaty_provides_otherwise equals false
  definition result.treaty_deduction_amount equals $0.00
  assertion result.effective_average_rate = 0.0
  assertion result.deduction_amount = $0.00

#[test]
declaration scope Test_W5IP18_Foreign_Rate_At_Zero_Base_Above_By_Cent:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Foreign_Rate_At_Zero_Base_Above_By_Cent:
  definition result.foreign_tax_paid equals $10.00
  definition result.gross_tax equals $5.00
  definition result.liquidable_base equals $0.01
  definition result.foreign_taxed_liquidable_base equals $20.00
  definition result.international_treaty_provides_otherwise equals false
  definition result.treaty_deduction_amount equals $0.00
  assertion result.effective_average_rate = 50000.0
  assertion result.deduction_amount = $10.00

#[test]
declaration scope Test_W5IP18_Foreign_Effective_Rate_Two_Decimals:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Foreign_Effective_Rate_Two_Decimals:
  definition result.foreign_tax_paid equals $50.00
  definition result.gross_tax equals $100.00
  definition result.liquidable_base equals $400.00
  definition result.foreign_taxed_liquidable_base equals $400.00
  definition result.international_treaty_provides_otherwise equals false
  definition result.treaty_deduction_amount equals $0.00
  assertion result.effective_average_rate = 25.0
  assertion result.deduction_amount = $50.00

#[test]
declaration scope Test_W5IP18_Foreign_Effective_Rate_Rounds_To_Two_Decimals:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Foreign_Effective_Rate_Rounds_To_Two_Decimals:
  definition result.foreign_tax_paid equals $100.00
  definition result.gross_tax equals $1.00
  definition result.liquidable_base equals $8.10
  definition result.foreign_taxed_liquidable_base equals $8.10
  definition result.international_treaty_provides_otherwise equals false
  definition result.treaty_deduction_amount equals $0.00
  assertion result.effective_average_rate = 12.35
  assertion result.deduction_amount = $1.00

#[test]
declaration scope Test_W5IP18_Foreign_Treaty_UsesCallerResolvedInputs:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Foreign_Treaty_UsesCallerResolvedInputs:
  definition result.foreign_tax_paid equals $50.00
  definition result.gross_tax equals $100.00
  definition result.liquidable_base equals $400.00
  definition result.foreign_taxed_liquidable_base equals $400.00
  definition result.international_treaty_provides_otherwise equals true
  definition result.treaty_deduction_amount equals $25.00
  assertion result.deduction_amount = $25.00

#[test]
declaration scope Test_W5IP18_Foreign_Negative_Amounts_Floored_At_Zero:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Foreign_Negative_Amounts_Floored_At_Zero:
  definition result.foreign_tax_paid equals -$10.00
  definition result.gross_tax equals -$100.00
  definition result.liquidable_base equals $400.00
  definition result.foreign_taxed_liquidable_base equals -$400.00
  definition result.international_treaty_provides_otherwise equals false
  definition result.treaty_deduction_amount equals $0.00
  assertion result.effective_average_rate = 0.0
  assertion result.deduction_amount = $0.00

#[test]
declaration scope Test_W5IP18_Ceuta_Bonus_Zero_Assets:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Bonus_Zero_Assets:
  definition result.ceuta_melilla_assets_value equals $0.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.00
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.asset_share = 0.0
  assertion result.bonus_amount = $0.00

#[test]
declaration scope Test_W5IP18_Ceuta_Bonus_Zero_Quota_At_Full_Share:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Bonus_Zero_Quota_At_Full_Share:
  definition result.ceuta_melilla_assets_value equals $100.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $0.00
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.asset_share = 1.0
  assertion result.bonus_amount = $0.00

#[test]
declaration scope Test_W5IP18_Ceuta_Bonus_75_Percent_At_Threshold:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Bonus_75_Percent_At_Threshold:
  definition result.ceuta_melilla_assets_value equals $100.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.00
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.asset_share = 1.0
  assertion result.bonus_amount = $75.00

#[test]
declaration scope Test_W5IP18_Ceuta_Bonus_One_Cent_Below_75:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Bonus_One_Cent_Below_75:
  definition result.ceuta_melilla_assets_value equals $100.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $99.99
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.bonus_amount = $74.99

#[test]
declaration scope Test_W5IP18_Ceuta_Bonus_One_Cent_Above_75:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Bonus_One_Cent_Above_75:
  definition result.ceuta_melilla_assets_value equals $100.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.01
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.bonus_amount = $75.01

#[test]
declaration scope Test_W5IP18_Ceuta_Nonresident_No_Qualifying_Asset:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Nonresident_No_Qualifying_Asset:
  definition result.ceuta_melilla_assets_value equals $100.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.00
  definition result.taxpayer_resides_in_city equals false
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.bonus_amount = $0.00

#[test]
declaration scope Test_W5IP18_Ceuta_Nonresident_Qualifying_Asset:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Nonresident_Qualifying_Asset:
  definition result.ceuta_melilla_assets_value equals $100.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.00
  definition result.taxpayer_resides_in_city equals false
  definition result.shares_or_permanent_establishment_in_city equals true
  assertion result.bonus_amount = $75.00

#[test]
declaration scope Test_W5IP18_Ceuta_Negative_Amounts_Floored_At_Zero:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Negative_Amounts_Floored_At_Zero:
  definition result.ceuta_melilla_assets_value equals -$1.00
  definition result.total_computable_assets_value equals -$1.00
  definition result.gross_tax equals -$1.00
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.asset_share = 0.0
  assertion result.bonus_amount = $0.00
```
