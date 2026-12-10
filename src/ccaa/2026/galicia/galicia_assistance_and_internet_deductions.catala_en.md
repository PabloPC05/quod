> Module Galicia_assistance_and_internet_deductions
> Using Fiscal_types

# W2-GA-06 — Deducción por ayuda de terceras personas a mayores con discapacidad y deducción por nuevas tecnologías

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-06`; artículos: Galicia 5.Seis, Galicia 5.Ocho). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `05a1e6bb361c9611eaf5c7f4d327d01af7790c6b2399e3f7b7ed2608a32b54a9`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope GaliciaDisabledSeniorAssistanceDeduction:
  # Art. 5.Seis: «contribuyentes de edad igual o superior a sesenta y cinco años
  # afectados por un grado de discapacidad igual o superior al 65 %».
  input taxpayer_birth_date content date
  input accrual_date content date
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input requires_assistance_or_reduced_mobility content boolean
  # Art. 5.Seis: «el 10 % de las cantidades satisfechas a los terceros, con un límite
  # máximo de 600 euros».
  input third_party_assistance_deduction_base content money
  # Art. 5.Seis.a): límites de 22.000 euros en individual y 31.000 en conjunta.
  input tax_base_minus_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 5.Seis.c): «no sea usuario de residencias públicas o concertadas de la
  # Comunidad Autónoma de Galicia».
  input public_or_concerted_residence_user content boolean
  internal taxpayer_age content integer
  internal coefficient content decimal
  output disabled_senior_assistance_deduction content money

declaration scope GaliciaHighSpeedInternetDeduction:
  # Art. 5.Ocho: «el 30% de las cantidades satisfechas en concepto de cuota de alta y
  # cuotas mensuales, con un límite máximo de 100 euros».
  input internet_deduction_base content money
  # Art. 5.Ocho.a) y c): contrato suscrito en el ejercicio, uso exclusivo del hogar y no
  # ser un simple cambio de compañía ni convivir con otras líneas anteriores.
  input contract_subscribed_in_period content boolean
  input line_for_sole_household_use content boolean
  input provider_change_or_previous_lines content boolean
  internal coefficient content decimal
  output high_speed_internet_deduction content money
```
