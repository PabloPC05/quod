> Module Madrid_studies_deductions

# W2-M-13 — Deducción por intereses de préstamos a estudios de Grado, Máster y Doctorado y por estudios cursados por jóvenes menores de 30 años (arts. 12 bis y 12 ter)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-13`; artículos: CCAA_MADRID 12 bis, CCAA_MADRID 12 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `a7c829ef5d9345a77cf3d51033f0aba05532f5f86f9d066da573075c129e2285`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration structure MadridStudyLoan:
  data interest_paid content money
  data granted_by_credit_entity content boolean

declaration scope MadridStudiesLoanInterestDeduction:
  # Art. 12 bis: el importe de los intereses satisfechos, sin límite.
  input study_loans content list of MadridStudyLoan
  internal interest_total content decimal
  output studies_loan_interest_deduction content money

declaration scope MadridYoungStudiesDeduction:
  # Art. 12 ter: 50 % de las cuantías abonadas de matrícula, con el límite de
  # 400 euros, para menores de treinta años.
  input taxpayer_age content integer
  input registration_fees_paid content money
  input social_security_registered_days content integer
  input full_course_enrolled content boolean
  internal deduction_amount content decimal
  output young_studies_deduction content money
```
