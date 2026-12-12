> Module Bizkaia_income_integration
> Using Fiscal_types

# W2-BI-12 — Integración y compensación de rentas en las bases imponible general y del ahorro (arts. 64, 65 y 66)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-12`; artículos: Bizkaia 64, Bizkaia 65, Bizkaia 66). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `35826f4f37de9ba618f568a17801f74453fa1bd415983d21cfd629152b0289d3`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaIncomeIntegration:
  # Art. 65.a) y b): rendimientos distintos de los de actividades económicas, actividades
  # económicas y ganancias y pérdidas patrimoniales no del ahorro (art. 63).
  input net_employment_income content money
  input net_business_income content money
  input net_real_estate_income content money
  input net_movable_capital_income content money
  input capital_gain_or_loss content money
  # Art. 62: imputaciones de renta de los arts. 51 y 52 y del capítulo III del título VI de la
  # Norma Foral del Impuesto sobre Sociedades.
  input imputed_income content money
  # Art. 66.1.a) y b): rentas del ahorro del art. 63 a), b) y c) ya compensadas en su letra.
  input savings_income_balance content money
  input savings_capital_gain_or_loss_balance content money
  # Arts. 65.b), 66.1 y 68: saldos negativos de ejercicios anteriores pendientes de compensar.
  input prior_years_business_income_loss content money
  input prior_years_savings_income_loss content money
  input prior_years_savings_capital_loss content money
  internal general_income_balance content money
  internal business_income_balance content money
  internal general_capital_balance content money
  output general_tax_base content money
  output savings_tax_base content money
```
