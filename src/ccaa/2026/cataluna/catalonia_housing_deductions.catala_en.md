> Module Catalonia_housing_deductions
> Using Fiscal_types

# W2-CT-06 — Deducciones de vivienda habitual: rehabilitación y tramo autonómico de la inversión (arts. 612-4 y 613-1)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-06`; artículos: Cataluña 612-4, Cataluña 613-1). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6f9a833401e7d42a2b8d8c869d66a6c261e25ff6b8ee05a473dd4c5172f46290`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaRehabilitationDeduction:
  # Art. 612-4.1 del Decreto Legislativo 1/2024: deducción del 1,5 % de las cantidades
  # satisfechas en el período impositivo por la rehabilitación de la vivienda habitual, sin
  # perjuicio del tramo autonómico de la deducción por inversión en la vivienda habitual.
  # Art. 612-4.2: la base máxima de la deducción es de 9.040 euros anuales.
  input rehabilitation_amounts_paid content money
  internal deduction_base content money
  internal deduction_amount content decimal
  output rehabilitation_deduction content money

declaration scope CataloniaPrimaryResidenceInvestmentDeduction:
  # Art. 613-1.1.a): «Con carácter general, el 7,5 %» de las cantidades satisfechas por la
  # inversión en la vivienda habitual. Art. 613-1.1.b): «El 15 % si se trata de las obras de
  # adecuación de la vivienda habitual de personas con discapacidad a las que se refiere el
  # número 4 del artículo 68.1» de la Ley 35/2006. Art. 613-1.2: «Los contribuyentes que han
  # adquirido la vivienda habitual antes del 30 de julio de 2011, o han satisfecho antes de
  # esta fecha cantidades para la construcción de la vivienda habitual y tengan derecho a la
  # deducción por inversión en la vivienda, se aplican el porcentaje del 9 %» si están en
  # alguna de las situaciones de las letras a) a d), con el límite de 30.000 euros.
  # ADR 005 §7: el 9 % sustituye al 7,5 % —no se suman— y el 15 % de las obras de adecuación
  # tiene base propia, las cantidades de esas obras (art. 68.1.4 LIRPF), así que no compite
  # con el 9 %: son dos bases y cada una lleva su porcentaje.
  # Base del 7,5 % o del 9 %: cantidades satisfechas por la inversión en la vivienda habitual.
  input housing_investment_amounts_paid content money
  # Base del 15 %: cantidades satisfechas en las obras de adecuación de la vivienda habitual
  # de personas con discapacidad del art. 68.1.4 LIRPF (ADR 005 §7).
  input disability_adaptation_works_amounts_paid content money
  # Art. 613-1.2: «han adquirido la vivienda habitual antes del 30 de julio de 2011, o han
  # satisfecho antes de esta fecha cantidades para la construcción».
  input acquisition_or_payments_before_30_july_2011 content boolean
  input taxpayer_birth_date content date
  input accrual_date content date
  input days_registered_as_unemployed content integer
  input disability_level content Fiscal_types.DisabilityLevel
  # Art. 613-1.2.d): «Formar parte de una unidad familiar que incluya por lo menos un hijo
  # en la fecha de devengo del impuesto».
  input family_unit_includes_at_least_one_child content boolean
  # Art. 613-1.2, párrafo final: base imponible general más ahorro menos el mínimo personal y
  # familiar de cada contribuyente con derecho; en tributación conjunta se computa de modo
  # individual para cada uno.
  input taxpayer_income_minus_allowance content money
  internal taxpayer_age content integer
  internal circumstances_of_section_2_met content boolean
  internal income_limit_met content boolean
  # Art. 613-1.1.a) y 613-1.2: 7,5 % con carácter general y 9 % —en lugar del 7,5 %— para
  # quien está en alguna de las situaciones del apartado 2 y no excede los 30.000 euros
  # (ADR 005 §7: el 9 % sustituye al 7,5 %, no se suma).
  internal applicable_percentage content decimal
  # Art. 613-1.1.a) y 613-1.2: el porcentaje que corresponda sobre la base de la inversión, en
  # `decimal` y sin redondear.
  internal investment_deduction content decimal
  # Art. 613-1.1.b) y art. 68.1.4 LIRPF: el 15 % sobre su propia base, la de las obras de
  # adecuación (ADR 005 §7).
  internal adaptation_works_deduction content decimal
  output primary_residence_investment_deduction content money
```
