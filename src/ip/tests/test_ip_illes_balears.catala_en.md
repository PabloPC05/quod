> Using Ip_illes_balears
> Using Fiscal_types
> Using Fiscal_math

# Tests (Coder) — W7-IPC-04 — Ip_illes_balears

```catala

#[test]
declaration scope Test_Ip_illes_balears_Boundary_0:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_0:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Ip_illes_balears_Boundary_1:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_1:
  definition result.liquidable_base equals $0.01
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Ip_illes_balears_Boundary_2:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_2:
  definition result.liquidable_base equals $170,472.03
  assertion result.regional_gross_tax = $477.32

#[test]
declaration scope Test_Ip_illes_balears_Boundary_3:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_3:
  definition result.liquidable_base equals $170,472.04
  assertion result.regional_gross_tax = $477.32

#[test]
declaration scope Test_Ip_illes_balears_Boundary_4:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_4:
  definition result.liquidable_base equals $170,472.05
  assertion result.regional_gross_tax = $477.32

#[test]
declaration scope Test_Ip_illes_balears_Boundary_5:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_5:
  definition result.liquidable_base equals $340,937.03
  assertion result.regional_gross_tax = $1,176.23

#[test]
declaration scope Test_Ip_illes_balears_Boundary_6:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_6:
  definition result.liquidable_base equals $340,937.04
  assertion result.regional_gross_tax = $1,176.23

#[test]
declaration scope Test_Ip_illes_balears_Boundary_7:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_7:
  definition result.liquidable_base equals $340,937.05
  assertion result.regional_gross_tax = $1,176.23

#[test]
declaration scope Test_Ip_illes_balears_Boundary_8:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_8:
  definition result.liquidable_base equals $681,869.74
  assertion result.regional_gross_tax = $3,528.67

#[test]
declaration scope Test_Ip_illes_balears_Boundary_9:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_9:
  definition result.liquidable_base equals $681,869.75
  assertion result.regional_gross_tax = $3,528.67

#[test]
declaration scope Test_Ip_illes_balears_Boundary_10:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_10:
  definition result.liquidable_base equals $681,869.76
  assertion result.regional_gross_tax = $3,528.67

#[test]
declaration scope Test_Ip_illes_balears_Boundary_11:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_11:
  definition result.liquidable_base equals $1,336,739.50
  assertion result.regional_gross_tax = $11,649.05

#[test]
declaration scope Test_Ip_illes_balears_Boundary_12:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_12:
  definition result.liquidable_base equals $1,336,739.51
  assertion result.regional_gross_tax = $11,649.06

#[test]
declaration scope Test_Ip_illes_balears_Boundary_13:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_13:
  definition result.liquidable_base equals $1,336,739.52
  assertion result.regional_gross_tax = $11,649.06

#[test]
declaration scope Test_Ip_illes_balears_Boundary_14:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_14:
  definition result.liquidable_base equals $2,727,478.99
  assertion result.regional_gross_tax = $36,543.30

#[test]
declaration scope Test_Ip_illes_balears_Boundary_15:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_15:
  definition result.liquidable_base equals $2,727,479.00
  assertion result.regional_gross_tax = $36,543.30

#[test]
declaration scope Test_Ip_illes_balears_Boundary_16:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_16:
  definition result.liquidable_base equals $2,727,479.01
  assertion result.regional_gross_tax = $36,543.30

#[test]
declaration scope Test_Ip_illes_balears_Boundary_17:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_17:
  definition result.liquidable_base equals $2,999,999.99
  assertion result.regional_gross_tax = $42,947.54

#[test]
declaration scope Test_Ip_illes_balears_Boundary_18:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_18:
  definition result.liquidable_base equals $3,000,000.00
  assertion result.regional_gross_tax = $42,947.54

#[test]
declaration scope Test_Ip_illes_balears_Boundary_19:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_19:
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_gross_tax = $42,947.54

#[test]
declaration scope Test_Ip_illes_balears_Boundary_20:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_20:
  definition result.liquidable_base equals $5,454,957.99
  assertion result.regional_gross_tax = $100,639.06

#[test]
declaration scope Test_Ip_illes_balears_Boundary_21:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_21:
  definition result.liquidable_base equals $5,454,958.00
  assertion result.regional_gross_tax = $100,639.06

#[test]
declaration scope Test_Ip_illes_balears_Boundary_22:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_22:
  definition result.liquidable_base equals $5,454,958.01
  assertion result.regional_gross_tax = $100,639.06

#[test]
declaration scope Test_Ip_illes_balears_Boundary_23:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_23:
  definition result.liquidable_base equals $10,909,915.98
  assertion result.regional_gross_tax = $258,832.84

#[test]
declaration scope Test_Ip_illes_balears_Boundary_24:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_24:
  definition result.liquidable_base equals $10,909,915.99
  assertion result.regional_gross_tax = $258,832.84

#[test]
declaration scope Test_Ip_illes_balears_Boundary_25:
  output result scope Ip_illes_balears.IpIllesBalearsRegionalGrossTax

scope Test_Ip_illes_balears_Boundary_25:
  definition result.liquidable_base equals $10,909,916.00
  assertion result.regional_gross_tax = $258,832.84
#[test]
declaration scope Test_Ip_illes_balears_ZeroDivisor:
  output result scope Ip_illes_balears.IpIllesBalearsRelief

scope Test_Ip_illes_balears_ZeroDivisor:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.cultural_assets_value equals $100.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_illes_balears_NegativeMoney:
  output result scope Ip_illes_balears.IpIllesBalearsRelief

scope Test_Ip_illes_balears_NegativeMoney:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals -$0.01
  definition result.ceuta_melilla_bonus equals -$0.01
  definition result.net_wealth equals $0.00
  definition result.cultural_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_illes_balears_ProportionalBonus:
  output result scope Ip_illes_balears.IpIllesBalearsRelief

scope Test_Ip_illes_balears_ProportionalBonus:
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $200.00
  definition result.cultural_assets_value equals $100.00
  assertion result.regional_bonus_amount = $450.00

```

