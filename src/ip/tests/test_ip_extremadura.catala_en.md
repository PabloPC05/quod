> Using Ip_extremadura
> Using Fiscal_math
> Using Ip_liquidable_base

# W7-IPC-11 · Coder · Ip_extremadura

```catala

#[test]
declaration scope Test_IPC11_Parameters:
  parameters scope Ip_extremadura.IpExtremaduraParameters

scope Test_IPC11_Parameters:
  definition parameters.disability_percentage equals 0%
  assertion parameters.regional_minimum_approved = true
  assertion parameters.regional_minimum_amount = $500,000.00
  assertion parameters.regional_scale_approved = true
  assertion (List.nth_element of parameters.regional_scale_brackets, 1) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.30% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 2) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.45% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 3) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.75% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 4) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.35% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 5) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.01 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.95% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 6) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.55% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 7) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 3.15% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 8) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.75% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 9) = Absent

#[test]
declaration scope Test_IPC11_Minimum_0_Zero:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_0_Zero:
  definition parameters.disability_percentage equals 0%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $500,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_0_Below:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_0_Below:
  definition parameters.disability_percentage equals 0%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $499,999.99
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $500,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_0_At:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_0_At:
  definition parameters.disability_percentage equals 0%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $500,000.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $500,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_0_Above:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_0_Above:
  definition parameters.disability_percentage equals 0%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $500,000.01
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $500,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_IPC11_Disability_32_99:
  result scope Ip_extremadura.IpExtremaduraParameters

scope Test_IPC11_Disability_32_99:
  definition result.disability_percentage equals 32.99%
  assertion result.regional_minimum_amount = $500,000.00

#[test]
declaration scope Test_IPC11_Minimum_33_Zero:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_33_Zero:
  definition parameters.disability_percentage equals 33%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $600,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_33_Below:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_33_Below:
  definition parameters.disability_percentage equals 33%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $599,999.99
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $600,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_33_At:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_33_At:
  definition parameters.disability_percentage equals 33%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $600,000.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $600,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_33_Above:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_33_Above:
  definition parameters.disability_percentage equals 33%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $600,000.01
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $600,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_IPC11_Disability_33_01:
  result scope Ip_extremadura.IpExtremaduraParameters

scope Test_IPC11_Disability_33_01:
  definition result.disability_percentage equals 33.01%
  assertion result.regional_minimum_amount = $600,000.00

#[test]
declaration scope Test_IPC11_Disability_49_99:
  result scope Ip_extremadura.IpExtremaduraParameters

scope Test_IPC11_Disability_49_99:
  definition result.disability_percentage equals 49.99%
  assertion result.regional_minimum_amount = $600,000.00

#[test]
declaration scope Test_IPC11_Minimum_50_Zero:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_50_Zero:
  definition parameters.disability_percentage equals 50%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_50_Below:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_50_Below:
  definition parameters.disability_percentage equals 50%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $699,999.99
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_50_At:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_50_At:
  definition parameters.disability_percentage equals 50%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $700,000.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_50_Above:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_50_Above:
  definition parameters.disability_percentage equals 50%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $700,000.01
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_IPC11_Disability_50_01:
  result scope Ip_extremadura.IpExtremaduraParameters

scope Test_IPC11_Disability_50_01:
  definition result.disability_percentage equals 50.01%
  assertion result.regional_minimum_amount = $700,000.00

#[test]
declaration scope Test_IPC11_Disability_64_99:
  result scope Ip_extremadura.IpExtremaduraParameters

scope Test_IPC11_Disability_64_99:
  definition result.disability_percentage equals 64.99%
  assertion result.regional_minimum_amount = $700,000.00

#[test]
declaration scope Test_IPC11_Minimum_65_Zero:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_65_Zero:
  definition parameters.disability_percentage equals 65%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $800,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_65_Below:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_65_Below:
  definition parameters.disability_percentage equals 65%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $799,999.99
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $800,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_65_At:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_65_At:
  definition parameters.disability_percentage equals 65%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $800,000.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $800,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC11_Minimum_65_Above:
  parameters scope Ip_extremadura.IpExtremaduraParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC11_Minimum_65_Above:
  definition parameters.disability_percentage equals 65%
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $800,000.01
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $800,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_IPC11_Disability_65_01:
  result scope Ip_extremadura.IpExtremaduraParameters

scope Test_IPC11_Disability_65_01:
  definition result.disability_percentage equals 65.01%
  assertion result.regional_minimum_amount = $800,000.00

#[test]
declaration scope Test_IPC11_Row_1_Below:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_1_Below:
  definition regional.liquidable_base equals -$0.01
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC11_Row_1_At:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_1_At:
  definition regional.liquidable_base equals $0.00
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC11_Row_1_Above:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_1_Above:
  definition regional.liquidable_base equals $0.01
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC11_Row_1_Rate:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_1_Rate:
  definition regional.liquidable_base equals $10,000.00
  assertion regional.regional_gross_tax = $30.00

#[test]
declaration scope Test_IPC11_Row_2_Below:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_2_Below:
  definition regional.liquidable_base equals $167,129.44
  assertion regional.regional_gross_tax = $501.39

#[test]
declaration scope Test_IPC11_Row_2_At:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_2_At:
  definition regional.liquidable_base equals $167,129.45
  assertion regional.regional_gross_tax = $501.39

#[test]
declaration scope Test_IPC11_Row_2_Above:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_2_Above:
  definition regional.liquidable_base equals $167,129.46
  assertion regional.regional_gross_tax = $501.39

#[test]
declaration scope Test_IPC11_Row_2_Rate:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_2_Rate:
  definition regional.liquidable_base equals $177,129.45
  assertion regional.regional_gross_tax = $546.39

#[test]
declaration scope Test_IPC11_Row_3_Below:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_3_Below:
  definition regional.liquidable_base equals $334,252.87
  assertion regional.regional_gross_tax = $1,253.45

#[test]
declaration scope Test_IPC11_Row_3_At:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_3_At:
  definition regional.liquidable_base equals $334,252.88
  assertion regional.regional_gross_tax = $1,253.44

#[test]
declaration scope Test_IPC11_Row_3_Above:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_3_Above:
  definition regional.liquidable_base equals $334,252.89
  assertion regional.regional_gross_tax = $1,253.44

#[test]
declaration scope Test_IPC11_Row_3_Rate:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_3_Rate:
  definition regional.liquidable_base equals $344,252.88
  assertion regional.regional_gross_tax = $1,328.44

#[test]
declaration scope Test_IPC11_Row_4_Below:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_4_Below:
  definition regional.liquidable_base equals $668,499.74
  assertion regional.regional_gross_tax = $3,760.29

#[test]
declaration scope Test_IPC11_Row_4_At:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_4_At:
  definition regional.liquidable_base equals $668,499.75
  assertion regional.regional_gross_tax = $3,760.30

#[test]
declaration scope Test_IPC11_Row_4_Above:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_4_Above:
  definition regional.liquidable_base equals $668,499.76
  assertion regional.regional_gross_tax = $3,760.30

#[test]
declaration scope Test_IPC11_Row_4_Rate:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_4_Rate:
  definition regional.liquidable_base equals $678,499.75
  assertion regional.regional_gross_tax = $3,895.30

#[test]
declaration scope Test_IPC11_Row_5_Below:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_5_Below:
  definition regional.liquidable_base equals $1,336,999.00
  assertion regional.regional_gross_tax = $12,785.04

#[test]
declaration scope Test_IPC11_Row_5_At:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_5_At:
  definition regional.liquidable_base equals $1,336,999.01
  assertion regional.regional_gross_tax = $12,785.04

#[test]
declaration scope Test_IPC11_Row_5_Above:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_5_Above:
  definition regional.liquidable_base equals $1,336,999.02
  assertion regional.regional_gross_tax = $12,785.04

#[test]
declaration scope Test_IPC11_Row_5_Rate:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_5_Rate:
  definition regional.liquidable_base equals $1,346,999.01
  assertion regional.regional_gross_tax = $12,980.04

#[test]
declaration scope Test_IPC11_Row_6_Below:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_6_Below:
  definition regional.liquidable_base equals $2,673,999.00
  assertion regional.regional_gross_tax = $38,856.54

#[test]
declaration scope Test_IPC11_Row_6_At:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_6_At:
  definition regional.liquidable_base equals $2,673,999.01
  assertion regional.regional_gross_tax = $38,856.53

#[test]
declaration scope Test_IPC11_Row_6_Above:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_6_Above:
  definition regional.liquidable_base equals $2,673,999.02
  assertion regional.regional_gross_tax = $38,856.53

#[test]
declaration scope Test_IPC11_Row_6_Rate:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_6_Rate:
  definition regional.liquidable_base equals $2,683,999.01
  assertion regional.regional_gross_tax = $39,111.53

#[test]
declaration scope Test_IPC11_Row_7_Below:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_7_Below:
  definition regional.liquidable_base equals $5,347,998.02
  assertion regional.regional_gross_tax = $107,043.50

#[test]
declaration scope Test_IPC11_Row_7_At:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_7_At:
  definition regional.liquidable_base equals $5,347,998.03
  assertion regional.regional_gross_tax = $107,043.51

#[test]
declaration scope Test_IPC11_Row_7_Above:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_7_Above:
  definition regional.liquidable_base equals $5,347,998.04
  assertion regional.regional_gross_tax = $107,043.51

#[test]
declaration scope Test_IPC11_Row_7_Rate:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_7_Rate:
  definition regional.liquidable_base equals $5,357,998.03
  assertion regional.regional_gross_tax = $107,358.51

#[test]
declaration scope Test_IPC11_Row_8_Below:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_8_Below:
  definition regional.liquidable_base equals $10,695,996.05
  assertion regional.regional_gross_tax = $275,505.45

#[test]
declaration scope Test_IPC11_Row_8_At:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_8_At:
  definition regional.liquidable_base equals $10,695,996.06
  assertion regional.regional_gross_tax = $275,505.45

#[test]
declaration scope Test_IPC11_Row_8_Above:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_8_Above:
  definition regional.liquidable_base equals $10,695,996.07
  assertion regional.regional_gross_tax = $275,505.45

#[test]
declaration scope Test_IPC11_Row_8_Rate:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Row_8_Rate:
  definition regional.liquidable_base equals $10,705,996.06
  assertion regional.regional_gross_tax = $275,880.45

#[test]
declaration scope Test_IPC11_Width_1_Below:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Width_1_Below:
  definition regional.liquidable_base equals $1,336,999.50
  assertion regional.regional_gross_tax = $12,785.05

#[test]
declaration scope Test_IPC11_Width_1_At:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Width_1_At:
  definition regional.liquidable_base equals $1,336,999.51
  assertion regional.regional_gross_tax = $12,785.05

#[test]
declaration scope Test_IPC11_Width_1_Above:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Width_1_Above:
  definition regional.liquidable_base equals $1,336,999.52
  assertion regional.regional_gross_tax = $12,785.05

#[test]
declaration scope Test_IPC11_Width_2_Below:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Width_2_Below:
  definition regional.liquidable_base equals $2,673,998.50
  assertion regional.regional_gross_tax = $38,856.53

#[test]
declaration scope Test_IPC11_Width_2_At:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Width_2_At:
  definition regional.liquidable_base equals $2,673,998.51
  assertion regional.regional_gross_tax = $38,856.53

#[test]
declaration scope Test_IPC11_Width_2_Above:
  regional scope Ip_extremadura.IpExtremaduraRegionalGrossTax

scope Test_IPC11_Width_2_Above:
  definition regional.liquidable_base equals $2,673,998.52
  assertion regional.regional_gross_tax = $38,856.53

#[test]
declaration scope Test_IPC11_Quota_Below:
  result scope Ip_extremadura.IpExtremaduraRelief

scope Test_IPC11_Quota_Below:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC11_Quota_At:
  result scope Ip_extremadura.IpExtremaduraRelief

scope Test_IPC11_Quota_At:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC11_Quota_Above:
  result scope Ip_extremadura.IpExtremaduraRelief

scope Test_IPC11_Quota_Above:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.01

#[test]
declaration scope Test_IPC11_FullBonus:
  result scope Ip_extremadura.IpExtremaduraRelief

scope Test_IPC11_FullBonus:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC11_NegativeBenefits:
  result scope Ip_extremadura.IpExtremaduraRelief

scope Test_IPC11_NegativeBenefits:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals -$1.00
  definition result.ceuta_melilla_bonus equals -$2.00
  assertion result.regional_bonus_amount = $100.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC11_Remaining_Below:
  result scope Ip_extremadura.IpExtremaduraRelief

scope Test_IPC11_Remaining_Below:
  definition result.net_gross_tax equals $19.99
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $19.99

#[test]
declaration scope Test_IPC11_Remaining_At:
  result scope Ip_extremadura.IpExtremaduraRelief

scope Test_IPC11_Remaining_At:
  definition result.net_gross_tax equals $20.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC11_Remaining_Above:
  result scope Ip_extremadura.IpExtremaduraRelief

scope Test_IPC11_Remaining_Above:
  definition result.net_gross_tax equals $20.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  assertion result.regional_bonus_amount = $0.01
  assertion result.deductions_and_bonuses_amount = $20.01
```
