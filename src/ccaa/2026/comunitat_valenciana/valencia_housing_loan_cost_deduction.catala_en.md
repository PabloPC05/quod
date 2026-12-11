> Module Valencia_housing_loan_cost_deduction
> Using Fiscal_types

# W2-CV-15 — Deducción por el incremento de los costes de financiación ajena de la vivienda habitual (art. 4.Uno.u)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-15`; artículos: Valencia 4.Uno.u). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `88f3936bb6107e837bd58c5909d112165cba69595266504c4beeebf2ac66bb27`) al implementar el bloque `catala`.

## Artículo 4.Uno.u). Incremento de los costes de financiación ajena

u) Deducción por el incremento de los costes de la financiación ajena en la inversión de la vivienda habitual.

Los contribuyentes que satisfagan sumas en concepto de intereses derivados de un préstamo constituido para la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir su residencia habitual, o para la adecuación de esta por razón de discapacidad, podrán deducirse el 50 % de la diferencia positiva entre las cantidades abonadas durante el periodo impositivo y las satisfechas durante el año anterior, siempre que no hubieran aplicado la deducción estatal por inversión en vivienda habitual, con el límite de 100 euros.

En el supuesto de que el préstamo hubiera sido constituido durante el año natural anterior al periodo impositivo, los intereses satisfechos durante ese año se restarán del resultado de prorratear el importe de los intereses satisfechos durante el periodo impositivo por el cociente derivado de dividir entre 360 el número de días transcurridos desde el día siguiente a la fecha de la concesión del préstamo y el último día de año de concesión, sin que pueda resultar de este cálculo un importe superior a los efectivamente satisfechos en este ejercicio.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no deberá ser superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

A los efectos de la presente deducción, se estará a los conceptos de vivienda habitual y de adquisición, rehabilitación y adecuación por razón de discapacidad de la vivienda habitual recogidos en la normativa estatal reguladora del impuesto.

## El `scope` del ticket

La `catala-metadata` es la congelada por el Planner para `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-15`, huella `88f3936bb6107e837bd58c5909d112165cba69595266504c4beeebf2ac66bb27`) y se
reproduce completa y sin cambios.

```catala-metadata
declaration scope ValenciaHousingLoanCostDeduction:
  # Art. 4.Uno.u): «podrán deducirse el 50 % de la diferencia positiva entre las cantidades
  # abonadas durante el periodo impositivo y las satisfechas durante el año anterior, siempre que
  # no hubieran aplicado la deducción estatal por inversión en vivienda habitual, con el límite de
  # 100 euros».
  input interest_paid_in_period content money
  input interest_paid_in_previous_year content money
  # «siempre que no hubieran aplicado la deducción estatal por inversión en vivienda habitual».
  input state_home_investment_deduction_applied content boolean
  # «En el supuesto de que el préstamo hubiera sido constituido durante el año natural anterior al
  # periodo impositivo, los intereses satisfechos durante ese año se restarán del resultado de
  # prorratear el importe de los intereses satisfechos durante el periodo impositivo por el
  # cociente derivado de dividir entre 360 el número de días transcurridos desde el día siguiente a
  # la fecha de la concesión del préstamo y el último día de año de concesión, sin que pueda
  # resultar de este cálculo un importe superior a los efectivamente satisfechos en este
  # ejercicio». El prorrateo es el literal (días / 360) y el tope, el de los intereses
  # satisfechos en el año de la concesión (ADR 005 §16).
  input loan_constituted_in_previous_year content boolean
  input days_from_concession_to_year_end content integer
  input general_income_limit_met content boolean
  # Art. 4.Cinco sobre el art. 4.Uno.u): el coeficiente minora el LÍMITE de 100 euros y no
  # el resultado: min(50 % × diferencia positiva; 100 × coeficiente) (ADR 005 §12).
  input deduction_amount_coefficient content decimal
  internal previous_year_reference_interest content decimal
  # Diferencia positiva entre los intereses del período y los del año anterior, en
  # `decimal`: su 50 % y el límite se comparan sin redondeos intermedios.
  internal positive_difference content decimal
  output housing_loan_cost_increase_deduction content money
```

