> Module Navarre_work_and_activity_deduction
> Using Fiscal_types
> Using Fiscal_math

# W2-NA-28 — Deducción por trabajo y por el ejercicio de actividades económicas (arts. 62.5 y 62.10)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-28`; artículos: CCAA_NAVARRA 62.5, CCAA_NAVARRA 62.10). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 2 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`a16fb7acc268cdc4ad5a656672026bd254d39bf8de1475efb1bb4e466f01fa42`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope NavarreWorkDeduction:
  # Art. 62.5.1.º: escala de 1.400, 700 y 400 euros con dos tramos de decrecimiento.
  input net_employment_income content money
  # Art. 62.5.2.º: incremento del 50 % con discapacidad del 33 % al 65 % y del 100 % desde el 65 %.
  input disability_level content Fiscal_types.DisabilityLevel
  input active_worker content boolean
  # Art. 62.5.3.º: la deducción no puede exceder de la escala del art. 59.1 aplicada a los
  # rendimientos netos del trabajo.
  input general_scale_brackets content list of Fiscal_math.ScaleBracket
  # [sub-scope de la spec congelada; lo declara el Coder] cap_scale scope Fiscal_math.ProgressiveScale
  internal base_deduction content decimal
  internal disability_increase content decimal
  output work_deduction content money

declaration scope NavarreBusinessActivityDeduction:
  # Art. 62.10.a): las mismas cuantías y tramos que el art. 62.5.
  input net_business_income content money
  input net_employment_income content money
  input has_employment_income content boolean
  # Art. 62.10.b): requisitos con umbrales.
  input deductible_expenses content money
  input gross_business_income content money
  input income_subject_to_withholding_percentage content decimal
  input unemployment_benefits_amount content money
  input income_attribution_entities_activity content boolean
  # Art. 62.10.c): se aplican los ordinales 2.º y 3.º del art. 62.5.
  input disability_level content Fiscal_types.DisabilityLevel
  input active_worker content boolean
  input general_scale_brackets content list of Fiscal_math.ScaleBracket
  # [sub-scope de la spec congelada; lo declara el Coder] cap_scale scope Fiscal_math.ProgressiveScale
  internal expenses_ratio content decimal
  internal base_deduction content decimal
  internal disability_increase content decimal
  output business_activity_deduction content money
```
