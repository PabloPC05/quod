> Module Navarre_employment_net

# W2-NA-08 — Rendimiento neto del trabajo: reducciones y gastos deducibles (arts. 17 y 18)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-08`; artículos: CCAA_NAVARRA 17, CCAA_NAVARRA 18). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `40340ceb22bda5c6a855ddf5241f1f7e38cae77c5e77bcd35549cd50ddbcc5c5`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreEmploymentNet:
  # Art. 17.1: rendimiento neto = íntegro menos gastos deducibles.
  input employment_income_gross content money
  input social_security_contributions content money
  input professional_body_fees content money
  # Art. 18.1.c): gastos de defensa jurídica, con el límite de 300 euros anuales.
  input legal_defence_expenses content money
  # Art. 17.2: reducción del 30 % por irregularidad, con el tope de 300.000 euros.
  input irregular_employment_income content money
  input generation_period_years content decimal
  internal deductible_expenses content decimal
  internal irregular_reduction content decimal
  output deductible_employment_expenses content money
  output employment_income_reduction content money
  output net_employment_income content money
```
