> Module Cantabria_depopulation_residence_deduction
> Using Fiscal_types

# W2-CB-15 — Deducción por residencia habitual en un municipio afectado por riesgo de despoblamiento (art. 2.11.5)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-15`; artículos: Cantabria 2.11.5). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e4a392be33fe8933df22dfe3981b527718dc6f8a2ee64a5161e18a349e6b2c1b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaDepopulationResidenceDeduction:
  # Art. 2.11.5: «El contribuyente menor de 40 años con residencia habitual durante todo el año
  # natural en un municipio afectado por riesgo de despoblamiento podrá deducirse de la cuota
  # íntegra autonómica el 20 % de su importe hasta un límite de 500 euros».
  input regional_gross_tax content money
  input taxpayer_birth_date content date
  # Art. 2.11.5 y Manual 2025: «menor de 40 años a la fecha de devengo del impuesto».
  input accrual_date content date
  input resided_whole_year_in_depopulation_municipality content boolean
  # Art. 2.11.5, párrafo segundo: «En el supuesto de tributación conjunta, la cuantía de la
  # deducción será aplicable por cada uno de los contribuyentes que cumpla los requisitos».
  input qualifying_contributors content integer
  internal taxpayer_age content integer
  internal requirements_met content boolean
  internal deduction_per_contributor content money
  output depopulation_residence_deduction content money
```
