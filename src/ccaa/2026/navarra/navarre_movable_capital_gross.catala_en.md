> Module Navarre_movable_capital_gross

# W2-NA-11 — Capital mobiliario: rendimientos íntegros (arts. 27, 28 y 29)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-11`; artículos: CCAA_NAVARRA 27, CCAA_NAVARRA 28, CCAA_NAVARRA 29). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a00ed6c6a303846d8659d2711a9b099b3da20b478566500c819ae89f95ebc571`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreMovableCapitalGross:
  # Art. 27 y 28: participación en fondos propios, con la prima de emisión de los valores no
  # admitidos a negociación.
  input dividends_received content money
  input share_premium_distribution content money
  input acquisition_value_of_shares content money
  input equity_value_last_closed_year content money
  input holding_years content integer
  input group_participation_percentage content decimal
  # Art. 29: cesión a terceros de capitales propios.
  input interest_income content money
  input transfer_value_of_financial_assets content money
  input acquisition_value_of_financial_assets content money
  input accessory_expenses content money
  input homogeneous_assets_acquired_within_two_months content boolean
  internal premium_adjustment content decimal
  output movable_capital_income_gross content money
  output adjusted_acquisition_value content money
  output deferred_negative_income content money
```
