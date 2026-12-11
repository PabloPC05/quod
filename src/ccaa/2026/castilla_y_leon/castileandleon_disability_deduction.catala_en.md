> Module CastileAndLeon_disability_deduction
> Using Fiscal_types

# W2-CL-08 — Deducción por discapacidad del contribuyente

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-08`; artículos: Castilla y León 6). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `66d72fd5d44b604ddb67c29f159aecef92c490cb4f45de5200c790a7aa5885dd`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonDisabilityDeduction:
  # Art. 6: contribuyentes afectados por un grado de discapacidad que no sean usuarios de
  # residencias públicas o concertadas de la Comunidad de Castilla y León.
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input public_or_concerted_residence_user content boolean
  # Art. 6.a) y b) y art. 61.3.ª LIRPF: la edad se determina a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 10.1: límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal income_limit_met content boolean
  internal requirements_met content boolean
  output disability_deduction content money
```
