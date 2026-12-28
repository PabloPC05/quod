> Using Ip_cataluna
> Using Fiscal_math
> Using Ip_liquidable_base
> Using Ip_gross_tax

# W7-IPC-09 · Coder · Ip_cataluna

```catala

#[test]
declaration scope Test_IPC09_Parameters:
  parameters scope Ip_cataluna.IpCatalunaParameters

scope Test_IPC09_Parameters:
  assertion parameters.regional_minimum_approved = true
  assertion parameters.regional_minimum_amount = $500,000.00
  assertion parameters.regional_scale_approved = true
  assertion (List.nth_element of parameters.regional_scale_brackets, 1) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.210% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 2) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.315% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 3) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.525% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 4) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,500.00 -- applicable_rate: 0.945% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 5) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.75 -- bracket_width: Present content $1,336,999.26 -- applicable_rate: 1.365% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 6) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.785% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 7) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.205% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 8) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Present content $9,304,003.94 -- applicable_rate: 2.750% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 9) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $20,000,000.00 -- bracket_width: Absent -- applicable_rate: 3.480% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 10) = Absent

#[test]
declaration scope Test_IPC09_Minimum_0_Zero:
  parameters scope Ip_cataluna.IpCatalunaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC09_Minimum_0_Zero:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $500,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC09_Minimum_0_Below:
  parameters scope Ip_cataluna.IpCatalunaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC09_Minimum_0_Below:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $499,999.99
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $500,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC09_Minimum_0_At:
  parameters scope Ip_cataluna.IpCatalunaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC09_Minimum_0_At:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $500,000.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $500,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC09_Minimum_0_Above:
  parameters scope Ip_cataluna.IpCatalunaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC09_Minimum_0_Above:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $500,000.01
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $500,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_IPC09_Row_1_Below:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_1_Below:
  definition regional.liquidable_base equals -$0.01
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC09_Row_1_At:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax
  parameters scope Ip_cataluna.IpCatalunaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC09_Row_1_At:
  definition regional.liquidable_base equals $0.00
  definition generic.liquidable_base equals $0.00
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $0.00
  assertion generic.gross_tax = $0.00

#[test]
declaration scope Test_IPC09_Row_1_Above:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_1_Above:
  definition regional.liquidable_base equals $0.01
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC09_Row_1_Rate:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_1_Rate:
  definition regional.liquidable_base equals $10,000.00
  assertion regional.regional_gross_tax = $21.00

#[test]
declaration scope Test_IPC09_Row_2_Below:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_2_Below:
  definition regional.liquidable_base equals $167,129.44
  assertion regional.regional_gross_tax = $350.97

#[test]
declaration scope Test_IPC09_Row_2_At:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax
  parameters scope Ip_cataluna.IpCatalunaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC09_Row_2_At:
  definition regional.liquidable_base equals $167,129.45
  definition generic.liquidable_base equals $167,129.45
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $350.97
  assertion generic.gross_tax = $350.97

#[test]
declaration scope Test_IPC09_Row_2_Above:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_2_Above:
  definition regional.liquidable_base equals $167,129.46
  assertion regional.regional_gross_tax = $350.97

#[test]
declaration scope Test_IPC09_Row_2_Rate:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_2_Rate:
  definition regional.liquidable_base equals $177,129.45
  assertion regional.regional_gross_tax = $382.47

#[test]
declaration scope Test_IPC09_Row_3_Below:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_3_Below:
  definition regional.liquidable_base equals $334,252.87
  assertion regional.regional_gross_tax = $877.41

#[test]
declaration scope Test_IPC09_Row_3_At:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax
  parameters scope Ip_cataluna.IpCatalunaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC09_Row_3_At:
  definition regional.liquidable_base equals $334,252.88
  definition generic.liquidable_base equals $334,252.88
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $877.41
  assertion generic.gross_tax = $877.41

#[test]
declaration scope Test_IPC09_Row_3_Above:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_3_Above:
  definition regional.liquidable_base equals $334,252.89
  assertion regional.regional_gross_tax = $877.41

#[test]
declaration scope Test_IPC09_Row_3_Rate:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_3_Rate:
  definition regional.liquidable_base equals $344,252.88
  assertion regional.regional_gross_tax = $929.91

#[test]
declaration scope Test_IPC09_Row_4_Below:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_4_Below:
  definition regional.liquidable_base equals $668,499.74
  assertion regional.regional_gross_tax = $2,632.21

#[test]
declaration scope Test_IPC09_Row_4_At:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax
  parameters scope Ip_cataluna.IpCatalunaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC09_Row_4_At:
  definition regional.liquidable_base equals $668,499.75
  definition generic.liquidable_base equals $668,499.75
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $2,632.21
  assertion generic.gross_tax = $2,632.21

#[test]
declaration scope Test_IPC09_Row_4_Above:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_4_Above:
  definition regional.liquidable_base equals $668,499.76
  assertion regional.regional_gross_tax = $2,632.21

#[test]
declaration scope Test_IPC09_Row_4_Rate:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_4_Rate:
  definition regional.liquidable_base equals $678,499.75
  assertion regional.regional_gross_tax = $2,726.71

#[test]
declaration scope Test_IPC09_Row_5_Below:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_5_Below:
  definition regional.liquidable_base equals $1,336,999.74
  assertion regional.regional_gross_tax = $8,949.53

#[test]
declaration scope Test_IPC09_Row_5_At:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax
  parameters scope Ip_cataluna.IpCatalunaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC09_Row_5_At:
  definition regional.liquidable_base equals $1,336,999.75
  definition generic.liquidable_base equals $1,336,999.75
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $8,949.54
  assertion generic.gross_tax = $8,949.54

#[test]
declaration scope Test_IPC09_Row_5_Above:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_5_Above:
  definition regional.liquidable_base equals $1,336,999.76
  assertion regional.regional_gross_tax = $8,949.54

#[test]
declaration scope Test_IPC09_Row_5_Rate:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_5_Rate:
  definition regional.liquidable_base equals $1,346,999.75
  assertion regional.regional_gross_tax = $9,086.04

#[test]
declaration scope Test_IPC09_Row_6_Below:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_6_Below:
  definition regional.liquidable_base equals $2,673,999.00
  assertion regional.regional_gross_tax = $27,199.58

#[test]
declaration scope Test_IPC09_Row_6_At:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax
  parameters scope Ip_cataluna.IpCatalunaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC09_Row_6_At:
  definition regional.liquidable_base equals $2,673,999.01
  definition generic.liquidable_base equals $2,673,999.01
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $27,199.58
  assertion generic.gross_tax = $27,199.58

#[test]
declaration scope Test_IPC09_Row_6_Above:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_6_Above:
  definition regional.liquidable_base equals $2,673,999.02
  assertion regional.regional_gross_tax = $27,199.58

#[test]
declaration scope Test_IPC09_Row_6_Rate:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_6_Rate:
  definition regional.liquidable_base equals $2,683,999.01
  assertion regional.regional_gross_tax = $27,378.08

#[test]
declaration scope Test_IPC09_Row_7_Below:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_7_Below:
  definition regional.liquidable_base equals $5,347,998.02
  assertion regional.regional_gross_tax = $74,930.46

#[test]
declaration scope Test_IPC09_Row_7_At:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax
  parameters scope Ip_cataluna.IpCatalunaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC09_Row_7_At:
  definition regional.liquidable_base equals $5,347,998.03
  definition generic.liquidable_base equals $5,347,998.03
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $74,930.46
  assertion generic.gross_tax = $74,930.46

#[test]
declaration scope Test_IPC09_Row_7_Above:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_7_Above:
  definition regional.liquidable_base equals $5,347,998.04
  assertion regional.regional_gross_tax = $74,930.46

#[test]
declaration scope Test_IPC09_Row_7_Rate:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_7_Rate:
  definition regional.liquidable_base equals $5,357,998.03
  assertion regional.regional_gross_tax = $75,150.96

#[test]
declaration scope Test_IPC09_Row_8_Below:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_8_Below:
  definition regional.liquidable_base equals $10,695,996.05
  assertion regional.regional_gross_tax = $192,853.82

#[test]
declaration scope Test_IPC09_Row_8_At:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax
  parameters scope Ip_cataluna.IpCatalunaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC09_Row_8_At:
  definition regional.liquidable_base equals $10,695,996.06
  definition generic.liquidable_base equals $10,695,996.06
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $192,853.82
  assertion generic.gross_tax = $192,853.82

#[test]
declaration scope Test_IPC09_Row_8_Above:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_8_Above:
  definition regional.liquidable_base equals $10,695,996.07
  assertion regional.regional_gross_tax = $192,853.82

#[test]
declaration scope Test_IPC09_Row_8_Rate:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_8_Rate:
  definition regional.liquidable_base equals $10,705,996.06
  assertion regional.regional_gross_tax = $193,128.82

#[test]
declaration scope Test_IPC09_Row_9_Below:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_9_Below:
  definition regional.liquidable_base equals $19,999,999.99
  assertion regional.regional_gross_tax = $448,713.93

#[test]
declaration scope Test_IPC09_Row_9_At:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax
  parameters scope Ip_cataluna.IpCatalunaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC09_Row_9_At:
  definition regional.liquidable_base equals $20,000,000.00
  definition generic.liquidable_base equals $20,000,000.00
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $448,713.93
  assertion generic.gross_tax = $448,713.93

#[test]
declaration scope Test_IPC09_Row_9_Above:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_9_Above:
  definition regional.liquidable_base equals $20,000,000.01
  assertion regional.regional_gross_tax = $448,713.93

#[test]
declaration scope Test_IPC09_Row_9_Rate:
  regional scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_IPC09_Row_9_Rate:
  definition regional.liquidable_base equals $20,010,000.00
  assertion regional.regional_gross_tax = $449,061.93
```
