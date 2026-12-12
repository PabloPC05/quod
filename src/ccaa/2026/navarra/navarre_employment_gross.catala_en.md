> Module Navarre_employment_gross

# W2-NA-06 — Rendimientos íntegros del trabajo y contraprestaciones (arts. 13 y 14)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-06`; artículos: CCAA_NAVARRA 13, CCAA_NAVARRA 14). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `79586fe33bab79c718a270b6027ad21496338eb560410a7e54c17b7cf8fce997`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreEmploymentGrossIncome:
  # Art. 14.1: contraprestaciones o utilidades, dinerarias o en especie.
  input salary_and_complements content money
  input in_kind_income content money
  # Art. 14.2: prestaciones públicas, cargos públicos, administradores, becas con relación
  # laboral y anualidades por alimentos recibidas.
  input public_pension_received content money
  input director_fees content money
  input scholarship_under_labour_relation content money
  input alimony_annuity_received content money
  internal gross_amount content decimal
  output employment_income_gross content money
```
