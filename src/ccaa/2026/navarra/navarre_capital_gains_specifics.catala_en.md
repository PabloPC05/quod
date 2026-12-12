> Module Navarre_capital_gains_specifics

# W2-NA-19 — Normas específicas de cuantificación de las variaciones patrimoniales (art. 43)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-19`; artículos: CCAA_NAVARRA 43). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d8e2a311347ed8a6601b3edd8a5d9de9a8b9ed7098e7b884228d003d6252ac65`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreCapitalGainsSpecificRules:
  # Art. 43.1.b): valores no admitidos a negociación, con el mínimo del patrimonio neto o de
  # la capitalización al 20 % del promedio de los resultados de los tres últimos ejercicios.
  input instrument_is_listed content boolean
  input quoted_price_at_transmission content money
  input agreed_price content money
  input net_equity_value content money
  input average_profits_last_three_years content money
  # Art. 43.1.c): instituciones de inversión colectiva.
  input liquidation_value content money
  # Art. 43.1.d): aportaciones no dinerarias.
  input nominal_value_received content money
  input share_premium_received content money
  input market_value_contributed_asset content money
  # Art. 43.1.i) y 43.1.l): indemnizaciones por siniestro y derechos reales de goce.
  input insurance_compensation content money
  input acquisition_value_of_damaged_asset content money
  input real_right_acquisition_value content money
  input years_of_real_right content integer
  internal capitalization_minimum content decimal
  internal specific_transmission_amount content decimal
  output specific_transmission_value content money
  output specific_capital_gain content money
```
