> Module Aragon_depopulation_residence_deduction
> Using Fiscal_types

# W2-AR-13 — Deducción por residencia en determinados municipios (régimen especial de fiscalidad diferenciada del medio rural)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-13`; artículos: Aragón 160-1, Aragón 160-2). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5ebf92aeb459b079c66bee4093b88136a4fb0adc17f8ea4a3a850c4a287a9684`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AragonDepopulationResidenceDeduction:
  # Art. 160-2.8: 600 euros por cada contribuyente que resida en un asentamiento rural con riesgo
  # extremo de despoblación (Rango X) y cumpla los requisitos del art. 160-1.2, párrafo segundo,
  # y del art. 160-1.3.
  input contributors_meeting_requirements content integer
  # Art. 160-2.8: suma de la base liquidable general y de la base liquidable del ahorro y límite
  # de la base imponible del ahorro (4.000 euros).
  input general_taxable_base content money
  input savings_taxable_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deduction_per_contributor content money
  output depopulation_residence_deduction content money
```
