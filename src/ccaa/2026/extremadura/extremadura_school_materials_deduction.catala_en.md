> Module Extremadura_school_materials_deduction
> Using Fiscal_types

# W2-EX-07 — Deducción por la compra de material escolar

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-07`; artículos: Extremadura 10). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3371c3e95f619b064e05b5f7386786121a62657adda0f5fd3e3aa4bff939f74f`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraSchoolMaterialsDeduction:
  # Art. 10: 30 euros por hijo o descendiente en edad escolar obligatoria por el que se tenga
  # derecho al mínimo por descendientes. El Manual práctico de Renta 2025 concreta la edad
  # escolar obligatoria en «una edad comprendida entre los 6 y 15 años en la fecha de devengo del
  # impuesto». Un elemento por descendiente con derecho al mínimo por descendientes.
  input descendants_birth_dates content list of date
  input accrual_date content date
  # Art. 10, párrafo tercero: cuando un hijo o descendiente conviva con ambos padres o
  # ascendientes, el importe se prorratea por partes iguales si optan por tributación individual.
  input taxpayers_sharing_deduction content integer
  # Art. 10, párrafo primero, y 12 bis: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal school_age_descendants content list of date
  internal qualifying_descendants_count content integer
  internal amount_per_descendant content money
  internal sharing_share content decimal
  internal income_limit_met content boolean
  output school_materials_deduction content money
```
