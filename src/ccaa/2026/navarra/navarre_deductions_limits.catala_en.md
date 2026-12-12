> Module Navarre_deductions_limits

# W2-NA-37 — Límites comunes de las deducciones (art. 64)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-37`; artículos: CCAA_NAVARRA 64). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f13f7bfed5e2faabe2f68a080d2d7a8ed7c0cbe5a7860351dc3e7bd8fdf05ed1`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreDeductionBasesCap:
  # Art. 64.1: la suma de las bases de las deducciones de los apartados 4, 6, 8, 12, 13 y 14 del
  # art. 62 no puede exceder del 25 por 100 de la base liquidable del sujeto pasivo.
  input taxable_base content money
  input donation_basis content money
  input union_dues_basis content money
  input political_party_basis content money
  input renewable_energy_basis content money
  input electric_vehicle_basis content money
  input charging_point_basis content money
  internal global_cap content decimal
  internal applied_share content decimal
  output deduction_bases_cap content money
  output applied_share_of_deduction_bases content decimal

declaration scope NavarreDeductionsAgainstGrossTax:
  # Art. 61 y 64.3: cada deducción se aplica una sola vez sobre la cuota íntegra.
  input housing_lease_deduction content money
  input work_deduction content money
  input business_activity_deduction content money
  input union_dues_deduction content money
  input political_party_deduction content money
  input personal_minimum_deduction content money
  input family_minimum_deduction content money
  input care_deduction content money
  input employee_shareholding_deduction content money
  input renewable_energy_deduction content money
  input electric_vehicle_deduction content money
  input charging_point_deduction content money
  input energy_efficiency_deduction content money
  input primary_residence_investment_deduction content money
  input assisted_relative_deduction content money
  internal total_amount content decimal
  output total_deductions content money
```
