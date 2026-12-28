> Module Test_Ip_galicia_Oracle
> Using Ip_galicia
> Using Fiscal_math

# Oracle ciego — W7-IPC-12

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_12_Parameters_Oracle:
  output result scope Ip_galicia.IpGaliciaParameters

scope Test_W7_IPC_12_Parameters_Oracle:
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $700,000.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.20% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.30% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.50% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.90% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.30% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.70% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.10% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.50% }]


#[test]
declaration scope Test_W7_IPC_12_Scale1_Below_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale1_Below_Oracle:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_12_Scale1_At_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale1_At_Oracle:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_12_Scale1_Above_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale1_Above_Oracle:
  definition result.liquidable_base equals $0.01
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_12_Scale2_Below_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale2_Below_Oracle:
  definition result.liquidable_base equals $167,129.44
  assertion result.regional_gross_tax = $334.26


#[test]
declaration scope Test_W7_IPC_12_Scale2_At_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale2_At_Oracle:
  definition result.liquidable_base equals $167,129.45
  assertion result.regional_gross_tax = $334.26


#[test]
declaration scope Test_W7_IPC_12_Scale2_Above_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale2_Above_Oracle:
  definition result.liquidable_base equals $167,129.46
  assertion result.regional_gross_tax = $334.26


#[test]
declaration scope Test_W7_IPC_12_Scale3_Below_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale3_Below_Oracle:
  definition result.liquidable_base equals $334,252.87
  assertion result.regional_gross_tax = $835.63


#[test]
declaration scope Test_W7_IPC_12_Scale3_At_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale3_At_Oracle:
  definition result.liquidable_base equals $334,252.88
  assertion result.regional_gross_tax = $835.63


#[test]
declaration scope Test_W7_IPC_12_Scale3_Above_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale3_Above_Oracle:
  definition result.liquidable_base equals $334,252.89
  assertion result.regional_gross_tax = $835.63


#[test]
declaration scope Test_W7_IPC_12_Scale4_Below_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale4_Below_Oracle:
  definition result.liquidable_base equals $668,499.74
  assertion result.regional_gross_tax = $2,506.86


#[test]
declaration scope Test_W7_IPC_12_Scale4_At_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale4_At_Oracle:
  definition result.liquidable_base equals $668,499.75
  assertion result.regional_gross_tax = $2,506.86


#[test]
declaration scope Test_W7_IPC_12_Scale4_Above_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale4_Above_Oracle:
  definition result.liquidable_base equals $668,499.76
  assertion result.regional_gross_tax = $2,506.86


#[test]
declaration scope Test_W7_IPC_12_Scale5_Below_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale5_Below_Oracle:
  definition result.liquidable_base equals $1,336,999.50
  assertion result.regional_gross_tax = $8,523.36


#[test]
declaration scope Test_W7_IPC_12_Scale5_At_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale5_At_Oracle:
  definition result.liquidable_base equals $1,336,999.51
  assertion result.regional_gross_tax = $8,523.36


#[test]
declaration scope Test_W7_IPC_12_Scale5_Above_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale5_Above_Oracle:
  definition result.liquidable_base equals $1,336,999.52
  assertion result.regional_gross_tax = $8,523.36


#[test]
declaration scope Test_W7_IPC_12_Scale6_Below_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale6_Below_Oracle:
  definition result.liquidable_base equals $2,673,999.00
  assertion result.regional_gross_tax = $25,904.35


#[test]
declaration scope Test_W7_IPC_12_Scale6_At_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale6_At_Oracle:
  definition result.liquidable_base equals $2,673,999.01
  assertion result.regional_gross_tax = $25,904.35


#[test]
declaration scope Test_W7_IPC_12_Scale6_Above_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale6_Above_Oracle:
  definition result.liquidable_base equals $2,673,999.02
  assertion result.regional_gross_tax = $25,904.35


#[test]
declaration scope Test_W7_IPC_12_Scale7_Below_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale7_Below_Oracle:
  definition result.liquidable_base equals $5,347,998.02
  assertion result.regional_gross_tax = $71,362.33


#[test]
declaration scope Test_W7_IPC_12_Scale7_At_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale7_At_Oracle:
  definition result.liquidable_base equals $5,347,998.03
  assertion result.regional_gross_tax = $71,362.33


#[test]
declaration scope Test_W7_IPC_12_Scale7_Above_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale7_Above_Oracle:
  definition result.liquidable_base equals $5,347,998.04
  assertion result.regional_gross_tax = $71,362.33


#[test]
declaration scope Test_W7_IPC_12_Scale8_Below_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale8_Below_Oracle:
  definition result.liquidable_base equals $10,695,996.05
  assertion result.regional_gross_tax = $183,670.29


#[test]
declaration scope Test_W7_IPC_12_Scale8_At_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale8_At_Oracle:
  definition result.liquidable_base equals $10,695,996.06
  assertion result.regional_gross_tax = $183,670.29


#[test]
declaration scope Test_W7_IPC_12_Scale8_Above_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_Scale8_Above_Oracle:
  definition result.liquidable_base equals $10,695,996.07
  assertion result.regional_gross_tax = $183,670.29


#[test]
declaration scope Test_W7_IPC_12_ScaleNegative_Oracle:
  output result scope Ip_galicia.IpGaliciaRegionalGrossTax

scope Test_W7_IPC_12_ScaleNegative_Oracle:
  definition result.liquidable_base equals -$0.01
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_12_ReliefZeroInputs_Oracle:
  output result scope Ip_galicia.IpGaliciaRelief

scope Test_W7_IPC_12_ReliefZeroInputs_Oracle:
  definition result.net_gross_tax equals $100,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_quota_after_deductions equals $0.00
  definition result.net_wealth equals $0.00
  definition result.new_company_value equals $0.00
  definition result.agricultural_investment_value equals $0.00
  definition result.rural_land_value equals $0.00
  definition result.historic_building_value equals $0.00
  definition result.historic_company_value equals $0.00
  definition result.land_recovery_value equals $0.00
  assertion result.provisional_ip_tax_due = $50,000.00
  assertion result.provisional_itsgf_tax_due = $0.00
  assertion result.regional_deduction_amount = $0.00
  assertion result.regional_bonus_amount = $50,000.00
  assertion result.deductions_and_bonuses_amount = $50,000.00


```
