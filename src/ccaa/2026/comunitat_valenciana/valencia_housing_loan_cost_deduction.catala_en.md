> Module Valencia_housing_loan_cost_deduction
> Using Fiscal_types

# W2-CV-15 — Deducción por el incremento de los costes de financiación ajena de la vivienda habitual (art. 4.Uno.u)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-15`; artículos: Valencia 4.Uno.u). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `88f3936bb6107e837bd58c5909d112165cba69595266504c4beeebf2ac66bb27`) al implementar el bloque `catala`.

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
