> Module Navarre_business_estimation

# W2-NA-15 — Estimación directa simplificada y especial: ámbitos y reducciones (arts. 35 y 36)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-15`; artículos: CCAA_NAVARRA 35, CCAA_NAVARRA 36). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f04b6aa4c1f42de7040a7971797fd932ac29859459d4fb73a05c464bf954026e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreBusinessNetIncome:
  # Art. 35.1.1.ª: primas a mutualidades de previsión social, límite anual de 4.500 euros.
  input mutualidad_premiums content money
  # Art. 35.1.4.ª: gastos de restauración, hostelería y viajes, 5 % del volumen de ingresos.
  input hospitality_and_travel_expenses content money
  # Art. 35.1.5.ª: seguro de enfermedad, 500 euros por persona y 1.500 con discapacidad.
  input health_insurance_premium content money
  input insured_person_has_disability content boolean
  # Art. 36.A).1 y B).1: ámbitos por cifra de negocios (600.000, 350.000 y 250.000 euros).
  input net_turnover_previous_year content money
  input simplified_modality_eligible_activity content boolean
  input special_modality_eligible_activity content boolean
  # Art. 36.A).3 y B).4: reducciones del 5 %, 10 %, 35 % y 45 %.
  input positive_net_income content money
  input activity_is_transport_of_goods content boolean
  input non_exempt_subsidies content money
  internal applicable_reduction_rate content decimal
  internal expenses_cap content decimal
  output deductible_business_expenses content money
  output reduction_rate content decimal
  output net_business_income content money
```
