> Using Ip_murcia
> Using Fiscal_math
> Using Ip_liquidable_base
> Using Ip_gross_tax

# W7-IPC-15 · Coder · Ip_murcia

```catala

#[test]
declaration scope Test_IPC15_Parameters:
  parameters scope Ip_murcia.IpMurciaParameters

scope Test_IPC15_Parameters:
  assertion parameters.regional_minimum_approved = false
  assertion parameters.regional_minimum_amount = $0.00
  assertion parameters.regional_scale_approved = true
  assertion (List.nth_element of parameters.regional_scale_brackets, 1) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 2) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 3) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 4) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 5) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 6) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 7) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 8) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 9) = Absent

#[test]
declaration scope Test_IPC15_Minimum_0_Zero:
  parameters scope Ip_murcia.IpMurciaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC15_Minimum_0_Zero:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = true
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC15_Minimum_0_Below:
  parameters scope Ip_murcia.IpMurciaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC15_Minimum_0_Below:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $699,999.99
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = true
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC15_Minimum_0_At:
  parameters scope Ip_murcia.IpMurciaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC15_Minimum_0_At:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $700,000.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = true
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC15_Minimum_0_Above:
  parameters scope Ip_murcia.IpMurciaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC15_Minimum_0_Above:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $700,000.01
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = true
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_IPC15_Row_1_Below:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_1_Below:
  definition regional.liquidable_base equals -$0.01
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC15_Row_1_At:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax
  parameters scope Ip_murcia.IpMurciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC15_Row_1_At:
  definition regional.liquidable_base equals $0.00
  definition generic.liquidable_base equals $0.00
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $0.00
  assertion generic.gross_tax = $0.00

#[test]
declaration scope Test_IPC15_Row_1_Above:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_1_Above:
  definition regional.liquidable_base equals $0.01
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC15_Row_1_Rate:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_1_Rate:
  definition regional.liquidable_base equals $10,000.00
  assertion regional.regional_gross_tax = $20.00

#[test]
declaration scope Test_IPC15_Row_2_Below:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_2_Below:
  definition regional.liquidable_base equals $167,129.44
  assertion regional.regional_gross_tax = $334.26

#[test]
declaration scope Test_IPC15_Row_2_At:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax
  parameters scope Ip_murcia.IpMurciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC15_Row_2_At:
  definition regional.liquidable_base equals $167,129.45
  definition generic.liquidable_base equals $167,129.45
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $334.26
  assertion generic.gross_tax = $334.26

#[test]
declaration scope Test_IPC15_Row_2_Above:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_2_Above:
  definition regional.liquidable_base equals $167,129.46
  assertion regional.regional_gross_tax = $334.26

#[test]
declaration scope Test_IPC15_Row_2_Rate:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_2_Rate:
  definition regional.liquidable_base equals $177,129.45
  assertion regional.regional_gross_tax = $364.26

#[test]
declaration scope Test_IPC15_Row_3_Below:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_3_Below:
  definition regional.liquidable_base equals $334,252.87
  assertion regional.regional_gross_tax = $835.63

#[test]
declaration scope Test_IPC15_Row_3_At:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax
  parameters scope Ip_murcia.IpMurciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC15_Row_3_At:
  definition regional.liquidable_base equals $334,252.88
  definition generic.liquidable_base equals $334,252.88
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $835.63
  assertion generic.gross_tax = $835.63

#[test]
declaration scope Test_IPC15_Row_3_Above:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_3_Above:
  definition regional.liquidable_base equals $334,252.89
  assertion regional.regional_gross_tax = $835.63

#[test]
declaration scope Test_IPC15_Row_3_Rate:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_3_Rate:
  definition regional.liquidable_base equals $344,252.88
  assertion regional.regional_gross_tax = $885.63

#[test]
declaration scope Test_IPC15_Row_4_Below:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_4_Below:
  definition regional.liquidable_base equals $668,499.74
  assertion regional.regional_gross_tax = $2,506.86

#[test]
declaration scope Test_IPC15_Row_4_At:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax
  parameters scope Ip_murcia.IpMurciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC15_Row_4_At:
  definition regional.liquidable_base equals $668,499.75
  definition generic.liquidable_base equals $668,499.75
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $2,506.86
  assertion generic.gross_tax = $2,506.86

#[test]
declaration scope Test_IPC15_Row_4_Above:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_4_Above:
  definition regional.liquidable_base equals $668,499.76
  assertion regional.regional_gross_tax = $2,506.86

#[test]
declaration scope Test_IPC15_Row_4_Rate:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_4_Rate:
  definition regional.liquidable_base equals $678,499.75
  assertion regional.regional_gross_tax = $2,596.86

#[test]
declaration scope Test_IPC15_Row_5_Below:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_5_Below:
  definition regional.liquidable_base equals $1,336,999.50
  assertion regional.regional_gross_tax = $8,523.36

#[test]
declaration scope Test_IPC15_Row_5_At:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax
  parameters scope Ip_murcia.IpMurciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC15_Row_5_At:
  definition regional.liquidable_base equals $1,336,999.51
  definition generic.liquidable_base equals $1,336,999.51
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $8,523.36
  assertion generic.gross_tax = $8,523.36

#[test]
declaration scope Test_IPC15_Row_5_Above:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_5_Above:
  definition regional.liquidable_base equals $1,336,999.52
  assertion regional.regional_gross_tax = $8,523.36

#[test]
declaration scope Test_IPC15_Row_5_Rate:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_5_Rate:
  definition regional.liquidable_base equals $1,346,999.51
  assertion regional.regional_gross_tax = $8,653.36

#[test]
declaration scope Test_IPC15_Row_6_Below:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_6_Below:
  definition regional.liquidable_base equals $2,673,999.00
  assertion regional.regional_gross_tax = $25,904.35

#[test]
declaration scope Test_IPC15_Row_6_At:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax
  parameters scope Ip_murcia.IpMurciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC15_Row_6_At:
  definition regional.liquidable_base equals $2,673,999.01
  definition generic.liquidable_base equals $2,673,999.01
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $25,904.35
  assertion generic.gross_tax = $25,904.35

#[test]
declaration scope Test_IPC15_Row_6_Above:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_6_Above:
  definition regional.liquidable_base equals $2,673,999.02
  assertion regional.regional_gross_tax = $25,904.35

#[test]
declaration scope Test_IPC15_Row_6_Rate:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_6_Rate:
  definition regional.liquidable_base equals $2,683,999.01
  assertion regional.regional_gross_tax = $26,074.35

#[test]
declaration scope Test_IPC15_Row_7_Below:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_7_Below:
  definition regional.liquidable_base equals $5,347,998.02
  assertion regional.regional_gross_tax = $71,362.33

#[test]
declaration scope Test_IPC15_Row_7_At:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax
  parameters scope Ip_murcia.IpMurciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC15_Row_7_At:
  definition regional.liquidable_base equals $5,347,998.03
  definition generic.liquidable_base equals $5,347,998.03
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $71,362.33
  assertion generic.gross_tax = $71,362.33

#[test]
declaration scope Test_IPC15_Row_7_Above:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_7_Above:
  definition regional.liquidable_base equals $5,347,998.04
  assertion regional.regional_gross_tax = $71,362.33

#[test]
declaration scope Test_IPC15_Row_7_Rate:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_7_Rate:
  definition regional.liquidable_base equals $5,357,998.03
  assertion regional.regional_gross_tax = $71,572.33

#[test]
declaration scope Test_IPC15_Row_8_Below:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_8_Below:
  definition regional.liquidable_base equals $10,695,996.05
  assertion regional.regional_gross_tax = $183,670.29

#[test]
declaration scope Test_IPC15_Row_8_At:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax
  parameters scope Ip_murcia.IpMurciaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC15_Row_8_At:
  definition regional.liquidable_base equals $10,695,996.06
  definition generic.liquidable_base equals $10,695,996.06
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $183,670.29
  assertion generic.gross_tax = $183,670.29

#[test]
declaration scope Test_IPC15_Row_8_Above:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_8_Above:
  definition regional.liquidable_base equals $10,695,996.07
  assertion regional.regional_gross_tax = $183,670.29

#[test]
declaration scope Test_IPC15_Row_8_Rate:
  regional scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_IPC15_Row_8_Rate:
  definition regional.liquidable_base equals $10,705,996.06
  assertion regional.regional_gross_tax = $184,020.29

#[test]
declaration scope Test_IPC15_Quota_Below:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_Quota_Below:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC15_Quota_At:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_Quota_At:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC15_Quota_Above:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_Quota_Above:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.01

#[test]
declaration scope Test_IPC15_Optional:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_Optional:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $50.00

#[test]
declaration scope Test_IPC15_Waived:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_Waived:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals false
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC15_Exhausted:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_Exhausted:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $96.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC15_NegativeStateBenefits:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_NegativeStateBenefits:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals -$1.00
  definition result.ceuta_melilla_bonus equals -$2.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $30.00

#[test]
declaration scope Test_IPC15_NegativeSolidarity:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_NegativeSolidarity:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals -$1.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC15_EqualQuotas_Below:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_EqualQuotas_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $99.99
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.01
  assertion result.deductions_and_bonuses_amount = $20.01

#[test]
declaration scope Test_IPC15_EqualQuotas_At:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_EqualQuotas_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $100.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC15_EqualQuotas_Above:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_EqualQuotas_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $100.01
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC15_BalanceCap_Below:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_BalanceCap_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $19.99
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC15_BalanceCap_At:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_BalanceCap_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $20.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC15_BalanceCap_Above:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_BalanceCap_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $20.01
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $79.99
  assertion result.deductions_and_bonuses_amount = $99.99

#[test]
declaration scope Test_IPC15_ProjectCap_Below:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_ProjectCap_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $79.99
  assertion result.regional_deduction_amount = $79.99
  assertion result.regional_bonus_amount = $0.01
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC15_ProjectCap_At:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_ProjectCap_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $80.00
  assertion result.regional_deduction_amount = $80.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC15_ProjectCap_Above:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_ProjectCap_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $80.01
  assertion result.regional_deduction_amount = $80.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC15_ProjectFirst:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_ProjectFirst:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals $20.00
  assertion result.regional_deduction_amount = $20.00
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $70.00

#[test]
declaration scope Test_IPC15_ProjectOnly:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_ProjectOnly:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals false
  definition result.project_contributions equals $20.00
  assertion result.regional_deduction_amount = $20.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $40.00

#[test]
declaration scope Test_IPC15_NegativeProject:
  result scope Ip_murcia.IpMurciaRelief

scope Test_IPC15_NegativeProject:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.project_contributions equals -$1.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $50.00

#[test]
declaration scope Test_IPC15_Contribution_2026_12_31:
  result scope Ip_murcia.IpMurciaProjectContribution

scope Test_IPC15_Contribution_2026_12_31:
  definition result.project_contribution equals $100.00
  definition result.contribution_date equals |2026-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $0.00

#[test]
declaration scope Test_IPC15_Contribution_2027_01_01:
  result scope Ip_murcia.IpMurciaProjectContribution

scope Test_IPC15_Contribution_2027_01_01:
  definition result.project_contribution equals $100.00
  definition result.contribution_date equals |2027-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $100.00

#[test]
declaration scope Test_IPC15_Contribution_2027_01_02:
  result scope Ip_murcia.IpMurciaProjectContribution

scope Test_IPC15_Contribution_2027_01_02:
  definition result.project_contribution equals $100.00
  definition result.contribution_date equals |2027-01-02|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $100.00

#[test]
declaration scope Test_IPC15_Contribution_2027_12_30:
  result scope Ip_murcia.IpMurciaProjectContribution

scope Test_IPC15_Contribution_2027_12_30:
  definition result.project_contribution equals $100.00
  definition result.contribution_date equals |2027-12-30|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $100.00

#[test]
declaration scope Test_IPC15_Contribution_2027_12_31:
  result scope Ip_murcia.IpMurciaProjectContribution

scope Test_IPC15_Contribution_2027_12_31:
  definition result.project_contribution equals $100.00
  definition result.contribution_date equals |2027-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $100.00

#[test]
declaration scope Test_IPC15_Contribution_2028_01_01:
  result scope Ip_murcia.IpMurciaProjectContribution

scope Test_IPC15_Contribution_2028_01_01:
  definition result.project_contribution equals $100.00
  definition result.contribution_date equals |2028-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $0.00

#[test]
declaration scope Test_IPC15_NegativeContribution:
  result scope Ip_murcia.IpMurciaProjectContribution

scope Test_IPC15_NegativeContribution:
  definition result.project_contribution equals -$1.00
  definition result.contribution_date equals |2027-05-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $0.00
```
