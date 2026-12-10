> Module Madrid_birth_and_adoption_deductions
> Using Fiscal_types

# W2-M-05 — Deducción por nacimiento o adopción de hijos y por adopción internacional (arts. 4 y 5)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-05`; artículos: CCAA_MADRID 4, CCAA_MADRID 5). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `38dd7e29e69b0cb5dd62c94d8826bbae67501566cc9c83afa1931de88c1ab9f3`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope MadridBirthOrAdoptionDeduction:
  # Art. 4.1 y 4.2: 721,70 euros por hijo nacido o adoptado, duplicados en el
  # primer período cuando el parto o la adopción es múltiple.
  input children_count content integer
  input multiple_birth_or_adoption content boolean
  input first_period content boolean
  input lives_with_both_parents content boolean
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  # Art. 18.1, párrafos segundo y tercero: límites de base imponible del art. 4.
  input article_4_income_limit_met content boolean
  input family_unit_income_limit_met content boolean
  internal amount_coefficient content decimal
  output birth_or_adoption_deduction content money

declaration scope MadridInternationalAdoptionDeduction:
  # Art. 5.1 y 5.3: 721,70 euros por hijo adoptado, incrementados un 50 %
  # cuando convive con ambos padres adoptivos.
  input adopted_children_count content integer
  input lives_with_both_adoptive_parents content boolean
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal amount_coefficient content decimal
  output international_adoption_deduction content money
```
