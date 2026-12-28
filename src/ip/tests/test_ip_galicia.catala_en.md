> Using Ip_galicia
> Using Fiscal_math
> Using Ip_liquidable_base
> Using Ip_gross_tax

# W7-IPC-12 · Coder · Ip_galicia

```catala

#[test]
declaration scope Test_IPC12_Parameters:
  parameters scope Ip_galicia.IpGaliciaParameters

scope Test_IPC12_Parameters:
  assertion parameters.regional_minimum_approved = true
  assertion parameters.regional_minimum_amount = $700,000.00
  assertion parameters.regional_scale_approved = true
  assertion (List.nth_element of parameters.regional_scale_brackets, 1) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.20% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 2) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.30% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 3) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.50% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 4) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.90% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 5) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.30% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 6) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.70% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 7) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.10% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 8) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.50% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 9) = Absent

#[test]
declaration scope Test_IPC12_Minimum_0_Zero:
  parameters scope Ip_galicia.IpGaliciaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC12_Minimum_0_Zero:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC12_Minimum_0_Below:
  parameters scope Ip_galicia.IpGaliciaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC12_Minimum_0_Below:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $699,999.99
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC12_Minimum_0_At:
  parameters scope Ip_galicia.IpGaliciaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC12_Minimum_0_At:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $700,000.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC12_Minimum_0_Above:
  parameters scope Ip_galicia.IpGaliciaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC12_Minimum_0_Above:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $700,000.01
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_IPC12_Row_1_Below:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_1_Below:
  definition regional.liquidable_base equals -$0.01
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC12_Row_1_At:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax
  parameters scope Ip_galicia.IpGaliciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC12_Row_1_At:
  definition regional.liquidable_base equals $0.00
  definition generic.liquidable_base equals $0.00
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $0.00
  assertion generic.gross_tax = $0.00

#[test]
declaration scope Test_IPC12_Row_1_Above:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_1_Above:
  definition regional.liquidable_base equals $0.01
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC12_Row_1_Rate:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_1_Rate:
  definition regional.liquidable_base equals $10,000.00
  assertion regional.regional_gross_tax = $20.00

#[test]
declaration scope Test_IPC12_Row_2_Below:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_2_Below:
  definition regional.liquidable_base equals $167,129.44
  assertion regional.regional_gross_tax = $334.26

#[test]
declaration scope Test_IPC12_Row_2_At:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax
  parameters scope Ip_galicia.IpGaliciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC12_Row_2_At:
  definition regional.liquidable_base equals $167,129.45
  definition generic.liquidable_base equals $167,129.45
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $334.26
  assertion generic.gross_tax = $334.26

#[test]
declaration scope Test_IPC12_Row_2_Above:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_2_Above:
  definition regional.liquidable_base equals $167,129.46
  assertion regional.regional_gross_tax = $334.26

#[test]
declaration scope Test_IPC12_Row_2_Rate:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_2_Rate:
  definition regional.liquidable_base equals $177,129.45
  assertion regional.regional_gross_tax = $364.26

#[test]
declaration scope Test_IPC12_Row_3_Below:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_3_Below:
  definition regional.liquidable_base equals $334,252.87
  assertion regional.regional_gross_tax = $835.63

#[test]
declaration scope Test_IPC12_Row_3_At:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax
  parameters scope Ip_galicia.IpGaliciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC12_Row_3_At:
  definition regional.liquidable_base equals $334,252.88
  definition generic.liquidable_base equals $334,252.88
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $835.63
  assertion generic.gross_tax = $835.63

#[test]
declaration scope Test_IPC12_Row_3_Above:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_3_Above:
  definition regional.liquidable_base equals $334,252.89
  assertion regional.regional_gross_tax = $835.63

#[test]
declaration scope Test_IPC12_Row_3_Rate:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_3_Rate:
  definition regional.liquidable_base equals $344,252.88
  assertion regional.regional_gross_tax = $885.63

#[test]
declaration scope Test_IPC12_Row_4_Below:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_4_Below:
  definition regional.liquidable_base equals $668,499.74
  assertion regional.regional_gross_tax = $2,506.86

#[test]
declaration scope Test_IPC12_Row_4_At:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax
  parameters scope Ip_galicia.IpGaliciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC12_Row_4_At:
  definition regional.liquidable_base equals $668,499.75
  definition generic.liquidable_base equals $668,499.75
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $2,506.86
  assertion generic.gross_tax = $2,506.86

#[test]
declaration scope Test_IPC12_Row_4_Above:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_4_Above:
  definition regional.liquidable_base equals $668,499.76
  assertion regional.regional_gross_tax = $2,506.86

#[test]
declaration scope Test_IPC12_Row_4_Rate:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_4_Rate:
  definition regional.liquidable_base equals $678,499.75
  assertion regional.regional_gross_tax = $2,596.86

#[test]
declaration scope Test_IPC12_Row_5_Below:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_5_Below:
  definition regional.liquidable_base equals $1,336,999.50
  assertion regional.regional_gross_tax = $8,523.36

#[test]
declaration scope Test_IPC12_Row_5_At:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax
  parameters scope Ip_galicia.IpGaliciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC12_Row_5_At:
  definition regional.liquidable_base equals $1,336,999.51
  definition generic.liquidable_base equals $1,336,999.51
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $8,523.36
  assertion generic.gross_tax = $8,523.36

#[test]
declaration scope Test_IPC12_Row_5_Above:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_5_Above:
  definition regional.liquidable_base equals $1,336,999.52
  assertion regional.regional_gross_tax = $8,523.36

#[test]
declaration scope Test_IPC12_Row_5_Rate:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_5_Rate:
  definition regional.liquidable_base equals $1,346,999.51
  assertion regional.regional_gross_tax = $8,653.36

#[test]
declaration scope Test_IPC12_Row_6_Below:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_6_Below:
  definition regional.liquidable_base equals $2,673,999.00
  assertion regional.regional_gross_tax = $25,904.35

#[test]
declaration scope Test_IPC12_Row_6_At:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax
  parameters scope Ip_galicia.IpGaliciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC12_Row_6_At:
  definition regional.liquidable_base equals $2,673,999.01
  definition generic.liquidable_base equals $2,673,999.01
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $25,904.35
  assertion generic.gross_tax = $25,904.35

#[test]
declaration scope Test_IPC12_Row_6_Above:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_6_Above:
  definition regional.liquidable_base equals $2,673,999.02
  assertion regional.regional_gross_tax = $25,904.35

#[test]
declaration scope Test_IPC12_Row_6_Rate:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_6_Rate:
  definition regional.liquidable_base equals $2,683,999.01
  assertion regional.regional_gross_tax = $26,074.35

#[test]
declaration scope Test_IPC12_Row_7_Below:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_7_Below:
  definition regional.liquidable_base equals $5,347,998.02
  assertion regional.regional_gross_tax = $71,362.33

#[test]
declaration scope Test_IPC12_Row_7_At:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax
  parameters scope Ip_galicia.IpGaliciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC12_Row_7_At:
  definition regional.liquidable_base equals $5,347,998.03
  definition generic.liquidable_base equals $5,347,998.03
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $71,362.33
  assertion generic.gross_tax = $71,362.33

#[test]
declaration scope Test_IPC12_Row_7_Above:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_7_Above:
  definition regional.liquidable_base equals $5,347,998.04
  assertion regional.regional_gross_tax = $71,362.33

#[test]
declaration scope Test_IPC12_Row_7_Rate:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_7_Rate:
  definition regional.liquidable_base equals $5,357,998.03
  assertion regional.regional_gross_tax = $71,572.33

#[test]
declaration scope Test_IPC12_Row_8_Below:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_8_Below:
  definition regional.liquidable_base equals $10,695,996.05
  assertion regional.regional_gross_tax = $183,670.29

#[test]
declaration scope Test_IPC12_Row_8_At:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax
  parameters scope Ip_galicia.IpGaliciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC12_Row_8_At:
  definition regional.liquidable_base equals $10,695,996.06
  definition generic.liquidable_base equals $10,695,996.06
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $183,670.29
  assertion generic.gross_tax = $183,670.29

#[test]
declaration scope Test_IPC12_Row_8_Above:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_8_Above:
  definition regional.liquidable_base equals $10,695,996.07
  assertion regional.regional_gross_tax = $183,670.29

#[test]
declaration scope Test_IPC12_Row_8_Rate:
  regional scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_IPC12_Row_8_Rate:
  definition regional.liquidable_base equals $10,705,996.06
  assertion regional.regional_gross_tax = $184,020.29

#[test]
declaration scope Test_IPC12_Quota_Below:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Quota_Below:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $0.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC12_Quota_At:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Quota_At:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $0.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC12_Quota_Above:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Quota_Above:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $0.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.01

#[test]
declaration scope Test_IPC12_NoSolidarity_Below:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_NoSolidarity_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $23.99
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $20.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $24.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $16.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $76.00

#[test]
declaration scope Test_IPC12_NoSolidarity_At:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_NoSolidarity_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $24.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $20.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $24.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $16.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $76.00

#[test]
declaration scope Test_IPC12_NoSolidarity_Above:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_NoSolidarity_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $24.01
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $20.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $24.00
  assertion result.provisional_itsgf_tax_due = $0.01
  assertion result.regional_deduction_amount = $16.00
  assertion result.regional_bonus_amount = $39.99
  assertion result.deductions_and_bonuses_amount = $75.99

#[test]
declaration scope Test_IPC12_Bonus_Below:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Bonus_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $63.99
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $20.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $24.00
  assertion result.provisional_itsgf_tax_due = $39.99
  assertion result.regional_deduction_amount = $16.00
  assertion result.regional_bonus_amount = $0.01
  assertion result.deductions_and_bonuses_amount = $36.01

#[test]
declaration scope Test_IPC12_Bonus_At:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Bonus_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $64.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $20.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $24.00
  assertion result.provisional_itsgf_tax_due = $40.00
  assertion result.regional_deduction_amount = $16.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $36.00

#[test]
declaration scope Test_IPC12_Bonus_Above:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Bonus_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $64.01
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $20.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $24.00
  assertion result.provisional_itsgf_tax_due = $40.01
  assertion result.regional_deduction_amount = $15.99
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $35.99

#[test]
declaration scope Test_IPC12_AllRelief_Below:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_AllRelief_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $79.99
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $20.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $24.00
  assertion result.provisional_itsgf_tax_due = $55.99
  assertion result.regional_deduction_amount = $0.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.01

#[test]
declaration scope Test_IPC12_AllRelief_At:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_AllRelief_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $80.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $20.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $24.00
  assertion result.provisional_itsgf_tax_due = $56.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC12_AllRelief_Above:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_AllRelief_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $80.01
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $20.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $24.00
  assertion result.provisional_itsgf_tax_due = $56.01
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC12_StartupLimit_Zero:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_StartupLimit_Zero:
  definition result.net_gross_tax equals $8,020.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $6,000.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $4,000.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $4,000.00
  assertion result.deductions_and_bonuses_amount = $4,020.00

#[test]
declaration scope Test_IPC12_StartupLimit_Below:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_StartupLimit_Below:
  definition result.net_gross_tax equals $8,020.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $6,000.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $3,999.99
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $0.01
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $3,999.99
  assertion result.regional_bonus_amount = $4,000.00
  assertion result.deductions_and_bonuses_amount = $8,019.99

#[test]
declaration scope Test_IPC12_StartupLimit_At:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_StartupLimit_At:
  definition result.net_gross_tax equals $8,020.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $6,000.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $4,000.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $0.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $4,000.00
  assertion result.regional_bonus_amount = $4,000.00
  assertion result.deductions_and_bonuses_amount = $8,020.00

#[test]
declaration scope Test_IPC12_StartupLimit_Above:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_StartupLimit_Above:
  definition result.net_gross_tax equals $8,020.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $6,000.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $4,000.01
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $0.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $4,000.00
  assertion result.regional_bonus_amount = $4,000.00
  assertion result.deductions_and_bonuses_amount = $8,020.00

#[test]
declaration scope Test_IPC12_ZeroWealth:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_ZeroWealth:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $0.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $10.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $10.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $40.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $60.00

#[test]
declaration scope Test_IPC12_NegativeWealth:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_NegativeWealth:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals -$1.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $10.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $40.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $60.00

#[test]
declaration scope Test_IPC12_NegativeBenefits:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_NegativeBenefits:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals -$2.00
  definition result.ceuta_melilla_bonus equals -$3.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals -$1.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals -$100.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $50.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $50.00
  assertion result.deductions_and_bonuses_amount = $50.00

#[test]
declaration scope Test_IPC12_NoBalance:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_NoBalance:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $110.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $1.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $55.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $0.00
  assertion result.provisional_itsgf_tax_due = $1.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC12_Priority:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Priority:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $100.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $0.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $60.00
  assertion result.regional_bonus_amount = $20.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC12_AllOtherAssets:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_AllOtherAssets:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $25.00
  definition result.rural_land_value equals $25.00
  definition result.historic_building_value equals $25.00
  definition result.historic_company_value equals $25.00
  definition result.land_recovery_value equals $25.00
  assertion result.provisional_ip_tax_due = $0.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $80.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC12_OtherAssets:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_OtherAssets:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $1.00
  definition result.rural_land_value equals $2.00
  definition result.historic_building_value equals $4.00
  definition result.historic_company_value equals $8.00
  definition result.land_recovery_value equals $10.00
  assertion result.provisional_ip_tax_due = $20.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $20.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $80.00

#[test]
declaration scope Test_IPC12_Third:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Third:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $3.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $1.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $20.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $20.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $80.00

#[test]
declaration scope Test_IPC12_OddCent:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_OddCent:
  definition result.net_gross_tax equals $100.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $40.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $40.01
  assertion result.deductions_and_bonuses_amount = $60.01

#[test]
declaration scope Test_IPC12_AgriculturalYears_0:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_AgriculturalYears_0:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals if 0 >= 5 then $10.00 else $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $40.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $60.00

#[test]
declaration scope Test_IPC12_RecoveryYears_0:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_RecoveryYears_0:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals if 0 >= 5 then $10.00 else $0.00
  assertion result.provisional_ip_tax_due = $40.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $60.00

#[test]
declaration scope Test_IPC12_AgriculturalYears_4:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_AgriculturalYears_4:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals if 4 >= 5 then $10.00 else $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $40.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $60.00

#[test]
declaration scope Test_IPC12_RecoveryYears_4:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_RecoveryYears_4:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals if 4 >= 5 then $10.00 else $0.00
  assertion result.provisional_ip_tax_due = $40.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $60.00

#[test]
declaration scope Test_IPC12_AgriculturalYears_5:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_AgriculturalYears_5:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals if 5 >= 5 then $10.00 else $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $32.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $8.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $68.00

#[test]
declaration scope Test_IPC12_RecoveryYears_5:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_RecoveryYears_5:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals if 5 >= 5 then $10.00 else $0.00
  assertion result.provisional_ip_tax_due = $32.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $8.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $68.00

#[test]
declaration scope Test_IPC12_AgriculturalYears_6:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_AgriculturalYears_6:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals if 6 >= 5 then $10.00 else $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $32.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $8.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $68.00

#[test]
declaration scope Test_IPC12_RecoveryYears_6:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_RecoveryYears_6:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals if 6 >= 5 then $10.00 else $0.00
  assertion result.provisional_ip_tax_due = $32.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $8.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $68.00

#[test]
declaration scope Test_IPC12_Repayment_0:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Repayment_0:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals if 0% <= 20% then $10.00 else $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $32.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $8.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $68.00

#[test]
declaration scope Test_IPC12_Repayment_19_99:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Repayment_19_99:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals if 19.99% <= 20% then $10.00 else $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $32.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $8.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $68.00

#[test]
declaration scope Test_IPC12_Repayment_20:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Repayment_20:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals if 20% <= 20% then $10.00 else $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $32.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $8.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $68.00

#[test]
declaration scope Test_IPC12_Repayment_20_01:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_Repayment_20_01:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals if 20.01% <= 20% then $10.00 else $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $40.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $60.00

#[test]
declaration scope Test_IPC12_HalfYear_0:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_HalfYear_0:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals if 2 * 0 >= 365 then $10.00 else $0.00
  definition result.historic_building_value equals if 2 * 0 >= 365 then $10.00 else $0.00
  definition result.historic_company_value equals if 2 * 0 >= 365 then $10.00 else $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $40.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $60.00

#[test]
declaration scope Test_IPC12_HalfYear_182:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_HalfYear_182:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals if 2 * 182 >= 365 then $10.00 else $0.00
  definition result.historic_building_value equals if 2 * 182 >= 365 then $10.00 else $0.00
  definition result.historic_company_value equals if 2 * 182 >= 365 then $10.00 else $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $40.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $60.00

#[test]
declaration scope Test_IPC12_HalfYear_183:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_HalfYear_183:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals if 2 * 183 >= 365 then $10.00 else $0.00
  definition result.historic_building_value equals if 2 * 183 >= 365 then $10.00 else $0.00
  definition result.historic_company_value equals if 2 * 183 >= 365 then $10.00 else $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $16.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $24.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $84.00

#[test]
declaration scope Test_IPC12_HalfYear_184:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_HalfYear_184:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.company_overlaps equals []
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals if 2 * 184 >= 365 then $10.00 else $0.00
  definition result.historic_building_value equals if 2 * 184 >= 365 then $10.00 else $0.00
  definition result.historic_company_value equals if 2 * 184 >= 365 then $10.00 else $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $16.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $24.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $84.00

# Uno y Dos sobre la misma participación. Se elige Dos.
#[test]
declaration scope Test_IPC12_OverlapAgricultural:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_OverlapAgricultural:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.net_wealth equals $100.00
  definition result.new_company_value equals $20.00
  definition result.agricultural_investment_value equals $20.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  definition result.company_overlaps equals [
    Ip_galicia.IpGaliciaCompanyOverlap {
      -- new_company_value: $20.00
      -- agricultural_investment_value: $20.00
      -- historic_company_value: $0.00
      -- claims_new_company_deduction: false
    }
  ]
  assertion result.provisional_ip_tax_due = $24.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $16.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $76.00

# Uno y Cinco sobre la misma participación. Se elige Uno.
#[test]
declaration scope Test_IPC12_OverlapHistoric:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_OverlapHistoric:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.net_wealth equals $100.00
  definition result.new_company_value equals $20.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $20.00
  definition result.land_recovery_value equals $0.00
  definition result.company_overlaps equals [
    Ip_galicia.IpGaliciaCompanyOverlap {
      -- new_company_value: $20.00
      -- agricultural_investment_value: $0.00
      -- historic_company_value: $20.00
      -- claims_new_company_deduction: true
    }
  ]
  assertion result.provisional_ip_tax_due = $28.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $12.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $72.00

# Con bienes distintos se conservan las tres bases.
#[test]
declaration scope Test_IPC12_DistinctCompanies:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_DistinctCompanies:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.net_wealth equals $100.00
  definition result.new_company_value equals $20.00
  definition result.agricultural_investment_value equals $10.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $10.00
  definition result.land_recovery_value equals $0.00
  definition result.company_overlaps equals []
  assertion result.provisional_ip_tax_due = $12.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $28.00
  assertion result.regional_bonus_amount = $40.00
  assertion result.deductions_and_bonuses_amount = $88.00

# El mismo bien figura en los tres totales. Se restan 15 de Uno una sola vez.
#[test]
declaration scope Test_IPC12_OverlapBoth:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_OverlapBoth:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_quota_after_deductions equals $23.60
  definition result.net_wealth equals $100.00
  definition result.new_company_value equals $35.00
  definition result.agricultural_investment_value equals $10.00
  definition result.rural_land_value equals $3.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $5.00
  definition result.land_recovery_value equals $0.00
  definition result.company_overlaps equals [
    Ip_galicia.IpGaliciaCompanyOverlap {
      -- new_company_value: $15.00
      -- agricultural_investment_value: $6.00
      -- historic_company_value: $3.00
      -- claims_new_company_deduction: false
    }
  ]
  assertion result.provisional_ip_tax_due = $13.60
  assertion result.provisional_itsgf_tax_due = $10.00
  assertion result.regional_deduction_amount = $26.40
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $76.40

# Tras excluir 600, Uno aporta 3.900 y Dos aporta 400.
#[test]
declaration scope Test_IPC12_OverlapBeforeCap:
  result scope Ip_galicia.IpGaliciaRelief

scope Test_IPC12_OverlapBeforeCap:
  definition result.net_gross_tax equals $8,020.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.net_wealth equals $6,000.00
  definition result.new_company_value equals $4,500.00
  definition result.agricultural_investment_value equals $300.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  definition result.company_overlaps equals [
    Ip_galicia.IpGaliciaCompanyOverlap {
      -- new_company_value: $600.00
      -- agricultural_investment_value: $300.00
      -- historic_company_value: $0.00
      -- claims_new_company_deduction: false
    }
  ]
  assertion result.provisional_ip_tax_due = $0.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $4,300.00
  assertion result.regional_bonus_amount = $3,700.00
  assertion result.deductions_and_bonuses_amount = $8,020.00
```
