> Module Navarre_movable_capital_net

# W2-NA-12 — Capital mobiliario: seguros, rentas y rendimiento neto (arts. 30, 31 y 32)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-12`; artículos: CCAA_NAVARRA 30, CCAA_NAVARRA 31, CCAA_NAVARRA 32). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3f79ea6541413ecaf77b37a7128c225183bd797a25d8ee1769c1ac4f73d2bcc5`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreMovableCapitalIncome:
  # Arts. 27 a 29: rendimientos que llegan ya calculados desde el bloque anterior.
  input movable_capital_income_gross content money
  # Art. 30.1: operaciones de capitalización y seguros de vida o invalidez.
  input annuity_amount content money
  input annuitant_age content integer
  input temporary_annuity content boolean
  input annuity_duration_years content decimal
  input premiums_paid content money
  input capital_received content money
  # Art. 30.3: otros rendimientos (propiedad intelectual, asistencia técnica, arrendamiento
  # de muebles, cesión de imagen).
  input other_mobiliary_income content money
  # Art. 31: supuestos que no son rendimientos del capital mobiliario.
  input business_deferred_payment_interest content money
  input acquired_mortis_causa content boolean
  # Art. 32.1.a): gastos de administración y depósito, con el límite del 3 % de los ingresos
  # íntegros no exentos.
  input administration_and_deposit_expenses content money
  input gross_income_from_securities content money
  input exempt_gross_income_from_securities content money
  # Art. 32.2: reducción del 30 %, con el tope de 300.000 euros.
  input irregular_mobiliary_income content money
  internal annuity_rate content decimal
  internal expense_cap content decimal
  internal irregular_reduction content decimal
  internal annuity_and_other_income content decimal
  output net_movable_capital_income content money
  output deductible_expenses content money
```
