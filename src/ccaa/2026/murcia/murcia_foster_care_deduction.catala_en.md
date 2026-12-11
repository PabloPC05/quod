> Module Murcia_foster_care_deduction
> Using Fiscal_types

# W2-MU-13 — Deducción por acogimiento no remunerado de mayores de 65 años y personas con discapacidad

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-13`; artículos: Murcia 1.Doce). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `525423d8752bbe5535cc4c94a717d88c2575d769e896b980adf9d085cc10bc49`) al implementar el bloque `catala`.

```catala-metadata
declaration structure MurciaFosterCarePerson:
  # Art. 1.Doce.1: persona mayor de sesenta y cinco años o con un grado de discapacidad
  # igual o superior al 33 por 100, que conviva con el contribuyente «durante más de
  # ciento ochenta y tres días al año en régimen de acogimiento sin contraprestación».
  data age content integer
  data disability_level content Fiscal_types.DisabilityLevel
  data cohabitation_days content integer
  # Art. 1.Doce.1 y 2: el acogimiento no puede dar lugar a ayudas o subvenciones de la
  # Comunidad Autónoma y, para los mayores de 65 años, no puede haber vínculo de parentesco
  # de consanguinidad o afinidad de grado igual o inferior al cuarto.
  data received_regional_subsidies content boolean
  data fourth_degree_or_closer_kinship content boolean
  # Art. 1.Doce.3: número de contribuyentes con derecho a la deducción por esa persona, que
  # prorratean el importe por partes iguales si tributan individualmente.
  data taxpayers_sharing_deduction content integer

declaration scope MurciaUnpaidFosterCareDeduction:
  # Art. 1.Doce.1: «podrán deducir 600 euros por cada persona mayor de sesenta y cinco años
  # o con discapacidad igual o superior al 33 por 100» acogida en las condiciones del
  # apartado.
  input fostered_persons content list of MurciaFosterCarePerson
  internal maximum_deduction_per_person content money
  internal amount_per_person content list of decimal
  output unpaid_foster_care_deduction content money
```
