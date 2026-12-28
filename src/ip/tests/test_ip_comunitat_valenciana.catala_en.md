> Using Ip_comunitat_valenciana
> Using Fiscal_math
> Using Ip_liquidable_base
> Using Ip_gross_tax

# W7-IPC-10 · Coder · Ip_comunitat_valenciana

```catala

#[test]
declaration scope Test_IPC10_Parameters:
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters

scope Test_IPC10_Parameters:
  assertion parameters.regional_minimum_approved = true
  assertion parameters.regional_minimum_amount = $2,000,000.00
  assertion parameters.regional_scale_approved = true
  assertion (List.nth_element of parameters.regional_scale_brackets, 1) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.25% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 2) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.37% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 3) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.62% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 4) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.12% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 5) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.62% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 6) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.12% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 7) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.62% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 8) =
    Present content Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }
  assertion (List.nth_element of parameters.regional_scale_brackets, 9) = Absent

#[test]
declaration scope Test_IPC10_Minimum_0_Zero:
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC10_Minimum_0_Zero:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $2,000,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC10_Minimum_0_Below:
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC10_Minimum_0_Below:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $1,999,999.99
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $2,000,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC10_Minimum_0_At:
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC10_Minimum_0_At:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $2,000,000.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $2,000,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC10_Minimum_0_Above:
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC10_Minimum_0_Above:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $2,000,000.01
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $2,000,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_IPC10_Row_1_Below:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_1_Below:
  definition regional.liquidable_base equals -$0.01
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC10_Row_1_At:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC10_Row_1_At:
  definition regional.liquidable_base equals $0.00
  definition generic.liquidable_base equals $0.00
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $0.00
  assertion generic.gross_tax = $0.00

#[test]
declaration scope Test_IPC10_Row_1_Above:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_1_Above:
  definition regional.liquidable_base equals $0.01
  assertion regional.regional_gross_tax = $0.00

#[test]
declaration scope Test_IPC10_Row_1_Rate:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_1_Rate:
  definition regional.liquidable_base equals $10,000.00
  assertion regional.regional_gross_tax = $25.00

#[test]
declaration scope Test_IPC10_Row_2_Below:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_2_Below:
  definition regional.liquidable_base equals $167,129.44
  assertion regional.regional_gross_tax = $417.82

#[test]
declaration scope Test_IPC10_Row_2_At:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC10_Row_2_At:
  definition regional.liquidable_base equals $167,129.45
  definition generic.liquidable_base equals $167,129.45
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $417.82
  assertion generic.gross_tax = $417.82

#[test]
declaration scope Test_IPC10_Row_2_Above:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_2_Above:
  definition regional.liquidable_base equals $167,129.46
  assertion regional.regional_gross_tax = $417.82

#[test]
declaration scope Test_IPC10_Row_2_Rate:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_2_Rate:
  definition regional.liquidable_base equals $177,129.45
  assertion regional.regional_gross_tax = $454.82

#[test]
declaration scope Test_IPC10_Row_3_Below:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_3_Below:
  definition regional.liquidable_base equals $334,252.87
  assertion regional.regional_gross_tax = $1,036.18

#[test]
declaration scope Test_IPC10_Row_3_At:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC10_Row_3_At:
  definition regional.liquidable_base equals $334,252.88
  definition generic.liquidable_base equals $334,252.88
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $1,036.18
  assertion generic.gross_tax = $1,036.18

#[test]
declaration scope Test_IPC10_Row_3_Above:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_3_Above:
  definition regional.liquidable_base equals $334,252.89
  assertion regional.regional_gross_tax = $1,036.18

#[test]
declaration scope Test_IPC10_Row_3_Rate:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_3_Rate:
  definition regional.liquidable_base equals $344,252.88
  assertion regional.regional_gross_tax = $1,098.18

#[test]
declaration scope Test_IPC10_Row_4_Below:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_4_Below:
  definition regional.liquidable_base equals $668,499.74
  assertion regional.regional_gross_tax = $3,108.51

#[test]
declaration scope Test_IPC10_Row_4_At:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC10_Row_4_At:
  definition regional.liquidable_base equals $668,499.75
  definition generic.liquidable_base equals $668,499.75
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $3,108.51
  assertion generic.gross_tax = $3,108.51

#[test]
declaration scope Test_IPC10_Row_4_Above:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_4_Above:
  definition regional.liquidable_base equals $668,499.76
  assertion regional.regional_gross_tax = $3,108.51

#[test]
declaration scope Test_IPC10_Row_4_Rate:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_4_Rate:
  definition regional.liquidable_base equals $678,499.75
  assertion regional.regional_gross_tax = $3,220.51

#[test]
declaration scope Test_IPC10_Row_5_Below:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_5_Below:
  definition regional.liquidable_base equals $1,336,999.50
  assertion regional.regional_gross_tax = $10,595.71

#[test]
declaration scope Test_IPC10_Row_5_At:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC10_Row_5_At:
  definition regional.liquidable_base equals $1,336,999.51
  definition generic.liquidable_base equals $1,336,999.51
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $10,595.71
  assertion generic.gross_tax = $10,595.71

#[test]
declaration scope Test_IPC10_Row_5_Above:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_5_Above:
  definition regional.liquidable_base equals $1,336,999.52
  assertion regional.regional_gross_tax = $10,595.71

#[test]
declaration scope Test_IPC10_Row_5_Rate:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_5_Rate:
  definition regional.liquidable_base equals $1,346,999.51
  assertion regional.regional_gross_tax = $10,757.71

#[test]
declaration scope Test_IPC10_Row_6_Below:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_6_Below:
  definition regional.liquidable_base equals $2,673,999.00
  assertion regional.regional_gross_tax = $32,255.10

#[test]
declaration scope Test_IPC10_Row_6_At:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC10_Row_6_At:
  definition regional.liquidable_base equals $2,673,999.01
  definition generic.liquidable_base equals $2,673,999.01
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $32,255.10
  assertion generic.gross_tax = $32,255.10

#[test]
declaration scope Test_IPC10_Row_6_Above:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_6_Above:
  definition regional.liquidable_base equals $2,673,999.02
  assertion regional.regional_gross_tax = $32,255.10

#[test]
declaration scope Test_IPC10_Row_6_Rate:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_6_Rate:
  definition regional.liquidable_base equals $2,683,999.01
  assertion regional.regional_gross_tax = $32,467.10

#[test]
declaration scope Test_IPC10_Row_7_Below:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_7_Below:
  definition regional.liquidable_base equals $5,347,998.02
  assertion regional.regional_gross_tax = $88,943.88

#[test]
declaration scope Test_IPC10_Row_7_At:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC10_Row_7_At:
  definition regional.liquidable_base equals $5,347,998.03
  definition generic.liquidable_base equals $5,347,998.03
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $88,943.88
  assertion generic.gross_tax = $88,943.88

#[test]
declaration scope Test_IPC10_Row_7_Above:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_7_Above:
  definition regional.liquidable_base equals $5,347,998.04
  assertion regional.regional_gross_tax = $88,943.88

#[test]
declaration scope Test_IPC10_Row_7_Rate:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_7_Rate:
  definition regional.liquidable_base equals $5,357,998.03
  assertion regional.regional_gross_tax = $89,205.88

#[test]
declaration scope Test_IPC10_Row_8_Below:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_8_Below:
  definition regional.liquidable_base equals $10,695,996.05
  assertion regional.regional_gross_tax = $229,061.43

#[test]
declaration scope Test_IPC10_Row_8_At:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax
  parameters scope Ip_comunitat_valenciana.IpComunitatValencianaParameters
  generic scope Ip_gross_tax.IpGrossTax

scope Test_IPC10_Row_8_At:
  definition regional.liquidable_base equals $10,695,996.06
  definition generic.liquidable_base equals $10,695,996.06
  definition generic.scale_brackets equals parameters.regional_scale_brackets
  assertion regional.regional_gross_tax = $229,061.43
  assertion generic.gross_tax = $229,061.43

#[test]
declaration scope Test_IPC10_Row_8_Above:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_8_Above:
  definition regional.liquidable_base equals $10,695,996.07
  assertion regional.regional_gross_tax = $229,061.43

#[test]
declaration scope Test_IPC10_Row_8_Rate:
  regional scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_IPC10_Row_8_Rate:
  definition regional.liquidable_base equals $10,705,996.06
  assertion regional.regional_gross_tax = $229,411.43

#[test]
declaration scope Test_IPC10_Quota_Below:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_Quota_Below:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.eligible_startup_shares_value equals $0.00
  definition result.eligible_startup_loans_value equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC10_Quota_At:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_Quota_At:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.eligible_startup_shares_value equals $0.00
  definition result.eligible_startup_loans_value equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC10_Quota_Above:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_Quota_Above:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.eligible_startup_shares_value equals $0.00
  definition result.eligible_startup_loans_value equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.01

#[test]
declaration scope Test_IPC10_Shares_0:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_Shares_0:
  definition result.investment_value equals $100.00
  definition result.is_loan equals false
  definition result.term_in_years equals 0
  definition result.maximum_annual_principal_repayment_rate equals 90%
  assertion result.eligible_investment_value = $0.00

#[test]
declaration scope Test_IPC10_Shares_2:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_Shares_2:
  definition result.investment_value equals $100.00
  definition result.is_loan equals false
  definition result.term_in_years equals 2
  definition result.maximum_annual_principal_repayment_rate equals 90%
  assertion result.eligible_investment_value = $0.00

#[test]
declaration scope Test_IPC10_Shares_3:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_Shares_3:
  definition result.investment_value equals $100.00
  definition result.is_loan equals false
  definition result.term_in_years equals 3
  definition result.maximum_annual_principal_repayment_rate equals 90%
  assertion result.eligible_investment_value = $100.00

#[test]
declaration scope Test_IPC10_Shares_4:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_Shares_4:
  definition result.investment_value equals $100.00
  definition result.is_loan equals false
  definition result.term_in_years equals 4
  definition result.maximum_annual_principal_repayment_rate equals 90%
  assertion result.eligible_investment_value = $100.00

#[test]
declaration scope Test_IPC10_Loan_0:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_Loan_0:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 0
  definition result.maximum_annual_principal_repayment_rate equals 40%
  assertion result.eligible_investment_value = $0.00

#[test]
declaration scope Test_IPC10_Loan_2:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_Loan_2:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 2
  definition result.maximum_annual_principal_repayment_rate equals 40%
  assertion result.eligible_investment_value = $0.00

#[test]
declaration scope Test_IPC10_Loan_3:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_Loan_3:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 3
  definition result.maximum_annual_principal_repayment_rate equals 40%
  assertion result.eligible_investment_value = $100.00

#[test]
declaration scope Test_IPC10_Loan_4:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_Loan_4:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 4
  definition result.maximum_annual_principal_repayment_rate equals 40%
  assertion result.eligible_investment_value = $100.00

#[test]
declaration scope Test_IPC10_LoanRate_0:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_LoanRate_0:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 3
  definition result.maximum_annual_principal_repayment_rate equals 0%
  assertion result.eligible_investment_value = $100.00

#[test]
declaration scope Test_IPC10_LoanRate_39_99:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_LoanRate_39_99:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 3
  definition result.maximum_annual_principal_repayment_rate equals 39.99%
  assertion result.eligible_investment_value = $100.00

#[test]
declaration scope Test_IPC10_LoanRate_40:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_LoanRate_40:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 3
  definition result.maximum_annual_principal_repayment_rate equals 40%
  assertion result.eligible_investment_value = $100.00

#[test]
declaration scope Test_IPC10_LoanRate_40_01:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_LoanRate_40_01:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 3
  definition result.maximum_annual_principal_repayment_rate equals 40.01%
  assertion result.eligible_investment_value = $0.00

#[test]
declaration scope Test_IPC10_NegativeLoan:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_IPC10_NegativeLoan:
  definition result.investment_value equals -$5.00
  definition result.is_loan equals true
  definition result.term_in_years equals 4
  definition result.maximum_annual_principal_repayment_rate equals 10%
  assertion result.eligible_investment_value = $0.00

#[test]
declaration scope Test_IPC10_SharesAndLoans:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_SharesAndLoans:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.eligible_startup_shares_value equals $10.00
  definition result.eligible_startup_loans_value equals $20.00
  assertion result.regional_deduction_amount = $24.00
  assertion result.deductions_and_bonuses_amount = $44.00

#[test]
declaration scope Test_IPC10_NegativeShares:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_NegativeShares:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $100.00
  definition result.eligible_startup_shares_value equals -$1.00
  definition result.eligible_startup_loans_value equals $20.00
  assertion result.regional_deduction_amount = $16.00
  assertion result.deductions_and_bonuses_amount = $36.00

#[test]
declaration scope Test_IPC10_NoWealth:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_NoWealth:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $0.00
  definition result.eligible_startup_shares_value equals $25.00
  definition result.eligible_startup_loans_value equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC10_NegativeWealth:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_NegativeWealth:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals -$1.00
  definition result.eligible_startup_shares_value equals $0.00
  definition result.eligible_startup_loans_value equals $25.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC10_SingleRounding:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_SingleRounding:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.net_wealth equals $3.00
  definition result.eligible_startup_shares_value equals $0.00
  definition result.eligible_startup_loans_value equals $1.00
  assertion result.regional_deduction_amount = $26.67
  assertion result.deductions_and_bonuses_amount = $46.67

#[test]
declaration scope Test_IPC10_InvestmentCap_Below:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_InvestmentCap_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $100.00
  definition result.eligible_startup_shares_value equals $50.00
  definition result.eligible_startup_loans_value equals $49.99
  assertion result.regional_deduction_amount = $99.99
  assertion result.deductions_and_bonuses_amount = $99.99

#[test]
declaration scope Test_IPC10_InvestmentCap_At:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_InvestmentCap_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $100.00
  definition result.eligible_startup_shares_value equals $50.00
  definition result.eligible_startup_loans_value equals $50.00
  assertion result.regional_deduction_amount = $100.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC10_InvestmentCap_Above:
  result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_IPC10_InvestmentCap_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $100.00
  definition result.eligible_startup_shares_value equals $50.00
  definition result.eligible_startup_loans_value equals $50.01
  assertion result.regional_deduction_amount = $100.00
  assertion result.deductions_and_bonuses_amount = $100.00
```
