> Module Madrid_deferred_housing_deductions

# W2-M-10 — Deducción por adquisición de vivienda habitual en municipios en riesgo de despoblación y por adquisición de vivienda habitual por nacimiento o adopción de hijos (arts. 10 ter y 13)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-10`; artículos: CCAA_MADRID 10 ter, CCAA_MADRID 13). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `d14afb12916bf534333faaa15687ed2ff7afdafa921574bee38c818dc7344757`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope MadridDepopulationHousingAcquisitionDeduction:
  # Art. 10 ter: 10 % del precio de adquisición, prorrateado por décimas
  # partes en el período y los nueve siguientes, con el límite anual de
  # 1.546,50 euros.
  input taxpayer_age content integer
  input acquisition_price content money
  input municipality_population content integer
  input residence_maintained content boolean
  input articles_10_to_13_bis_income_limit_met content boolean
  internal deduction_tenths content integer
  internal deduction_amount content decimal
  output depopulation_housing_acquisition_deduction content money

declaration scope MadridBirthOrAdoptionHousingDeduction:
  # Art. 13.1: 10 % del precio de adquisición, prorrateado por décimas partes
  # en el período y los nueve siguientes, con el límite anual de 1.546,50 euros.
  input acquisition_price content money
  input articles_10_to_13_bis_income_limit_met content boolean
  internal deduction_tenths content integer
  internal deduction_amount content decimal
  output birth_or_adoption_housing_deduction content money
```
