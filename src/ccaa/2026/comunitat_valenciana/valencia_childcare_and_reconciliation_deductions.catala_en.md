> Module Valencia_childcare_and_reconciliation_deductions
> Using Fiscal_types

# W2-CV-06 — Deducciones por custodia de menores de tres años y por conciliación del trabajo con la vida familiar (art. 4.Uno.e, f)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-06`; artículos: Valencia 4.Uno.e, Valencia 4.Uno.f). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `59ff703faa7ebf056167768ed59f7e134a8e53b5e6e3575f58648832eb59f1be`) al implementar el bloque `catala`.

```catala-metadata
declaration structure ValenciaChildcareExpense:
  # Art. 4.Uno.e): «las cantidades destinadas ... a la custodia no ocasional en guarderías y
  # centros de primer ciclo de educación infantil de hijos e hijas o personas adoptadas, acogidas
  # o con delegación de guarda con fines de adopción menores de 3 años».
  data childcare_amount content money
  # «El límite de esta deducción se prorrateará por el número de días del periodo impositivo en
  # que el niño o niña sea menor de 3 años»: días del período en que el menor tiene menos de tres.
  data days_under_three content integer
  data taxpayers_sharing_deduction content integer

declaration scope ValenciaChildcareDeduction:
  # Art. 4.Uno.e): «el 15 por 100 de las cantidades satisfechas, con un límite de 297 euros por
  # cada una de ellas».
  input children content list of ValenciaChildcareExpense
  # Precondición: > 0 (denominador del prorrateo por días).
  input period_days content integer
  # Art. 4.Uno.e).1: los padres o acogedores desarrollan actividades por cuenta propia o ajena.
  input parents_work_for_third_parties content boolean
  input general_income_limit_met content boolean
  # Art. 4.Cinco sobre el art. 4.Uno.e): se multiplican «los importes y límites de
  # deducción», así que el coeficiente minora el LÍMITE de 297 euros y no el resultado:
  # min(15 % × gasto; 297 × coeficiente), antes del prorrateo por días y del reparto entre
  # declarantes (ADR 005 §12).
  input deduction_amount_coefficient content decimal
  # Un importe por menor en `decimal`, con el límite ya minorado y prorrateado y el reparto
  # aplicado, y un único redondeo al convertir la lista a `money`.
  internal childcare_amounts content list of decimal
  output childcare_deduction content money

declaration scope ValenciaWorkFamilyReconciliationDeduction:
  # Art. 4.Uno.f): «460 euros por cada hijo o hija o persona acogida o con delegación de guarda
  # con fines de adopción mayor de tres años y menor de cinco años», «se calculará de forma
  # proporcional al número de meses en que se cumplan los requisitos anteriores».
  input eligible_children_count content integer
  input qualifying_months content integer
  # «La deducción tendrá como límite las cotizaciones y cuotas totales a la Seguridad Social y
  # mutualidades de carácter alternativo devengadas ... desde el día en que el menor cumpla los
  # tres años y hasta el día anterior al que cumpla los cinco años».
  input social_security_contributions_in_age_window content money
  input general_income_limit_met content boolean
  # Art. 4.Cinco sobre el art. 4.Uno.f): el coeficiente minora el importe de 460 euros y no
  # el tope de las cotizaciones, que se computan «por sus importes íntegros»:
  # min(460 × coeficiente; cotizaciones) (ADR 005 §12).
  input deduction_amount_coefficient content decimal
  # «Cuando existan varios contribuyentes declarantes con derecho a la aplicación de esta
  # deducción con respecto a una misma persona, su importe se prorrateará entre ellos por partes
  # iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  # 460 × coeficiente × meses / 12, en `decimal`.
  internal monthly_share content decimal
  # Importe ya minorado por el coeficiente y prorrateado por meses, dividido entre los
  # declarantes con derecho y topado después por las cotizaciones: todo en `decimal`, con un
  # único redondeo al final.
  internal sharing_share content decimal
  output work_family_reconciliation_deduction content money
```
