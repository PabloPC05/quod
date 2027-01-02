> Using Ip_aragon
> Using Fiscal_types
> Using Fiscal_math

# Tests (Coder) — W7-IPC-02 — Ip_aragon

```catala

#[test]
declaration scope Test_Ip_aragon_Boundary_0:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_0:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_1:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_1:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_2:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_2:
  definition result.net_gross_tax equals $299,999.99
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_3:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_3:
  definition result.net_gross_tax equals $300,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_4:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_4:
  definition result.net_gross_tax equals $300,000.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_5:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_5:
  definition result.net_gross_tax equals $699,999.99
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_6:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_6:
  definition result.net_gross_tax equals $700,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_Boundary_7:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_Boundary_7:
  definition result.net_gross_tax equals $700,000.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00
#[test]
declaration scope Test_Ip_aragon_ZeroDivisor:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_ZeroDivisor:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $300,000.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_NegativeMoney:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_NegativeMoney:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals -$0.01
  definition result.ceuta_melilla_bonus equals -$0.01
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_aragon_ProportionalBonus:
  output result scope Ip_aragon.IpAragonRelief

scope Test_Ip_aragon_ProportionalBonus:
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $200.00
  definition result.protected_assets_value equals $100.00
  assertion result.regional_bonus_amount = $495.00

```

# Regresión precedencia `of` (art. 150-1 CCAA Aragón): el `Money.min` que calcula la cuota
# disponible tras las deducciones estatales debe tomar como segundo argumento la SUMA
# (deducción por imposición internacional + bonificación Ceuta/Melilla), no solo la deducción
# internacional. Con el agrupamiento anterior, `Money.min of A, B + C` se leía como
# `(Money.min of A, B) + C`: con deducciones estatales que superan la cuota, la base del
# bonus quedaba negativa y el bonus salía negativo.

```catala
#[test]
declaration scope Test_Ip_aragon_StateDeductions_Exceed_Tax:
  output result scope Ip_aragon.IpAragonRelief
scope Test_Ip_aragon_StateDeductions_Exceed_Tax:
  # Cuota disponible = max(0, 1.000) − min(max(0, 1.000), 600 + 600) = 1.000 − 1.000 = 0.
  # Bonus = 0 × (100/200) × 99% = 0.
  # Con el agrupamiento anterior: min(1.000, 600) + 600 = 1.200 → base = 1.000 − 1.200 = −200
  # → bonus = −200 × 0,5 × 0,99 = −99 (negativo, incorrecto).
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
declaration scope Test_Ip_aragon_StateDeductions_Below_Tax:
  output result scope Ip_aragon.IpAragonRelief
scope Test_Ip_aragon_StateDeductions_Below_Tax:
  # Cuota disponible = 1.000 − min(1.000, 300 + 200) = 1.000 − 500 = 500.
  # Bonus = 500 × (100/200) × 99% = 247,50.
  # Ambos agrupamientos dan lo mismo aquí (B + C < A).
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $300.00
  definition result.ceuta_melilla_bonus equals $200.00
  definition result.net_wealth equals $200.00
  definition result.protected_assets_value equals $100.00
  assertion result.regional_bonus_amount = $247.50
```