## Reglas del `scope`

La deducción compara dos ejercicios: el importe de los intereses satisfechos en el período y el
satisfecho en el anterior. Cuando el préstamo se constituyó en el año natural inmediatamente
anterior, el importe del período se prorratea por el cociente literal «días desde el día siguiente
a la concesión ÷ 360», con el tope de los intereses efectivamente satisfechos en el ejercicio
(ADR 005 §16); de ese importe se resta el interés del año anterior. La diferencia positiva, su 50 %
y el límite de 100 euros minorado por el coeficiente del art. 4.Cinco se calculan en `decimal` y
solo la deducción final se convierte a `money`, una sola vez (ADR 003 §3.d.1); la comparación con
cero se hace antes del redondeo. El coeficiente minora el límite, no el resultado: la deducción es
`min(50 % × diferencia; 100 × coeficiente)` (ADR 005 §12).

El requisito del art. 4.Cuatro, párrafo primero —que la suma de las bases liquidables general y del
ahorro no supere los límites— y la no aplicación de la deducción estatal por inversión en vivienda
habitual son hechos que acredita el llamador en `general_income_limit_met` y
`state_home_investment_deduction_applied`; el `scope` no los reconstruye (ADR 003 §4.2). Los
conceptos de vivienda habitual, adquisición, rehabilitación y adecuación por razón de discapacidad
son los de la normativa estatal y también llegan resueltos con los importes.

```catala
scope ValenciaHousingLoanCostDeduction:
  # Art. 4.Uno.u), párrafo segundo y ADR 005 §16: cuando el préstamo se constituyó el año natural
  # anterior, el importe del período es el resultado de prorratear los intereses satisfechos en el
  # período por el cociente literal (días desde el día siguiente a la concesión ÷ 360), sin superar
  # los intereses efectivamente satisfechos en el ejercicio. El producto y el cociente se arrastran
  # en `decimal` con un único redondeo al final (ADR 003 §3.d.2). En el resto de supuestos el
  # importe del período es el interés satisfecho tal cual.
  definition previous_year_reference_interest equals
    if loan_constituted_in_previous_year then
      Decimal.min of
        ((decimal of interest_paid_in_period),
         ((decimal of interest_paid_in_period)
          * ((decimal of (Integer.max of (days_from_concession_to_year_end, 0))) / 360.0)))
    else (decimal of interest_paid_in_period)

  # Art. 4.Uno.u), párrafo primero: «la diferencia positiva entre las cantidades abonadas durante el
  # periodo impositivo y las satisfechas durante el año anterior». Se resta en `decimal`, sin
  # redondear el importe del período, para que el 50 % y el límite se comparen exactos
  # (ADR 003 §3.d.1).
  definition positive_difference equals
    previous_year_reference_interest - (decimal of interest_paid_in_previous_year)

  # Art. 4.Uno.u) y art. 4.Cinco, con ADR 005 §12: la deducción es el 50 % de la diferencia positiva,
  # con el límite de 100 euros minorado por el coeficiente —`min(50 % × diferencia; 100 ×
  # coeficiente)`, no `min(50 % × diferencia; 100) × coeficiente`—. La comparación con cero se hace
  # antes del redondeo para que una diferencia negativa no se convierta en deducción, y el suelo en
  # cero cubre una entrada fuera de dominio: una deducción en cuota nunca resta (ADR 003 §4.1). La
  # cadena entera queda en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1).
  definition housing_loan_cost_increase_deduction equals
    if state_home_investment_deduction_applied or not (general_income_limit_met) then $0
    else
      $1.00 * (Decimal.max of 0.0,
        (Decimal.min of
           (0.5 * positive_difference,
            (100.00 * deduction_amount_coefficient))))
```
