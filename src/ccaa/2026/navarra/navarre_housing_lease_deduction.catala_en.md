> Module Navarre_housing_lease_deduction

# W2-NA-27 — Deducción por alquiler de vivienda (art. 62.2)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-27`; artículos: CCAA_NAVARRA 62.2). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b9463eed5caff19d89f5a1b3836b498dbefe43feb1715980cb1694a3276507c4`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreHousingLeaseDeduction:
  # Art. 62.2: 15 por 100 de las cantidades satisfechas, con el máximo de 1.500 euros anuales.
  input rent_paid content money
  # Art. 62.2.a): rentas del sujeto pasivo no superiores a 30.000 euros.
  input taxpayer_income content money
  # Art. 62.2.b): el alquiler debe exceder del 10 por 100 de las rentas del período.
  # Art. 62.2, párrafo segundo: 20 por 100, con el máximo de 1.600 euros, si el sujeto pasivo
  # tiene menos de 30 años o forma parte de una unidad familiar del art. 71.1.c).
  input taxpayer_completed_age content integer
  input single_parent_family_unit content boolean
  input both_parents_cohabit_or_shared_custody content boolean
  internal rent_over_income_ratio content decimal
  internal increase_applies content boolean
  internal deduction_rate content decimal
  internal deduction_cap content decimal
  output housing_lease_deduction content money
  output rent_over_income_requirement_met content boolean
```
