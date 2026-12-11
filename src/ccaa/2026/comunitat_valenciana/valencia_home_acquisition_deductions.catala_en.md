> Module Valencia_home_acquisition_deductions
> Using Fiscal_types

# W2-CV-10 — Deducciones por adquisición de vivienda habitual: jóvenes, personas con discapacidad y ayudas públicas (art. 4.Uno.k, l, m)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-10`; artículos: Valencia 4.Uno.k, Valencia 4.Uno.l, Valencia 4.Uno.m). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5ba92699b898130720ab3006e8d39c5631fda88f0c22bb419a68d3858e4c86e6`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaYoungFirstHomeDeduction:
  # Art. 4.Uno.k): «el 5 % de las cantidades satisfechas durante el período impositivo por la
  # primera adquisición de vivienda que constituya o vaya a constituir la residencia habitual del
  # contribuyente, excepción hecha de la parte de las mismas correspondiente a intereses».
  input taxpayer_age content integer
  input acquisition_amount_excluding_interest content money
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  # Art. 4.Dos: requisito de incremento del patrimonio comprobado.
  input wealth_increase_covers_investment content boolean
  output young_first_home_deduction content money

declaration scope ValenciaDisabledHomeAcquisitionDeduction:
  # Art. 4.Uno.l): el mismo 5 % «por personas con un grado de discapacidad igual o superior al
  # 65 %; o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o
  # superior al 33 %», con la misma exclusión de los intereses.
  input disability_level content Fiscal_types.DisabilityLevel
  input acquisition_amount_excluding_interest content money
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  input wealth_increase_covers_investment content boolean
  output disabled_home_acquisition_deduction content money

declaration scope ValenciaPublicAidHomeDeduction:
  # Art. 4.Uno.m): «112 euros por cada contribuyente» o «La cantidad que resulte de aplicar el
  # tipo medio de gravamen general autonómico sobre la cuantía de la ayuda pública» en el ámbito
  # de la rehabilitación edificatoria y la regeneración y renovación urbanas.
  input public_aid_amount content money
  input urban_rehabilitation_area_aid content boolean
  # Tipo medio de gravamen general autonómico que publica Valencia_scale (art. 4.Uno.m).
  input regional_general_average_tax_rate content optional of decimal
  # «En el caso de que ... dichas ayudas se imputen como ingreso ... en varios ejercicios, el
  # importe de la deducción se prorrateará entre los ejercicios en que se produzca tal
  # imputación». Precondición: >= 1.
  input imputation_years content integer
  internal deductible_aid_amount content decimal
  output public_aid_home_deduction content money
```
