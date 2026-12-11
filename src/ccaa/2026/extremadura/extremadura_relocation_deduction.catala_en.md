> Module Extremadura_relocation_deduction
> Using Fiscal_types

# W2-EX-12 — Deducción para los contribuyentes que trasladen su residencia habitual a Extremadura

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-12`; artículos: Extremadura 11 sexies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `69a44a9772fbda619c0ef1fe33a2c1562a6bd28029d890c8e942e5bc572f420e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraRelocationDeduction:
  # Art. 11 sexies.1: 50 % de la cuota íntegra autonómica en el período impositivo en el que se
  # produce el traslado de la residencia habitual a Extremadura y en los dos ejercicios
  # siguientes. Art. 11 sexies.2: el porcentaje se eleva al 75 % si el contribuyente tiene menos
  # de 36 años a la fecha del devengo.
  input regional_gross_tax content money
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 11 sexies.1: el traslado obedece a causas familiares, personales o profesionales o
  # implica la realización de un gasto o una inversión de naturaleza no empresarial, y la
  # residencia se mantiene de manera continuada durante al menos tres años. En tributación
  # conjunta el porcentaje se aplica sobre la totalidad de la cuota íntegra autonómica de la
  # declaración (Manual práctico de Renta 2025): el scope no prorratea.
  input relocation_requirements_met content boolean
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal coefficient content decimal
  output relocation_deduction content money
```
