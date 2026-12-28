> Module Test_Ip_illes_balears_Oracle
> Using Ip_illes_balears
> Using Fiscal_math

# Oracle ciego — W7-IPC-04

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_04_Parameters_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsParameters

scope Test_W7_IPC_04_Parameters_Oracle:
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $3,000,000.00
  assertion result.regional_scale_approved = true
  assertion result.regional_scale_brackets = [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $170,472.04 -- applicable_rate: 0.28% }; Fiscal_math.ScaleBracket { -- bracket_floor: $170,472.04 -- bracket_width: Present content $170,465.00 -- applicable_rate: 0.41% }; Fiscal_math.ScaleBracket { -- bracket_floor: $340,937.04 -- bracket_width: Present content $340,932.71 -- applicable_rate: 0.69% }; Fiscal_math.ScaleBracket { -- bracket_floor: $681,869.75 -- bracket_width: Present content $654,869.76 -- applicable_rate: 1.24% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,739.51 -- bracket_width: Present content $1,390,739.49 -- applicable_rate: 1.79% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,727,479.00 -- bracket_width: Present content $2,727,479.00 -- applicable_rate: 2.35% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,454,958.00 -- bracket_width: Present content $5,454,957.99 -- applicable_rate: 2.90% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,909,915.99 -- bracket_width: Absent -- applicable_rate: 3.45% }]


#[test]
declaration scope Test_W7_IPC_04_Scale1_Below_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale1_Below_Oracle:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_04_Scale1_At_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale1_At_Oracle:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_04_Scale1_Above_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale1_Above_Oracle:
  definition result.liquidable_base equals $0.01
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_04_Scale2_Below_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale2_Below_Oracle:
  definition result.liquidable_base equals $170,472.03
  assertion result.regional_gross_tax = $477.32


#[test]
declaration scope Test_W7_IPC_04_Scale2_At_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale2_At_Oracle:
  definition result.liquidable_base equals $170,472.04
  assertion result.regional_gross_tax = $477.32


#[test]
declaration scope Test_W7_IPC_04_Scale2_Above_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale2_Above_Oracle:
  definition result.liquidable_base equals $170,472.05
  assertion result.regional_gross_tax = $477.32


#[test]
declaration scope Test_W7_IPC_04_Scale3_Below_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale3_Below_Oracle:
  definition result.liquidable_base equals $340,937.03
  assertion result.regional_gross_tax = $1,176.23


#[test]
declaration scope Test_W7_IPC_04_Scale3_At_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale3_At_Oracle:
  definition result.liquidable_base equals $340,937.04
  assertion result.regional_gross_tax = $1,176.23


#[test]
declaration scope Test_W7_IPC_04_Scale3_Above_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale3_Above_Oracle:
  definition result.liquidable_base equals $340,937.05
  assertion result.regional_gross_tax = $1,176.23


#[test]
declaration scope Test_W7_IPC_04_Scale4_Below_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale4_Below_Oracle:
  definition result.liquidable_base equals $681,869.74
  assertion result.regional_gross_tax = $3,528.67


#[test]
declaration scope Test_W7_IPC_04_Scale4_At_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale4_At_Oracle:
  definition result.liquidable_base equals $681,869.75
  assertion result.regional_gross_tax = $3,528.67


#[test]
declaration scope Test_W7_IPC_04_Scale4_Above_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale4_Above_Oracle:
  definition result.liquidable_base equals $681,869.76
  assertion result.regional_gross_tax = $3,528.67


#[test]
declaration scope Test_W7_IPC_04_Scale5_Below_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale5_Below_Oracle:
  definition result.liquidable_base equals $1,336,739.50
  assertion result.regional_gross_tax = $11,649.05


#[test]
declaration scope Test_W7_IPC_04_Scale5_At_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale5_At_Oracle:
  definition result.liquidable_base equals $1,336,739.51
  assertion result.regional_gross_tax = $11,649.06


#[test]
declaration scope Test_W7_IPC_04_Scale5_Above_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale5_Above_Oracle:
  definition result.liquidable_base equals $1,336,739.52
  assertion result.regional_gross_tax = $11,649.06


#[test]
declaration scope Test_W7_IPC_04_Scale6_Below_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale6_Below_Oracle:
  definition result.liquidable_base equals $2,727,478.99
  assertion result.regional_gross_tax = $36,543.30


#[test]
declaration scope Test_W7_IPC_04_Scale6_At_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale6_At_Oracle:
  definition result.liquidable_base equals $2,727,479.00
  assertion result.regional_gross_tax = $36,543.30


#[test]
declaration scope Test_W7_IPC_04_Scale6_Above_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale6_Above_Oracle:
  definition result.liquidable_base equals $2,727,479.01
  assertion result.regional_gross_tax = $36,543.30


#[test]
declaration scope Test_W7_IPC_04_Scale7_Below_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale7_Below_Oracle:
  definition result.liquidable_base equals $5,454,957.99
  assertion result.regional_gross_tax = $100,639.06


#[test]
declaration scope Test_W7_IPC_04_Scale7_At_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale7_At_Oracle:
  definition result.liquidable_base equals $5,454,958.00
  assertion result.regional_gross_tax = $100,639.06


#[test]
declaration scope Test_W7_IPC_04_Scale7_Above_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale7_Above_Oracle:
  definition result.liquidable_base equals $5,454,958.01
  assertion result.regional_gross_tax = $100,639.06


#[test]
declaration scope Test_W7_IPC_04_Scale8_Below_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale8_Below_Oracle:
  definition result.liquidable_base equals $10,909,915.98
  assertion result.regional_gross_tax = $258,832.84


#[test]
declaration scope Test_W7_IPC_04_Scale8_At_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale8_At_Oracle:
  definition result.liquidable_base equals $10,909,915.99
  assertion result.regional_gross_tax = $258,832.84


#[test]
declaration scope Test_W7_IPC_04_Scale8_Above_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_Scale8_Above_Oracle:
  definition result.liquidable_base equals $10,909,916.00
  assertion result.regional_gross_tax = $258,832.84


#[test]
declaration scope Test_W7_IPC_04_ScaleNegative_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_W7_IPC_04_ScaleNegative_Oracle:
  definition result.liquidable_base equals -$0.01
  assertion result.regional_gross_tax = $0.00


#[test]
declaration scope Test_W7_IPC_04_ReliefZeroInputs_Oracle:
  output result scope Ip_illes_balears.IpIllesBalearsRelief

scope Test_W7_IPC_04_ReliefZeroInputs_Oracle:
  definition result.net_gross_tax equals $100,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.cultural_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00


```
