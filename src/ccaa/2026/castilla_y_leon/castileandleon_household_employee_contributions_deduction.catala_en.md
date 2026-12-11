> Module CastileAndLeon_household_employee_contributions_deduction
> Using Fiscal_types

# W2-CL-07 — Deducción por cuotas a la Seguridad Social de empleados del hogar

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-07`; artículos: Castilla y León 5.2). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `9bd31713f5e3ea7d41ddfd4b6ba68dbbe5544df9dba9708cca4ce8d0116d3774`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonHouseholdEmployeeContributionsDeduction:
  # Art. 5.2: 15 % de las cuotas a la Seguridad Social de un trabajador incluido en el
  # Sistema Especial de Empleados de Hogar del Régimen General, con el límite máximo de 300
  # euros, para los contribuyentes que a la fecha de devengo tengan un hijo menor de cuatro
  # años al que sea de aplicación el mínimo por descendiente.
  input household_employee_social_security_contributions content money
  input child_under_four_at_accrual_date content boolean
  # Art. 10.3.c): no hay derecho si se optó por las ayudas análogas de la Junta y se
  # concedieron.
  input analogous_public_aid_received content boolean
  # Art. 10.1: límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 10.3.a) y Manual de Renta 2025: prorrateo de las cantidades satisfechas entre los
  # contribuyentes con derecho, respetando el límite máximo.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal sharing_share content decimal
  internal prorated_contributions content decimal
  internal maximum_deduction content money
  output household_employee_contributions_deduction content money
```
