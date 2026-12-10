> Module Madrid_foster_care_deductions
> Using Fiscal_types

# W2-M-06 — Deducción por acogimiento familiar de menores y por acogimiento no remunerado de mayores de 65 años y/o con discapacidad (arts. 6 y 7)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-06`; artículos: CCAA_MADRID 6, CCAA_MADRID 7). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `0dc288cab9f1d83fe513244f6474013707b190322de5401dc252e0d5f95485ca`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration structure MadridFosteredMinor:
  data foster_care_days content integer
  data adopted_during_period content boolean
  data taxpayers_sharing_deduction content integer

declaration structure MadridFosteredPerson:
  data age content integer
  data disability_level content Fiscal_types.DisabilityLevel
  data foster_care_days content integer
  data received_regional_grants content boolean
  data relationship_degree content integer
  data taxpayers_sharing_deduction content integer

declaration scope MadridFamilyFosterCareDeduction:
  # Art. 6.1 y 6.2: 618,60 euros por el primer menor, 773,25 por el segundo y
  # 927,90 por el tercero y siguientes, con más de 183 días de acogimiento.
  input fostered_minors content list of MadridFosteredMinor
  # Art. 18.1: límite de base imponible de las deducciones de los arts. 6 y 7.
  input articles_6_7_8_income_limit_met content boolean
  internal qualifying_minors content list of MadridFosteredMinor
  internal amount_per_minor content list of decimal
  output family_foster_care_deduction content money

declaration scope MadridUnpaidElderlyFosterCareDeduction:
  # Art. 7.1: 1.546,50 euros por persona acogida; el art. 7.2 excluye al
  # acogido mayor de 65 años con parentesco de grado igual o inferior al cuarto.
  input fostered_persons content list of MadridFosteredPerson
  # Art. 18.1: límite de base imponible de las deducciones de los arts. 6 y 7.
  input articles_6_7_8_income_limit_met content boolean
  internal qualifying_persons content list of MadridFosteredPerson
  internal amount_per_person content list of decimal
  output unpaid_elderly_foster_care_deduction content money
```
