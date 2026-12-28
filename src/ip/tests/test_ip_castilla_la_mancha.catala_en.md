> Using Ip_castilla_la_mancha
> Using Ip_liquidable_base
> Using Fiscal_types
> Using Fiscal_math

# Tests (Coder) — W7-IPC-07 — Ip_castilla_la_mancha

```catala

#[test]
declaration scope Test_Ip_castilla_la_mancha_StatutoryMinimum:
  output result scope Ip_castilla_la_mancha.IpCastillaLaManchaParameters
  output applied_minimum scope Ip_liquidable_base.IpExemptMinimum

scope Test_Ip_castilla_la_mancha_StatutoryMinimum:
  definition applied_minimum.regional_minimum_approved equals result.regional_minimum_approved
  definition applied_minimum.regional_minimum_amount equals result.regional_minimum_amount
  definition applied_minimum.taxes_under_real_obligation equals false
  assertion result.regional_minimum_approved = false
  assertion result.regional_minimum_amount = $0.00
  assertion applied_minimum.statutory_minimum_applied = true
  assertion applied_minimum.exempt_minimum = $700,000.00

#[test]
declaration scope Test_Ip_castilla_la_mancha_Boundary_0:
  output result scope Ip_castilla_la_mancha.IpCastillaLaManchaStateRelief

scope Test_Ip_castilla_la_mancha_Boundary_0:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_Ip_castilla_la_mancha_Boundary_1:
  output result scope Ip_castilla_la_mancha.IpCastillaLaManchaStateRelief

scope Test_Ip_castilla_la_mancha_Boundary_1:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_Ip_castilla_la_mancha_Boundary_2:
  output result scope Ip_castilla_la_mancha.IpCastillaLaManchaStateRelief

scope Test_Ip_castilla_la_mancha_Boundary_2:
  definition result.net_gross_tax equals $699,999.99
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_Ip_castilla_la_mancha_Boundary_3:
  output result scope Ip_castilla_la_mancha.IpCastillaLaManchaStateRelief

scope Test_Ip_castilla_la_mancha_Boundary_3:
  definition result.net_gross_tax equals $700,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_Ip_castilla_la_mancha_Boundary_4:
  output result scope Ip_castilla_la_mancha.IpCastillaLaManchaStateRelief

scope Test_Ip_castilla_la_mancha_Boundary_4:
  definition result.net_gross_tax equals $700,000.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  assertion result.deductions_and_bonuses_amount = $0.00
#[test]
declaration scope Test_Ip_castilla_la_mancha_NegativeMoney:
  output result scope Ip_castilla_la_mancha.IpCastillaLaManchaStateRelief

scope Test_Ip_castilla_la_mancha_NegativeMoney:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

```
