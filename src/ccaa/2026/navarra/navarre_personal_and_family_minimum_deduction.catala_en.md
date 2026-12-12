> Module Navarre_personal_and_family_minimum_deduction
> Using Fiscal_types

# W2-NA-30 — Deducción por mínimo personal y por mínimos familiares (arts. 62.9.a y 62.9.b)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-30`; artículos: CCAA_NAVARRA 62.9.a, CCAA_NAVARRA 62.9.b). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `8a5cc56b5e464868cb9e2a4faa2999f52654f084a0b19d213f586e0bb06aa028`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarrePersonalMinimumDeduction:
  # Art. 62.9.a): 1.084 euros anuales, más los incrementos por edad, discapacidad y rentas.
  input taxpayer_completed_age content integer
  input disability_level content Fiscal_types.DisabilityLevel
  input taxpayer_income content money
  internal age_increase content decimal
  internal disability_increase content decimal
  internal income_increase content decimal
  output personal_minimum_deduction content money

declaration scope NavarreFamilyMinimumDeduction:
  # Art. 62.9.b).a’): por cada ascendiente que conviva, con el límite del IPREM.
  input ascendant_completed_age content integer
  input ascendant_income content money
  input ascendant_gives_right_to_disability_deduction content boolean
  # Art. 62.9.b).b’).1.º: por cada descendiente soltero menor de 30 años y su ordinal.
  input descendant_completed_age content integer
  input descendant_ordinal content integer
  input descendant_income content money
  input descendant_under_three_or_adopted content boolean
  input international_adoption content boolean
  # Art. 62.9.b).c’): por cada descendiente o ascendiente con discapacidad.
  input relative_disability_level content Fiscal_types.DisabilityLevel
  input relative_income content money
  # Art. 62.9.b).b’).2.º: incremento del 40 % del ordinal 1.º, con el límite de 30.000 euros.
  input taxpayer_income_including_exempt content money
  # Art. 62.9.b), párrafo final: prorrateo por partes iguales, salvo el incremento del
  # ordinal 2.º, y prelación por grado de parentesco.
  input taxpayers_sharing_deduction content integer
  input closest_degree_holder_has_no_income content boolean
  input iprem content money
  internal income_increase_rate content decimal
  internal sharing_share content decimal
  output ascendants_deduction content money
  output descendants_deduction content money
  output disabled_relatives_deduction content money
  output family_minimum_deduction content money
```
