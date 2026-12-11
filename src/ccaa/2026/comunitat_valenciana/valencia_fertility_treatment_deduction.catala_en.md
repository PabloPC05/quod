> Module Valencia_fertility_treatment_deduction
> Using Fiscal_types

# W2-CV-23 — Deducción por tratamientos de fertilidad (art. 4.Uno.ab)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-23`; artículos: Valencia 4.Uno.ab). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `169426e30921b583e6340e7eea718e4fab1f698a81d3cc58de62a2b3b4d263c9`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaFertilityTreatmentDeduction:
  # Art. 4.Uno.ab): «Por las cantidades satisfechas en el periodo impositivo por mujeres con una
  # edad comprendida entre 40 y 45 años en tratamientos de fertilidad realizados en clínicas o
  # centros autorizados: 100 euros».
  input treatment_amount content money
  input taxpayer_age content integer
  # «La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no
  # será superior a los límites establecidos en el párrafo primero del apartado cuatro de este
  # artículo».
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  output fertility_treatment_deduction content money
```
