> Module Navarre_pension_deductions

# W2-NA-40 — Deducciones por pensiones de viudedad y de jubilación contributivas (art. 68)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-40`; artículos: CCAA_NAVARRA 68). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f997543a892cfae725feb781123ed19d0b04ad6249b6d9418c8d91d04c38fd87`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarrePensionDeductions:
  # Art. 68.A).1 y 2 y B).1 y 2: diferencia negativa entre la pensión y 15.400 euros.
  input widowhood_pension_annual_amount content money
  input retirement_pension_annual_amount content money
  input minimum_annual_pension_amount content money
  input gender_gap_and_maternity_complements content money
  input has_right_to_minimum_complements content boolean
  # Art. 68.A).1.2.º y B).1.2.º: concurrencia de pensiones.
  input concurrent_pensions_amount content money
  # Art. 68.C).1: límite de rentas de 21.619,59 euros, y de 30.800 euros en la unidad familiar.
  input other_income_excluding_pensions content money
  input family_unit_limit_applies content boolean
  input obliged_to_file_wealth_tax content boolean
  # Art. 68.C).2: prorrateo por los días con derecho al cobro.
  input days_entitled_to_pension content integer
  input days_in_tax_period content integer
  # Art. 68.C).3: incompatibilidad con la renta garantizada y el ingreso mínimo vital.
  input social_guaranteed_income_days content integer
  input advance_payment_received content boolean
  internal income_limit_amount content decimal
  internal annual_pension_amount content decimal
  internal deduction_amount content decimal
  output pension_deduction content money
  output income_limit content money
```
