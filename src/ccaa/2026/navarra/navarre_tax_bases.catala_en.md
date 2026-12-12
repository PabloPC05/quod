> Module Navarre_tax_bases

# W2-NA-05 — Base imponible, parte general y parte especial del ahorro (arts. 12, 53 y 54)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-05`; artículos: CCAA_NAVARRA 12, CCAA_NAVARRA 53, CCAA_NAVARRA 54). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a632bce8471e00afdcd39d9c2d945f2ba7fe65fc98df7f111635427486e8c4e0`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreGeneralTaxBase:
  # Art. 12: la base imponible es el importe de la renta del período y se divide en parte
  # general (art. 53) y parte especial del ahorro (art. 54).
  input net_employment_income content money
  input net_real_estate_income content money
  input net_movable_capital_income content money
  input net_business_income content money
  input capital_gain_or_loss_balance content money
  input attributed_and_imputed_income content money
  # Art. 53.1.b), párrafo 4.º: el saldo negativo se compensa hasta el 25 % del saldo positivo.
  input prior_years_negative_capital_balance content money
  internal income_balance content decimal
  internal compensation_coefficient content decimal
  output general_tax_base content money
  output pending_negative_capital_balance content money

declaration scope NavarreSavingsTaxBase:
  # Art. 54.1: rendimientos del capital mobiliario del ahorro (arts. 28, 29 y 30.1, 30.2 y
  # 30.3.e) y ganancias derivadas de transmisiones.
  input savings_mobiliary_income content money
  input savings_capital_variation content money
  input prior_years_negative_savings_balance content money
  internal savings_balance content decimal
  internal savings_compensation_coefficient content decimal
  output savings_tax_base content money
  output pending_negative_savings_balance content money
```
