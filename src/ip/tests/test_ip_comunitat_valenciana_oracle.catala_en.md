> Module Test_Ip_comunitat_valenciana_Oracle
> Using Ip_comunitat_valenciana
> Using Fiscal_math

# Oracle ciego — W7-IPC-10

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_10_Parameters_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaParameters

scope Test_W7_IPC_10_Parameters_Oracle:
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $2,000,000.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.25% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.37% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.62% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.12% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.62% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.12% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.62% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]


#[test]
declaration scope Test_W7_IPC_10_Scale1_Below_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale1_Below_Oracle:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_10_Scale1_At_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale1_At_Oracle:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_10_Scale1_Above_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale1_Above_Oracle:
  definition result.liquidable_base equals $0.01
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_10_Scale2_Below_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale2_Below_Oracle:
  definition result.liquidable_base equals $167,129.44
  assertion result.regional_gross_tax = $417.82


#[test]
declaration scope Test_W7_IPC_10_Scale2_At_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale2_At_Oracle:
  definition result.liquidable_base equals $167,129.45
  assertion result.regional_gross_tax = $417.82


#[test]
declaration scope Test_W7_IPC_10_Scale2_Above_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale2_Above_Oracle:
  definition result.liquidable_base equals $167,129.46
  assertion result.regional_gross_tax = $417.82


#[test]
declaration scope Test_W7_IPC_10_Scale3_Below_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale3_Below_Oracle:
  definition result.liquidable_base equals $334,252.87
  assertion result.regional_gross_tax = $1,036.18


#[test]
declaration scope Test_W7_IPC_10_Scale3_At_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale3_At_Oracle:
  definition result.liquidable_base equals $334,252.88
  assertion result.regional_gross_tax = $1,036.18


#[test]
declaration scope Test_W7_IPC_10_Scale3_Above_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale3_Above_Oracle:
  definition result.liquidable_base equals $334,252.89
  assertion result.regional_gross_tax = $1,036.18


#[test]
declaration scope Test_W7_IPC_10_Scale4_Below_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale4_Below_Oracle:
  definition result.liquidable_base equals $668,499.74
  assertion result.regional_gross_tax = $3,108.51


#[test]
declaration scope Test_W7_IPC_10_Scale4_At_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale4_At_Oracle:
  definition result.liquidable_base equals $668,499.75
  assertion result.regional_gross_tax = $3,108.51


#[test]
declaration scope Test_W7_IPC_10_Scale4_Above_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale4_Above_Oracle:
  definition result.liquidable_base equals $668,499.76
  assertion result.regional_gross_tax = $3,108.51


#[test]
declaration scope Test_W7_IPC_10_Scale5_Below_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale5_Below_Oracle:
  definition result.liquidable_base equals $1,336,999.50
  assertion result.regional_gross_tax = $10,595.71


#[test]
declaration scope Test_W7_IPC_10_Scale5_At_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale5_At_Oracle:
  definition result.liquidable_base equals $1,336,999.51
  assertion result.regional_gross_tax = $10,595.71


#[test]
declaration scope Test_W7_IPC_10_Scale5_Above_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale5_Above_Oracle:
  definition result.liquidable_base equals $1,336,999.52
  assertion result.regional_gross_tax = $10,595.71


#[test]
declaration scope Test_W7_IPC_10_Scale6_Below_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale6_Below_Oracle:
  definition result.liquidable_base equals $2,673,999.00
  assertion result.regional_gross_tax = $32,255.10


#[test]
declaration scope Test_W7_IPC_10_Scale6_At_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale6_At_Oracle:
  definition result.liquidable_base equals $2,673,999.01
  assertion result.regional_gross_tax = $32,255.10


#[test]
declaration scope Test_W7_IPC_10_Scale6_Above_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale6_Above_Oracle:
  definition result.liquidable_base equals $2,673,999.02
  assertion result.regional_gross_tax = $32,255.10


#[test]
declaration scope Test_W7_IPC_10_Scale7_Below_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale7_Below_Oracle:
  definition result.liquidable_base equals $5,347,998.02
  assertion result.regional_gross_tax = $88,943.88


#[test]
declaration scope Test_W7_IPC_10_Scale7_At_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale7_At_Oracle:
  definition result.liquidable_base equals $5,347,998.03
  assertion result.regional_gross_tax = $88,943.88


#[test]
declaration scope Test_W7_IPC_10_Scale7_Above_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale7_Above_Oracle:
  definition result.liquidable_base equals $5,347,998.04
  assertion result.regional_gross_tax = $88,943.88


#[test]
declaration scope Test_W7_IPC_10_Scale8_Below_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale8_Below_Oracle:
  definition result.liquidable_base equals $10,695,996.05
  assertion result.regional_gross_tax = $229,061.43


#[test]
declaration scope Test_W7_IPC_10_Scale8_At_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale8_At_Oracle:
  definition result.liquidable_base equals $10,695,996.06
  assertion result.regional_gross_tax = $229,061.43


#[test]
declaration scope Test_W7_IPC_10_Scale8_Above_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_Scale8_Above_Oracle:
  definition result.liquidable_base equals $10,695,996.07
  assertion result.regional_gross_tax = $229,061.43


#[test]
declaration scope Test_W7_IPC_10_ScaleNegative_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRegionalGrossTax

scope Test_W7_IPC_10_ScaleNegative_Oracle:
  definition result.liquidable_base equals -$0.01
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_10_Startup_2_0_40_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_W7_IPC_10_Startup_2_0_40_Oracle:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 2
  definition result.maximum_annual_principal_repayment_rate equals 0.40
  assertion result.eligible_investment_value = $0.00


#[test]
declaration scope Test_W7_IPC_10_Startup_3_0_40_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_W7_IPC_10_Startup_3_0_40_Oracle:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 3
  definition result.maximum_annual_principal_repayment_rate equals 0.40
  assertion result.eligible_investment_value = $100.00


#[test]
declaration scope Test_W7_IPC_10_Startup_3_0_4001_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaStartupInvestment

scope Test_W7_IPC_10_Startup_3_0_4001_Oracle:
  definition result.investment_value equals $100.00
  definition result.is_loan equals true
  definition result.term_in_years equals 3
  definition result.maximum_annual_principal_repayment_rate equals 0.4001
  assertion result.eligible_investment_value = $0.00


#[test]
declaration scope Test_W7_IPC_10_ReliefZeroInputs_Oracle:
  output result scope Ip_comunitat_valenciana.IpComunitatValencianaRelief

scope Test_W7_IPC_10_ReliefZeroInputs_Oracle:
  definition result.net_gross_tax equals $100,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.eligible_startup_shares_value equals $0.00
  definition result.eligible_startup_loans_value equals $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00


```
