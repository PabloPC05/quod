> Module Navarre_in_kind_employment

# W2-NA-07 — Retribuciones en especie del trabajo: exenciones y valoración (arts. 15 y 16)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-07`; artículos: CCAA_NAVARRA 15, CCAA_NAVARRA 16). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4014e142f383c70b85d9a31e46abc6ad613d7de8419c2413e2b91d3000cea67e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreInKindExemptions:
  # Art. 15.3.c): tarjeta de transporte, 1.500 euros anuales por trabajador.
  input transport_card_amount content money
  # Art. 15.3.d): seguros de enfermedad, 500 euros por persona y 1.500 con discapacidad.
  input health_insurance_premium content money
  input health_insurance_beneficiary_has_disability content boolean
  # Art. 15.3.e): entrega de acciones, 12.000 euros anuales, con el 5 % de participación.
  input shares_delivered_value content money
  input group_participation_after_delivery content decimal
  # Art. 15.3.f): acciones de la propia empresa, 20.000 euros anuales.
  input shares_for_business_plan_amount content money
  output exempt_in_kind_income content money

declaration scope NavarreInKindValuation:
  # Art. 16.1.a): vivienda, 2 % del valor catastral, con el límite del 10 % de las restantes
  # contraprestaciones del trabajo.
  input cadastral_value_dwelling content money
  input acquisition_value_dwelling content money
  input other_labour_consideration content money
  # Art. 16.1.b): vehículo, 20 % anual del coste, durante un máximo de cinco años.
  input vehicle_cost content money
  input vehicle_use_years content integer
  # Art. 16.1.g): precios especiales, 15 % del precio oferta y 1.000 euros anuales.
  input ordinary_discount_amount content money
  input public_offer_price content money
  input retail_price content money
  internal housing_coefficient content decimal
  internal vehicle_coefficient content decimal
  internal discount_coefficient content decimal
  output housing_in_kind_valuation content money
  output vehicle_in_kind_valuation content money
  output discount_in_kind_valuation content money
  output in_kind_income_total content money
```
