> Module Valencia_home_lease_deductions
> Using Fiscal_types

# W2-CV-11 — Deducciones por arrendamiento de la vivienda habitual y por traslado laboral (art. 4.Uno.n, ñ)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-11`; artículos: Valencia 4.Uno.n, Valencia 4.Uno.ñ). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e8c162957ded30e9956f50cfe3314e72ceeeaa74007d03946365d133ba51fe36`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaPrimaryResidenceLeaseDeduction:
  # Art. 4.Uno.n): «El 20 %, con el límite de 800 euros»; «El 25 %, con el límite de 950 euros, si
  # el arrendatario reúne una de las siguientes condiciones, o del 30 %, con el límite de 1.100
  # euros, si reúne dos o más»: edad igual o inferior a 35 años, grado de discapacidad igual o
  # superior al 65 % (o intelectual o mental del 33 %) y condición de víctima de violencia de
  # género.
  input rent_amount content money
  input taxpayer_age content integer
  input disability_level content Fiscal_types.DisabilityLevel
  # «o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o
  # superior al 33 %»: la banda `Between33And65` solo cuenta como circunstancia si este dato
  # es verdadero; con `AtLeast65` no importa (ADR 005 §20, como §19 para la letra h).
  input permanent_intellectual_or_mental_disability content boolean
  input gender_violence_victim content boolean
  # «El límite de esta deducción se prorrateará por el número de días en que permanezca vigente
  # el arrendamiento dentro del periodo impositivo y en que se cumplan las circunstancias
  # personales requeridas». Precondición: > 0.
  input lease_days_within_period content integer
  input period_days content integer
  # «Cuando dos o más contribuyentes declarantes del impuesto tengan derecho ... el límite se
  # prorrateará entre ellos por partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  input general_income_limit_met content boolean
  # Art. 4.Cinco sobre el art. 4.Uno.n): el coeficiente minora el LÍMITE escalonado (800,
  # 950 o 1.100 euros) antes del prorrateo por días y del reparto entre declarantes, no el
  # resultado (ADR 005 §12).
  input deduction_amount_coefficient content decimal
  # Requisito 3.º: «Que el contribuyente no tenga derecho por el mismo período impositivo a
  # ninguna deducción por inversión en vivienda habitual».
  input entitled_to_home_investment_deduction content boolean
  internal applicable_percentage content decimal
  # Límite escalonado × coeficiente × días de vigencia / días del período, en `decimal`.
  internal applicable_limit content decimal
  # Límite ya minorado y prorrateado por días, repartido «por partes iguales» entre los
  # contribuyentes con derecho; el porcentaje se aplica sobre el alquiler y el tope se pone
  # al final, con un único redondeo.
  internal sharing_share content decimal
  output primary_residence_lease_deduction content money

declaration scope ValenciaWorkRelocationLeaseDeduction:
  # Art. 4.Uno.ñ): «el 10 % de las cantidades satisfechas en el periodo impositivo, con el límite
  # de 224 euros», por el arrendamiento de una vivienda como consecuencia de la realización de una
  # actividad en municipio distinto del de residencia anterior.
  input rent_amount content money
  # Requisito 1.º: la vivienda arrendada «diste más de 50 kilómetros de aquella en la que el
  # contribuyente residía inmediatamente antes del arrendamiento».
  input distance_from_previous_residence_km content integer
  # Requisito 2.º: «Que las cantidades satisfechas en concepto de arrendamiento no sean
  # retribuidas por el empleador».
  input rent_reimbursed_by_employer content boolean
  input lease_days_within_period content integer
  input period_days content integer
  input taxpayers_sharing_deduction content integer
  input general_income_limit_met content boolean
  # Art. 4.Cinco sobre el art. 4.Uno.ñ): el coeficiente minora el límite de 224 euros antes
  # del prorrateo por días y del reparto entre declarantes, no el resultado (ADR 005 §12).
  input deduction_amount_coefficient content decimal
  # 224 × coeficiente × días de vigencia / días del período / contribuyentes con derecho, en
  # `decimal`.
  internal sharing_share content decimal
  output work_relocation_lease_deduction content money
```
