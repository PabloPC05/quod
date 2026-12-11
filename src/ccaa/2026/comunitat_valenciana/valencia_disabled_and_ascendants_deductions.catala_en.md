> Module Valencia_disabled_and_ascendants_deductions
> Using Fiscal_types

# W2-CV-07 — Deducciones por contribuyente con discapacidad y por ascendientes (art. 4.Uno.g, h)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-07`; artículos: Valencia 4.Uno.g, Valencia 4.Uno.h). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6c3ee6f361c74f9c5fb46a947ddd27972b8b04bb1e4712ece03779f16a4c79b8`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaDisabledTaxpayerDeduction:
  # Art. 4.Uno.g): «Para contribuyentes con discapacidad, con un grado de discapacidad igual o
  # superior al 33 %, de edad igual o superior a 65 años ...: 197 euros por cada contribuyente».
  input disability_level content Fiscal_types.DisabilityLevel
  input age_at_accrual content integer
  # «no procederá esta deducción si, como consecuencia de la situación de discapacidad ..., el
  # contribuyente percibe algún tipo de prestación que ... se halle exenta».
  input receives_exempt_disability_benefit content boolean
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  output disabled_taxpayer_deduction content money

declaration structure ValenciaAscendantWithDeduction:
  # Art. 4.Uno.h): «ascendientes mayores de 75 años, y ... mayores de 65 años que tengan un grado
  # de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental
  # reconocido de manera permanente igual o superior al 33 %», «cuando, en ambos casos, convivan
  # con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000
  # euros».
  data ascendant_birth_date content date
  data disability_level content Fiscal_types.DisabilityLevel
  # «o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o
  # superior al 33 %»: true si el grado acreditado es intelectual o mental y permanente
  # (ADR 005 §19). Con `Between33And65` y false, el ascendiente de 65 a 74 años no da derecho.
  data permanent_intellectual_or_mental_disability content boolean
  data non_exempt_annual_income content money
  # Regla 2.ª: «No procederá la aplicación de esta deducción cuando los ascendientes ... presenten
  # declaración ... con rentas superiores a 1.800 euros».
  data files_declaration content boolean
  data declaration_income content money
  # Regla 3.ª: «será necesario que los ascendientes convivan con el contribuyente, al menos, la
  # mitad del período impositivo».
  data cohabited_at_least_half_period content boolean
  # Regla 1.ª: prorrateo «entre ellos por partes iguales». Precondición: >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope ValenciaAscendantsDeduction:
  # Art. 4.Uno.h): «197 euros por cada ascendiente en línea directa por consanguinidad, afinidad
  # o adopción».
  input ascendants content list of ValenciaAscendantWithDeduction
  input accrual_date content date
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  internal qualifying_ascendant_amounts content list of decimal
  output ascendants_deduction content money
```
