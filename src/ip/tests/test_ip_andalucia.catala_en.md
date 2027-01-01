> Using Ip_andalucia
> Using Ip_liquidable_base
> Using Fiscal_types
> Using Fiscal_math

# Tests (Coder) — W7-IPC-01 — Ip_andalucia

```catala

#[test]
declaration scope Test_Ip_andalucia_Boundary_0:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_0:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_Boundary_1:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_1:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_Boundary_2:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_2:
  definition result.net_gross_tax equals $699,999.99
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_Boundary_3:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_3:
  definition result.net_gross_tax equals $700,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_Boundary_4:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_4:
  definition result.net_gross_tax equals $700,000.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_Boundary_5:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_5:
  definition result.net_gross_tax equals $1,249,999.99
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_Boundary_6:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_6:
  definition result.net_gross_tax equals $1,250,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_Boundary_7:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_7:
  definition result.net_gross_tax equals $1,250,000.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_Boundary_8:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_8:
  definition result.net_gross_tax equals $1,499,999.99
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_Boundary_9:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_9:
  definition result.net_gross_tax equals $1,500,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_Boundary_10:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_Boundary_10:
  definition result.net_gross_tax equals $1,500,000.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00
#[test]
declaration scope Test_Ip_andalucia_NegativeMoney:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_NegativeMoney:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00

#[test]
declaration scope Test_Ip_andalucia_MinimumNoDisability:
  output result scope Ip_andalucia.IpAndaluciaParameters
  output applied_minimum scope Ip_liquidable_base.IpExemptMinimum

scope Test_Ip_andalucia_MinimumNoDisability:
  definition result.disability_level equals None
  definition applied_minimum.regional_minimum_approved equals result.regional_minimum_approved
  definition applied_minimum.regional_minimum_amount equals result.regional_minimum_amount
  definition applied_minimum.taxes_under_real_obligation equals false
  assertion result.regional_minimum_approved = false
  assertion result.regional_minimum_amount = $0.00
  assertion applied_minimum.statutory_minimum_applied = true
  assertion applied_minimum.exempt_minimum = $700,000.00

#[test]
declaration scope Test_Ip_andalucia_MinimumDisability33:
  output result scope Ip_andalucia.IpAndaluciaParameters

scope Test_Ip_andalucia_MinimumDisability33:
  definition result.disability_level equals Between33And65
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $1,250,000.00

#[test]
declaration scope Test_Ip_andalucia_MinimumDisability65:
  output result scope Ip_andalucia.IpAndaluciaParameters

scope Test_Ip_andalucia_MinimumDisability65:
  definition result.disability_level equals AtLeast65
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $1,500,000.00

#[test]
declaration scope Test_Ip_andalucia_RequestedDifference:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_Ip_andalucia_RequestedDifference:
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $100.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $600.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $400.00
  assertion result.deductions_and_bonuses_amount = $500.00

```

# Regresión precedencia `of` (bonificación por diferencia ITSGF, IP Andalucía): tres puntos de
# ambigüedad en `regional_bonus_amount`:
# 1. El `Money.min` interior debe tomar como segundo argumento la SUMA (deducción internacional
#    + bonificación Ceuta/Melilla), no solo la deducción internacional.
# 2. El `Money.max of $0` exterior (primer argumento del `Money.min`) debe aplicar el suelo a la
#    DIFERENCIA (cuota − deducciones estatales), no solo a la cuota.
# 3. El `Money.max of $0` del segundo argumento debe aplicar el suelo a la DIFERENCIA
#    (cuota − ITSGF), no solo a la cuota.
# Con los agrupamientos anteriores, las deducciones estatales que superaban la cuota producían
# una base negativa y un bonus negativo.

```catala
#[test]
declaration scope Test_Ip_andalucia_StateDeductions_Exceed_Tax_Difference:
  output result scope Ip_andalucia.IpAndaluciaRelief
scope Test_Ip_andalucia_StateDeductions_Exceed_Tax_Difference:
  # Cuota disponible tras deducciones estatales = max(0, 1.000 − min(1.000, 600 + 600)) = max(0, 0) = 0.
  # Diferencia con ITSGF = max(0, 1.000 − 0) = 1.000.
  # Bonus = min(0, 1.000) = 0.
  # Con los agrupamientos anteriores: min(1.000, 600) + 600 = 1.200 → max(0, 1.000) − 1.200 = −200
  # → min(−200, max(0, 1.000) − max(0, 0)) = min(−200, 1.000) = −200 (negativo, incorrecto).
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $600.00
  definition result.ceuta_melilla_bonus equals $600.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Ip_andalucia_ITSGF_Exceeds_Tax:
  output result scope Ip_andalucia.IpAndaluciaRelief
scope Test_Ip_andalucia_ITSGF_Exceeds_Tax:
  # La cuota ITSGF (1.500) supera la cuota del impuesto (1.000): la diferencia es negativa
  # y el suelo $0 la acota a 0. Bonus = min(disponible, 0) = 0.
  # Sin deducciones estatales: disponible = max(0, 1.000 − min(1.000, 0 + 0)) = 1.000.
  # Con el agrupamiento anterior en el segundo argumento: max(0, 1.000) − max(0, 1.500) = −500
  # → min(1.000, −500) = −500 (negativo, incorrecto).
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $1,500.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $0.00
```

```catala
#[test]
declaration scope Test_Ip_andalucia_Difference_Positive:
  output result scope Ip_andalucia.IpAndaluciaRelief
scope Test_Ip_andalucia_Difference_Positive:
  # Disponible = max(0, 1.000 − min(1.000, 100 + 0)) = max(0, 900) = 900.
  # Diferencia ITSGF = max(0, 1.000 − 600) = 400.
  # Bonus = min(900, 400) = 400. (Coincide con el test existente RequestedDifference.)
  definition result.net_gross_tax equals $1,000.00
  definition result.foreign_tax_deduction equals $100.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $600.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $400.00
  assertion result.deductions_and_bonuses_amount = $500.00
```
