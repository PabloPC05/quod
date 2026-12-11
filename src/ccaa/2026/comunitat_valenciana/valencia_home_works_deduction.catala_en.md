> Module Valencia_home_works_deduction
> Using Fiscal_types

# W2-CV-17 — Deducción por obras de conservación o mejora de la vivienda habitual (art. 4.Uno.w)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-17`; artículos: Valencia 4.Uno.w). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c1ac5922dd9980f0cd47e5bbf7064c7ed78fd78e611ce51bf80e1a62ce734f0f`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaHomeWorksDeduction:
  # Art. 4.Uno.w), párrafo tercero: «El importe de la deducción ascenderá al 20 por ciento de las
  # cantidades satisfechas en el periodo impositivo por las obras realizadas. El importe de la
  # deducción ascenderá hasta un 50 por ciento de las cantidades satisfechas en el mismo período
  # impositivo por las obras realizadas dirigidas a mejorar la accesibilidad de personas con un
  # grado de discapacidad igual o superior al 33 %». El 50 % es el porcentaje aplicable
  # cuando concurre el hecho, no un techo discrecional por debajo del cual el llamador elige
  # el porcentaje, y la persona con discapacidad puede ser el propio contribuyente u otra
  # persona que conviva con él: el dato es que las obras se dirigen a esa accesibilidad, no
  # quién sea el titular de la vivienda (ADR 005 §16).
  input works_amount content money
  input accessibility_works_for_disability_at_least_33 content boolean
  # Letra b) del párrafo «No darán derecho a practicar esta deducción»: las inversiones para el
  # aprovechamiento de fuentes de energía renovables a las que resulte de aplicación la deducción
  # de la letra o) de este mismo apartado no dan derecho a esta deducción.
  input renewable_energy_investment_under_letter_o content boolean
  # «La parte de la inversión financiada con subvenciones públicas» no da derecho a deducción.
  input public_subsidy_amount content money
  # «La base máxima anual de esta deducción será de 5.500 euros. Cuando concurran varios
  # contribuyentes declarantes con derecho a practicar la deducción respecto de una misma vivienda,
  # la base máxima anual de deducción se ponderará para cada uno de ellos en función de su
  # porcentaje de titularidad en el inmueble».
  input ownership_percentage content decimal
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  internal deduction_percentage content decimal
  internal weighted_base_limit content money
  output home_works_deduction content money
```
