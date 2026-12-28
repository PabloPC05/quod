> Module Test_Ip_cataluna_Oracle
> Using Ip_cataluna
> Using Fiscal_math

# Oracle ciego — W7-IPC-09

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_09_Parameters_Oracle:
  output result scope Ip_cataluna.IpCatalunaParameters

scope Test_W7_IPC_09_Parameters_Oracle:
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $500,000.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.210% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.315% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.525% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,500.00 -- applicable_rate: 0.945% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.75 -- bracket_width: Present content $1,336,999.26 -- applicable_rate: 1.365% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.785% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.205% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Present content $9,304,003.94 -- applicable_rate: 2.750% }; Fiscal_math.ScaleBracket { -- bracket_floor: $20,000,000.00 -- bracket_width: Absent -- applicable_rate: 3.480% }]


#[test]
declaration scope Test_W7_IPC_09_Scale1_Below_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale1_Below_Oracle:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_09_Scale1_At_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale1_At_Oracle:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_09_Scale1_Above_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale1_Above_Oracle:
  definition result.liquidable_base equals $0.01
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_09_Scale2_Below_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale2_Below_Oracle:
  definition result.liquidable_base equals $167,129.44
  assertion result.regional_gross_tax = $350.97


#[test]
declaration scope Test_W7_IPC_09_Scale2_At_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale2_At_Oracle:
  definition result.liquidable_base equals $167,129.45
  assertion result.regional_gross_tax = $350.97


#[test]
declaration scope Test_W7_IPC_09_Scale2_Above_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale2_Above_Oracle:
  definition result.liquidable_base equals $167,129.46
  assertion result.regional_gross_tax = $350.97


#[test]
declaration scope Test_W7_IPC_09_Scale3_Below_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale3_Below_Oracle:
  definition result.liquidable_base equals $334,252.87
  assertion result.regional_gross_tax = $877.41


#[test]
declaration scope Test_W7_IPC_09_Scale3_At_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale3_At_Oracle:
  definition result.liquidable_base equals $334,252.88
  assertion result.regional_gross_tax = $877.41


#[test]
declaration scope Test_W7_IPC_09_Scale3_Above_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale3_Above_Oracle:
  definition result.liquidable_base equals $334,252.89
  assertion result.regional_gross_tax = $877.41


#[test]
declaration scope Test_W7_IPC_09_Scale4_Below_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale4_Below_Oracle:
  definition result.liquidable_base equals $668,499.74
  assertion result.regional_gross_tax = $2,632.21


#[test]
declaration scope Test_W7_IPC_09_Scale4_At_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale4_At_Oracle:
  definition result.liquidable_base equals $668,499.75
  assertion result.regional_gross_tax = $2,632.21


#[test]
declaration scope Test_W7_IPC_09_Scale4_Above_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale4_Above_Oracle:
  definition result.liquidable_base equals $668,499.76
  assertion result.regional_gross_tax = $2,632.21


#[test]
declaration scope Test_W7_IPC_09_Scale5_Below_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale5_Below_Oracle:
  definition result.liquidable_base equals $1,336,999.74
  assertion result.regional_gross_tax = $8,949.53


#[test]
declaration scope Test_W7_IPC_09_Scale5_At_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale5_At_Oracle:
  definition result.liquidable_base equals $1,336,999.75
  assertion result.regional_gross_tax = $8,949.54


#[test]
declaration scope Test_W7_IPC_09_Scale5_Above_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale5_Above_Oracle:
  definition result.liquidable_base equals $1,336,999.76
  assertion result.regional_gross_tax = $8,949.54


#[test]
declaration scope Test_W7_IPC_09_Scale6_Below_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale6_Below_Oracle:
  definition result.liquidable_base equals $2,673,999.00
  assertion result.regional_gross_tax = $27,199.58


#[test]
declaration scope Test_W7_IPC_09_Scale6_At_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale6_At_Oracle:
  definition result.liquidable_base equals $2,673,999.01
  assertion result.regional_gross_tax = $27,199.58


#[test]
declaration scope Test_W7_IPC_09_Scale6_Above_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale6_Above_Oracle:
  definition result.liquidable_base equals $2,673,999.02
  assertion result.regional_gross_tax = $27,199.58


#[test]
declaration scope Test_W7_IPC_09_Scale7_Below_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale7_Below_Oracle:
  definition result.liquidable_base equals $5,347,998.02
  assertion result.regional_gross_tax = $74,930.46


#[test]
declaration scope Test_W7_IPC_09_Scale7_At_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale7_At_Oracle:
  definition result.liquidable_base equals $5,347,998.03
  assertion result.regional_gross_tax = $74,930.46


#[test]
declaration scope Test_W7_IPC_09_Scale7_Above_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale7_Above_Oracle:
  definition result.liquidable_base equals $5,347,998.04
  assertion result.regional_gross_tax = $74,930.46


#[test]
declaration scope Test_W7_IPC_09_Scale8_Below_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale8_Below_Oracle:
  definition result.liquidable_base equals $10,695,996.05
  assertion result.regional_gross_tax = $192,853.82


#[test]
declaration scope Test_W7_IPC_09_Scale8_At_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale8_At_Oracle:
  definition result.liquidable_base equals $10,695,996.06
  assertion result.regional_gross_tax = $192,853.82


#[test]
declaration scope Test_W7_IPC_09_Scale8_Above_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale8_Above_Oracle:
  definition result.liquidable_base equals $10,695,996.07
  assertion result.regional_gross_tax = $192,853.82


#[test]
declaration scope Test_W7_IPC_09_Scale9_Below_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale9_Below_Oracle:
  definition result.liquidable_base equals $19,999,999.99
  assertion result.regional_gross_tax = $448,713.93


#[test]
declaration scope Test_W7_IPC_09_Scale9_At_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale9_At_Oracle:
  definition result.liquidable_base equals $20,000,000.00
  assertion result.regional_gross_tax = $448,713.93


#[test]
declaration scope Test_W7_IPC_09_Scale9_Above_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_Scale9_Above_Oracle:
  definition result.liquidable_base equals $20,000,000.01
  assertion result.regional_gross_tax = $448,713.93


#[test]
declaration scope Test_W7_IPC_09_ScaleNegative_Oracle:
  output result scope Ip_cataluna.IpCatalunaRegionalGrossTax

scope Test_W7_IPC_09_ScaleNegative_Oracle:
  definition result.liquidable_base equals -$0.01
  assertion result.regional_gross_tax = $0.00


```
