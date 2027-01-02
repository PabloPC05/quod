> Using Ip_asturias
> Using Ip_liquidable_base
> Using Fiscal_types
> Using Fiscal_math

# Tests (Coder) — W7-IPC-03 — Ip_asturias

```catala

#[test]
declaration scope Test_Ip_asturias_StatutoryMinimum:
  output result scope Ip_asturias.IpAsturiasParameters
  output applied_minimum scope Ip_liquidable_base.IpExemptMinimum

scope Test_Ip_asturias_StatutoryMinimum:
  definition applied_minimum.regional_minimum_approved equals result.regional_minimum_approved
  definition applied_minimum.regional_minimum_amount equals result.regional_minimum_amount
  definition applied_minimum.taxes_under_real_obligation equals false
  assertion result.regional_minimum_approved = false
  assertion result.regional_minimum_amount = $0.00
  assertion applied_minimum.statutory_minimum_applied = true
  assertion applied_minimum.exempt_minimum = $700,000.00

#[test]
declaration scope Test_Ip_asturias_Boundary_0:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_0:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Ip_asturias_Boundary_1:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_1:
  definition result.liquidable_base equals $0.01
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Ip_asturias_Boundary_2:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_2:
  definition result.liquidable_base equals $167,129.44
  assertion result.regional_gross_tax = $367.68

#[test]
declaration scope Test_Ip_asturias_Boundary_3:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_3:
  definition result.liquidable_base equals $167,129.45
  assertion result.regional_gross_tax = $367.68

#[test]
declaration scope Test_Ip_asturias_Boundary_4:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_4:
  definition result.liquidable_base equals $167,129.46
  assertion result.regional_gross_tax = $367.68

#[test]
declaration scope Test_Ip_asturias_Boundary_5:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_5:
  definition result.liquidable_base equals $334,252.87
  assertion result.regional_gross_tax = $919.19

#[test]
declaration scope Test_Ip_asturias_Boundary_6:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_6:
  definition result.liquidable_base equals $334,252.88
  assertion result.regional_gross_tax = $919.19

#[test]
declaration scope Test_Ip_asturias_Boundary_7:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_7:
  definition result.liquidable_base equals $334,252.89
  assertion result.regional_gross_tax = $919.19

#[test]
declaration scope Test_Ip_asturias_Boundary_8:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_8:
  definition result.liquidable_base equals $668,499.74
  assertion result.regional_gross_tax = $2,790.97

#[test]
declaration scope Test_Ip_asturias_Boundary_9:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_9:
  definition result.liquidable_base equals $668,499.75
  assertion result.regional_gross_tax = $2,790.97

#[test]
declaration scope Test_Ip_asturias_Boundary_10:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_10:
  definition result.liquidable_base equals $668,499.76
  assertion result.regional_gross_tax = $2,790.97

#[test]
declaration scope Test_Ip_asturias_Boundary_11:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_11:
  definition result.liquidable_base equals $699,999.99
  assertion result.regional_gross_tax = $3,112.27

#[test]
declaration scope Test_Ip_asturias_Boundary_12:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_12:
  definition result.liquidable_base equals $700,000.00
  assertion result.regional_gross_tax = $3,112.27

#[test]
declaration scope Test_Ip_asturias_Boundary_13:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_13:
  definition result.liquidable_base equals $700,000.01
  assertion result.regional_gross_tax = $3,112.27

#[test]
declaration scope Test_Ip_asturias_Boundary_14:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_14:
  definition result.liquidable_base equals $1,336,999.50
  assertion result.regional_gross_tax = $9,609.67

#[test]
declaration scope Test_Ip_asturias_Boundary_15:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_15:
  definition result.liquidable_base equals $1,336,999.51
  assertion result.regional_gross_tax = $9,609.67

#[test]
declaration scope Test_Ip_asturias_Boundary_16:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_16:
  definition result.liquidable_base equals $1,336,999.52
  assertion result.regional_gross_tax = $9,609.67

#[test]
declaration scope Test_Ip_asturias_Boundary_17:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_17:
  definition result.liquidable_base equals $2,673,999.00
  assertion result.regional_gross_tax = $29,397.26

#[test]
declaration scope Test_Ip_asturias_Boundary_18:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_18:
  definition result.liquidable_base equals $2,673,999.01
  assertion result.regional_gross_tax = $29,397.26

#[test]
declaration scope Test_Ip_asturias_Boundary_19:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_19:
  definition result.liquidable_base equals $2,673,999.02
  assertion result.regional_gross_tax = $29,397.26

#[test]
declaration scope Test_Ip_asturias_Boundary_20:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_20:
  definition result.liquidable_base equals $5,347,998.02
  assertion result.regional_gross_tax = $82,075.04

#[test]
declaration scope Test_Ip_asturias_Boundary_21:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_21:
  definition result.liquidable_base equals $5,347,998.03
  assertion result.regional_gross_tax = $82,075.05

#[test]
declaration scope Test_Ip_asturias_Boundary_22:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_22:
  definition result.liquidable_base equals $5,347,998.04
  assertion result.regional_gross_tax = $82,075.05

#[test]
declaration scope Test_Ip_asturias_Boundary_23:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_23:
  definition result.liquidable_base equals $10,695,996.05
  assertion result.regional_gross_tax = $214,705.40

#[test]
declaration scope Test_Ip_asturias_Boundary_24:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_24:
  definition result.liquidable_base equals $10,695,996.06
  assertion result.regional_gross_tax = $214,705.40

#[test]
declaration scope Test_Ip_asturias_Boundary_25:
  output result scope Ip_asturias.IpAsturiasRegionalGrossTax

scope Test_Ip_asturias_Boundary_25:
  definition result.liquidable_base equals $10,695,996.07
  assertion result.regional_gross_tax = $214,705.40
#[test]
declaration scope Test_Ip_asturias_ZeroDivisor:
  output result scope Ip_asturias.IpAsturiasRelief

scope Test_Ip_asturias_ZeroDivisor:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $100.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_asturias_NegativeMoney:
  output result scope Ip_asturias.IpAsturiasRelief

scope Test_Ip_asturias_NegativeMoney:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals -$0.01
  definition result.ceuta_melilla_bonus equals -$0.01
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_asturias_ProportionalBonus:
  output result scope Ip_asturias.IpAsturiasRelief

scope Test_Ip_asturias_ProportionalBonus:
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $200.00
  definition result.protected_assets_value equals $100.00
  assertion result.regional_bonus_amount = $495.00

```

