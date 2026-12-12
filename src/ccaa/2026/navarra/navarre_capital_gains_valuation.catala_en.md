> Module Navarre_capital_gains_valuation

# W2-NA-18 — Valores de adquisición y transmisión, y título lucrativo (arts. 41 y 42)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-18`; artículos: CCAA_NAVARRA 41, CCAA_NAVARRA 42). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d695f1a30a8b04fd9791a7bf87285b4e733ce426aeb13aedf818c7fcec818ce7`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreCapitalGainsValuation:
  # Art. 41.1: valor de adquisición = importe real + inversiones y mejoras + gastos y
  # tributos inherentes - amortizaciones.
  input real_acquisition_price content money
  input improvements_cost content money
  input acquisition_expenses_and_taxes content money
  input accumulated_depreciation content money
  # Art. 41.2: valor de transmisión = importe real - gastos y tributos del transmitente.
  input real_transmission_price content money
  input transmission_expenses_and_taxes content money
  input normal_market_value content money
  # Art. 42: adquisición o transmisión a título lucrativo, con el valor del Impuesto sobre
  # Sucesiones y Donaciones y la subrogación en pactos sucesorios.
  input is_lucrative_acquisition content boolean
  input inheritance_tax_assessed_value content money
  input pacto_sucesorio_with_present_effects content boolean
  input years_since_pact_or_death content integer
  internal acquisition_amount content decimal
  internal transmission_amount content decimal
  output acquisition_value content money
  output transmission_value content money
```
