> Module Test_Ip_murcia_Oracle
> Using Ip_murcia
> Using Fiscal_math

# Oracle ciego — W7-IPC-15

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_15_Parameters_Oracle:
  output result scope Ip_murcia.IpMurciaParameters

scope Test_W7_IPC_15_Parameters_Oracle:
  assertion result.regional_minimum_approved = false
  assertion result.regional_minimum_amount = $0.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]


#[test]
declaration scope Test_W7_IPC_15_Scale1_Below_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale1_Below_Oracle:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_15_Scale1_At_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale1_At_Oracle:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_15_Scale1_Above_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale1_Above_Oracle:
  definition result.liquidable_base equals $0.01
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_15_Scale2_Below_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale2_Below_Oracle:
  definition result.liquidable_base equals $167,129.44
  assertion result.regional_gross_tax = $334.26


#[test]
declaration scope Test_W7_IPC_15_Scale2_At_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale2_At_Oracle:
  definition result.liquidable_base equals $167,129.45
  assertion result.regional_gross_tax = $334.26


#[test]
declaration scope Test_W7_IPC_15_Scale2_Above_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale2_Above_Oracle:
  definition result.liquidable_base equals $167,129.46
  assertion result.regional_gross_tax = $334.26


#[test]
declaration scope Test_W7_IPC_15_Scale3_Below_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale3_Below_Oracle:
  definition result.liquidable_base equals $334,252.87
  assertion result.regional_gross_tax = $835.63


#[test]
declaration scope Test_W7_IPC_15_Scale3_At_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale3_At_Oracle:
  definition result.liquidable_base equals $334,252.88
  assertion result.regional_gross_tax = $835.63


#[test]
declaration scope Test_W7_IPC_15_Scale3_Above_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale3_Above_Oracle:
  definition result.liquidable_base equals $334,252.89
  assertion result.regional_gross_tax = $835.63


#[test]
declaration scope Test_W7_IPC_15_Scale4_Below_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale4_Below_Oracle:
  definition result.liquidable_base equals $668,499.74
  assertion result.regional_gross_tax = $2,506.86


#[test]
declaration scope Test_W7_IPC_15_Scale4_At_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale4_At_Oracle:
  definition result.liquidable_base equals $668,499.75
  assertion result.regional_gross_tax = $2,506.86


#[test]
declaration scope Test_W7_IPC_15_Scale4_Above_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale4_Above_Oracle:
  definition result.liquidable_base equals $668,499.76
  assertion result.regional_gross_tax = $2,506.86


#[test]
declaration scope Test_W7_IPC_15_Scale5_Below_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale5_Below_Oracle:
  definition result.liquidable_base equals $1,336,999.50
  assertion result.regional_gross_tax = $8,523.36


#[test]
declaration scope Test_W7_IPC_15_Scale5_At_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale5_At_Oracle:
  definition result.liquidable_base equals $1,336,999.51
  assertion result.regional_gross_tax = $8,523.36


#[test]
declaration scope Test_W7_IPC_15_Scale5_Above_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale5_Above_Oracle:
  definition result.liquidable_base equals $1,336,999.52
  assertion result.regional_gross_tax = $8,523.36


#[test]
declaration scope Test_W7_IPC_15_Scale6_Below_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale6_Below_Oracle:
  definition result.liquidable_base equals $2,673,999.00
  assertion result.regional_gross_tax = $25,904.35


#[test]
declaration scope Test_W7_IPC_15_Scale6_At_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale6_At_Oracle:
  definition result.liquidable_base equals $2,673,999.01
  assertion result.regional_gross_tax = $25,904.35


#[test]
declaration scope Test_W7_IPC_15_Scale6_Above_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale6_Above_Oracle:
  definition result.liquidable_base equals $2,673,999.02
  assertion result.regional_gross_tax = $25,904.35


#[test]
declaration scope Test_W7_IPC_15_Scale7_Below_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale7_Below_Oracle:
  definition result.liquidable_base equals $5,347,998.02
  assertion result.regional_gross_tax = $71,362.33


#[test]
declaration scope Test_W7_IPC_15_Scale7_At_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale7_At_Oracle:
  definition result.liquidable_base equals $5,347,998.03
  assertion result.regional_gross_tax = $71,362.33


#[test]
declaration scope Test_W7_IPC_15_Scale7_Above_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale7_Above_Oracle:
  definition result.liquidable_base equals $5,347,998.04
  assertion result.regional_gross_tax = $71,362.33


#[test]
declaration scope Test_W7_IPC_15_Scale8_Below_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale8_Below_Oracle:
  definition result.liquidable_base equals $10,695,996.05
  assertion result.regional_gross_tax = $183,670.29


#[test]
declaration scope Test_W7_IPC_15_Scale8_At_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale8_At_Oracle:
  definition result.liquidable_base equals $10,695,996.06
  assertion result.regional_gross_tax = $183,670.29


#[test]
declaration scope Test_W7_IPC_15_Scale8_Above_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_Scale8_Above_Oracle:
  definition result.liquidable_base equals $10,695,996.07
  assertion result.regional_gross_tax = $183,670.29


#[test]
declaration scope Test_W7_IPC_15_ScaleNegative_Oracle:
  output result scope Ip_murcia.IpMurciaRegionalGrossTax

scope Test_W7_IPC_15_ScaleNegative_Oracle:
  definition result.liquidable_base equals -$0.01
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_15_Contribution_2027_01_01_Oracle:
  output result scope Ip_murcia.IpMurciaProjectContribution

scope Test_W7_IPC_15_Contribution_2027_01_01_Oracle:
  definition result.project_contribution equals $100.00
  definition result.contribution_date equals |2027-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $100.00


#[test]
declaration scope Test_W7_IPC_15_Contribution_2027_12_31_Oracle:
  output result scope Ip_murcia.IpMurciaProjectContribution

scope Test_W7_IPC_15_Contribution_2027_12_31_Oracle:
  definition result.project_contribution equals $100.00
  definition result.contribution_date equals |2027-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $100.00


#[test]
declaration scope Test_W7_IPC_15_Contribution_2026_12_31_Oracle:
  output result scope Ip_murcia.IpMurciaProjectContribution

scope Test_W7_IPC_15_Contribution_2026_12_31_Oracle:
  definition result.project_contribution equals $100.00
  definition result.contribution_date equals |2026-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $0.00


#[test]
declaration scope Test_W7_IPC_15_Contribution_2028_01_01_Oracle:
  output result scope Ip_murcia.IpMurciaProjectContribution

scope Test_W7_IPC_15_Contribution_2028_01_01_Oracle:
  definition result.project_contribution equals $100.00
  definition result.contribution_date equals |2028-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.eligible_project_contribution = $0.00


#[test]
declaration scope Test_W7_IPC_15_ReliefZeroInputs_Oracle:
  output result scope Ip_murcia.IpMurciaRelief

scope Test_W7_IPC_15_ReliefZeroInputs_Oracle:
  definition result.net_gross_tax equals $100,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.project_contributions equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00


```