# Regresión precedencia `of` (bonificación autonómica IP Asturias): el `Money.min` que calcula
# la cuota disponible tras las deducciones estatales debe tomar como segundo argumento la SUMA
# (deducción por imposición internacional + bonificación Ceuta/Melilla). Con el agrupamiento
# anterior, `Money.min of A, B + C` se leía como `(Money.min of A, B) + C` y el bonus podía
# salir negativo cuando las deducciones estatales superaban la cuota.

```catala
#[test]
declaration scope Test_Ip_asturias_StateDeductions_Exceed_Tax:
  output result scope Ip_asturias.IpAsturiasRelief
scope Test_Ip_asturias_StateDeductions_Exceed_Tax:
  # Cuota disponible = max(0, 1.000) − min(max(0, 1.000), 600 + 600) = 1.000 − 1.000 = 0.
  # Bonus = 0 × (100/200) × 99% = 0.
  # Con el agrupamiento anterior: min(1.000, 600) + 600 = 1.200 → base = −200 → bonus = −99.
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $600.00
  definition result.ceuta_melilla_bonus equals $600.00
  definition result.net_wealth equals $200.00
  definition result.protected_assets_value equals $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Ip_asturias_StateDeductions_Below_Tax:
  output result scope Ip_asturias.IpAsturiasRelief
scope Test_Ip_asturias_StateDeductions_Below_Tax:
  # Cuota disponible = 1.000 − min(1.000, 300 + 200) = 500. Bonus = 500 × 0,5 × 0,99 = 247,50.
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $300.00
  definition result.ceuta_melilla_bonus equals $200.00
  definition result.net_wealth equals $200.00
  definition result.protected_assets_value equals $100.00
  assertion result.regional_bonus_amount = $247.50
```
