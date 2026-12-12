> Module Bizkaia_capital_gains
> Using Fiscal_types

# W2-BI-09 — Ganancias y pérdidas patrimoniales: norma general y transmisiones onerosas y lucrativas (arts. 44, 45 y 46)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-09`; artículos: Bizkaia 44, Bizkaia 45, Bizkaia 46). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `994dcaf9f14b1a0f75c7b7d22d374fed86fa95ce3c78fb665263e0c24f1c0de2`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaCapitalGainOrLoss:
  # Art. 44.1.a) y art. 45: importe real de adquisición y de transmisión, gastos y tributos
  # inherentes (excluidos los intereses) y amortizaciones, computando la amortización mínima.
  input real_acquisition_amount content money
  input acquisition_expenses_and_taxes content money
  input improvements_and_investments content money
  input accumulated_depreciation content money
  input real_transmission_amount content money
  input transmission_expenses_and_taxes content money
  input normal_market_value content money
  # Art. 45.2: coeficientes de actualización aprobados reglamentariamente, por año.
  input updating_coefficient_for_acquisition content decimal
  input updating_coefficient_for_depreciation content decimal
  # Art. 46: los valores de las transmisiones lucrativas son los del Impuesto sobre Sucesiones
  # y Donaciones, que el llamador aporta ya calculados.
  input lucrative_acquisition_value content money
  output acquisition_value content money
  output transmission_value content money
  output capital_gain_or_loss content money
```
