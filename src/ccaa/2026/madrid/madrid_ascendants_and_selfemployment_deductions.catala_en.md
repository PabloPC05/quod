> Module Madrid_ascendants_and_selfemployment_deductions

# W2-M-08 — Deducción por cuidado de ascendientes y para el fomento del autoempleo de jóvenes menores de 35 años (arts. 7 bis y 16)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-08`; artículos: CCAA_MADRID 7 bis, CCAA_MADRID 16). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `032a864ed9aab623b0d4fa6279ddc4e5ac0a983112e01b5be27a705467ea9bf0`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope MadridAscendantsCareDeduction:
  # Art. 7 bis.1: 515,50 euros por ascendiente mayor de 65 años o con
  # discapacidad por el que se aplique el mínimo del art. 59 LIRPF.
  input entitled_ascendants_count content integer
  input taxpayers_sharing_deduction content integer
  internal deduction_amount content decimal
  output ascendants_care_deduction content money

declaration scope MadridYoungSelfEmploymentDeduction:
  # Art. 16: 1.031 euros por el alta censal, para menores de treinta y cinco
  # años que se mantengan un año en el censo.
  input taxpayer_age content integer
  input first_census_registration content boolean
  input activity_mainly_in_madrid content boolean
  input registered_for_one_year content boolean
  output young_selfemployment_deduction content money
```
