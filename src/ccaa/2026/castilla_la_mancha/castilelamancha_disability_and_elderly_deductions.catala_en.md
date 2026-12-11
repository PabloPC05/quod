> Module CastileLaMancha_disability_and_elderly_deductions
> Using Fiscal_types

# W2-CM-04 — Deducciones por discapacidad del contribuyente, de ascendientes o descendientes y para personas mayores de 75 años (arts. 4, 5 y 6)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-04`; artículos: Castilla-La Mancha 4, Castilla-La Mancha 5, Castilla-La Mancha 6). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e45627594e00261490a02db29a319b128f04aedf7a3cf04047550d1d8036d5db`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaTaxpayerDisabilityDeduction:
  # Art. 4: 300 euros para los contribuyentes con un grado de discapacidad acreditado igual o
  # superior al 65 por ciento que tengan derecho al mínimo por discapacidad del contribuyente
  # (art. 60 LIRPF).
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal taxpayer_requirement_met content boolean
  internal disability_amount content money
  output taxpayer_disability_deduction content money

declaration scope CastileLaManchaDependentDisabilityDeduction:
  # Art. 5: 300 euros por cada ascendiente o descendiente con un grado de discapacidad
  # acreditado igual o superior al 65 por ciento que genere el derecho al mínimo por
  # discapacidad de ascendientes o descendientes (art. 60 LIRPF).
  input dependents_with_disability_at_least_65 content integer
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.4, párrafo segundo: proporción del prorrateo del mínimo (art. 61.1.ª LIRPF, partes
  # iguales) cuando otro contribuyente con derecho no cumple el art. 13.2. Fracción en [0, 1].
  input proration_share content decimal
  internal income_limit_met content boolean
  internal dependent_disability_amount content money
  output dependent_disability_deduction content money

declaration scope CastileLaManchaElderlyDeduction:
  # Art. 6.1: 150 euros para los contribuyentes mayores de 75 años (art. 61.3.ª y ADR 002:
  # 75 años cumplidos o más a la fecha de devengo).
  input taxpayer_age content integer
  # Art. 6.3: no proceden las deducciones cuando los mayores de 75 años que generan el derecho
  # residan «durante más de treinta días naturales del período impositivo» en Centros
  # Residenciales de Mayores de la Junta o en plazas concertadas o subvencionadas.
  input taxpayer_days_in_residential_care_home content integer
  input taxpayer_temporary_stay_for_convalescence content boolean
  # Art. 6.2: 150 euros «por el cuidado de cada ascendiente mayor de 75 años» que cause derecho
  # al mínimo por ascendientes mayores de 75 años (art. 59 LIRPF).
  input ascendants_over_75_generating_deduction content integer
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.4, párrafo segundo: proporción del prorrateo del mínimo por ascendientes
  # (art. 61.1.ª LIRPF). Fracción en [0, 1].
  input proration_share content decimal
  internal income_limit_met content boolean
  internal taxpayer_over_75_requirement_met content boolean
  internal elderly_amount content money
  internal care_amount content money
  output taxpayer_over_75_deduction content money
  output elderly_care_deduction content money
```