# Regresión precedencia `of` (bonificación autonómica IP Illes Balears): el `Money.min` que
# calcula la cuota disponible tras las deducciones estatales debe tomar como segundo argumento
# la SUMA (deducción por imposición internacional + bonificación Ceuta/Melilla). Con el
# agrupamiento anterior, `Money.min of A, B + C` se leía como `(Money.min of A, B) + C` y el
# bonus podía salir negativo cuando las deducciones estatales superaban la cuota.

```catala
#[test]
declaration scope Test_Ip_illes_balears_StateDeductions_Exceed_Tax:
  output result scope Ip_illes_balears.IpIllesBalearsRelief
scope Test_Ip_illes_balears_StateDeductions_Exceed_Tax:
  # Cuota disponible = max(0, 1.000) − min(max(0, 1.000), 600 + 600) = 1.000 − 1.000 = 0.
  # Bonus = 0 × (100/200) × 90% = 0.
  # Con el agrupamiento anterior: min(1.000, 600) + 600 = 1.200 → base = −200 → bonus = −90.
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $600.00
  definition result.ceuta_melilla_bonus equals $600.00
  definition result.net_wealth equals $200.00
  definition result.cultural_assets_value equals $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Ip_illes_balears_StateDeductions_Below_Tax:
  output result scope Ip_illes_balears.IpIllesBalearsRelief
scope Test_Ip_illes_balears_StateDeductions_Below_Tax:
  # Cuota disponible = 1.000 − min(1.000, 300 + 200) = 500. Bonus = 500 × 0,5 × 0,90 = 225,00.
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $300.00
  definition result.ceuta_melilla_bonus equals $200.00
  definition result.net_wealth equals $200.00
  definition result.cultural_assets_value equals $100.00
  assertion result.regional_bonus_amount = $225.00
```
