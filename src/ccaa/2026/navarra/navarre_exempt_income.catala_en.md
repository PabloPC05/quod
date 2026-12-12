> Module Navarre_exempt_income

# W2-NA-02 — Rentas exentas: supuestos con límite cuantitativo y total exento (art. 7)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-02`; artículos: CCAA_NAVARRA 7). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `bada3856618d10d2a71efba66d6b0e157886d675597c81d89496ce025f67cc4b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreCappedExemptions:
  # Art. 7.c): indemnización por despido o cese, con exención máxima de 180.000 euros.
  input dismissal_indemnity content money
  input legally_mandatory_dismissal_indemnity content money
  # Art. 7.n): rendimientos de trabajos realizados en el extranjero, 60.000 euros anuales.
  input foreign_work_income content money
  # Art. 7.w): premio a la invención, 30.000 euros por cada invención.
  input invention_reward_income content money
  # Art. 7.x): rendimientos destinados a adquirir participaciones de la empresa, 20.000 euros.
  input share_purchase_income content money
  # Art. 7.z).1.º: ayudas FEAGA y FEADER, 20.000 euros; 7.z).2.º: transformación de flotas.
  input feaga_feader_aid content money
  input fleet_conversion_aid content money
  output exempt_dismissal_indemnity content money
  output exempt_foreign_work_income content money
  output exempt_invention_reward_income content money
  output exempt_share_purchase_income content money
  output exempt_agricultural_aids content money

declaration scope NavarreExemptIncome:
  # Art. 7.a) a 7.z): rentas exentas sin límite propio en el texto (prestaciones por
  # incapacidad, becas, anualidades por alimentos, ayudas públicas, etc.).
  input uncapped_exempt_income content money
  # Art. 7.c), 7.n), 7.w), 7.x) y 7.z): las que sí llevan límite.
  input capped_exempt_income content money
  output exempt_income_total content money
```
