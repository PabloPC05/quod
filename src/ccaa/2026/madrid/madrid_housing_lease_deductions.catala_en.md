> Module Madrid_housing_lease_deductions

# W2-M-07 — Deducción por arrendamiento de vivienda habitual y por gastos derivados del arrendamiento de viviendas (arts. 8 y 8 bis)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-07`; artículos: CCAA_MADRID 8, CCAA_MADRID 8 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope MadridPrimaryResidenceLeaseDeduction:
  # Art. 8: 30 % de las cantidades satisfechas, con un máximo de 1.237,20
  # euros, para menores de cuarenta años y solo si lo abonado supera el 20 %
  # de la base imponible (suma de la general y la del ahorro).
  input taxpayer_age content integer
  input rent_amounts_paid content money
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 18.1: límites de base imponible de la deducción del art. 8.
  input articles_6_7_8_income_limit_met content boolean
  input family_unit_income_limit_met content boolean
  internal rent_over_twenty_percent content boolean
  internal deduction_amount content decimal
  output primary_residence_lease_deduction content money

declaration scope MadridLeaseExpensesDeduction:
  # Art. 8 bis: 10 % de los gastos satisfechos, con un límite de 154,65 euros
  # anuales.
  input lease_expenses_amount content money
  internal deduction_amount content decimal
  output lease_expenses_deduction content money
```
