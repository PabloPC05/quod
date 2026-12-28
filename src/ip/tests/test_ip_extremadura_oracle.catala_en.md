> Module Test_Ip_extremadura_Oracle
> Using Ip_extremadura
> Using Fiscal_math

# Oracle ciego — W7-IPC-11

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_11_Disability_0_3299_Oracle:
  output result scope Ip_extremadura.IpExtremaduraParameters

scope Test_W7_IPC_11_Disability_0_3299_Oracle:
  definition result.disability_percentage equals 0.3299
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $500,000.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.30% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.45% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.75% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.35% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.01 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.95% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.55% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 3.15% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.75% }]


#[test]
declaration scope Test_W7_IPC_11_Disability_0_33_Oracle:
  output result scope Ip_extremadura.IpExtremaduraParameters

scope Test_W7_IPC_11_Disability_0_33_Oracle:
  definition result.disability_percentage equals 0.33
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $600,000.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.30% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.45% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.75% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.35% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.01 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.95% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.55% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 3.15% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.75% }]


#[test]
declaration scope Test_W7_IPC_11_Disability_0_4999_Oracle:
  output result scope Ip_extremadura.IpExtremaduraParameters

scope Test_W7_IPC_11_Disability_0_4999_Oracle:
  definition result.disability_percentage equals 0.4999
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $600,000.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.30% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.45% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.75% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.35% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.01 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.95% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.55% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 3.15% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.75% }]


#[test]
declaration scope Test_W7_IPC_11_Disability_0_50_Oracle:
  output result scope Ip_extremadura.IpExtremaduraParameters

scope Test_W7_IPC_11_Disability_0_50_Oracle:
  definition result.disability_percentage equals 0.50
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $700,000.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.30% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.45% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.75% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.35% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.01 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.95% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.55% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 3.15% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.75% }]


#[test]
declaration scope Test_W7_IPC_11_Disability_0_6499_Oracle:
  output result scope Ip_extremadura.IpExtremaduraParameters

scope Test_W7_IPC_11_Disability_0_6499_Oracle:
  definition result.disability_percentage equals 0.6499
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $700,000.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.30% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.45% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.75% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.35% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.01 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.95% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.55% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 3.15% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.75% }]


#[test]
declaration scope Test_W7_IPC_11_Disability_0_65_Oracle:
  output result scope Ip_extremadura.IpExtremaduraParameters

scope Test_W7_IPC_11_Disability_0_65_Oracle:
  definition result.disability_percentage equals 0.65
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $800,000.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.30% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.45% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.75% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 1.35% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.01 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.95% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 2.55% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 3.15% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.75% }]


#[test]
declaration scope Test_W7_IPC_11_ReliefZeroInputs_Oracle:
  output result scope Ip_extremadura.IpExtremaduraRelief

scope Test_W7_IPC_11_ReliefZeroInputs_Oracle:
  definition result.net_gross_tax equals $100,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  assertion result.regional_bonus_amount = $100,000.00
  assertion result.deductions_and_bonuses_amount = $100,000.00


```
