> Module Madrid_vacant_and_depopulation_housing_deductions

# W2-M-09 — Deducción por el arrendamiento de viviendas vacías y por cambio de residencia a un municipio en riesgo de despoblación (arts. 8 ter y 10 bis)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-09`; artículos: CCAA_MADRID 8 ter, CCAA_MADRID 10 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `26e1ece37bee4ee9734a23153f5dc137dc3f9bf1187362db48a6aa03887446d7`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope MadridVacantHousingLeaseDeduction:
  # Art. 8 ter: 1.000 euros por inmueble, prorrateados en función del
  # porcentaje de participación en la propiedad.
  input leased_dwellings_count content integer
  input property_ownership_share content decimal
  input owned_dwelling_count content integer
  input lease_requirements_met content boolean
  internal deduction_amount content decimal
  output vacant_housing_lease_deduction content money

declaration scope MadridDepopulationResidenceChangeDeduction:
  # Art. 10 bis: 1.000 euros por el cambio de residencia, para menores de
  # treinta y cinco años en municipios de menos de 2.500 habitantes.
  input taxpayer_age content integer
  input municipality_population content integer
  input residence_maintained content boolean
  input articles_10_to_13_bis_income_limit_met content boolean
  output depopulation_residence_change_deduction content money
```
