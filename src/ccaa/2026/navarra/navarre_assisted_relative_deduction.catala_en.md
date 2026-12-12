> Module Navarre_assisted_relative_deduction

# W2-NA-36 — Deducción por familiares que tengan la consideración de personas asistidas (disposición transitoria decimotercera)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-36`; artículos: CCAA_NAVARRA DT 13). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `170d0c34ad135fb179f8133c4dfbb0c21bca811f7015d934f9cf9fee4afbaf80`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreAssistedRelativeDeduction:
  # Disposición transitoria decimotercera: 550 euros anuales por cada familiar que conviva con
  # el sujeto pasivo y tenga reconocida la consideración de persona asistida antes del 10 de
  # febrero de 2009.
  input relative_considered_assisted content boolean
  input relative_income content money
  # Párrafo segundo: se practica por el cónyuge o pareja estable y, en su defecto, por el
  # familiar de grado más próximo con rentas superiores al IPREM.
  input taxpayer_is_closest_degree_holder content boolean
  input iprem content money
  # Párrafo tercero: no procede si otro familiar practica el mínimo familiar del art. 62.9.b.c’).
  input other_relative_applies_disability_minimum content boolean
  # Párrafo cuarto: en caso de fallecimiento, la deducción se minora conforme al art. 77.6.
  input prorating_share content decimal
  internal deduction_amount content decimal
  output assisted_relative_deduction content money
```
