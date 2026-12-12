> Module Ss_reta_computable_income

# W4-SS-03 — RETA: rendimientos computables, deducción por gastos genéricos y promedio mensual

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/cotizaciones.json`, ticket `W4-SS-03`; artículos: LGSS 308.1.c), reglas 1.ª y 2.ª, LIRPF 30.2.1.ª). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e62767af1f88867f35e450008606618e530f464ff6bc399b0f623100df6b328c`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration SsIncomeEstimationMethod:
  # Art. 308.1.c) regla 1.ª: método por el que se determina el rendimiento neto a efectos del IRPF.
  -- DirectEstimation
  -- ObjectiveEstimation

declaration scope SsRetaComputableIncome:
  # Art. 308.1.c) regla 1.ª: rendimiento computable de cada actividad, calculado con las normas del
  # IRPF para el rendimiento neto e incrementado, en estimación directa, en las cuotas de la
  # Seguridad Social y aportaciones a mutualidades alternativas del titular; en estimación objetiva
  # es el rendimiento neto previo, minorado en las actividades agrícolas, forestales y ganaderas.
  input net_income content money
  input social_security_and_mutual_fund_contributions content money
  input estimation_method content SsIncomeEstimationMethod
  input objective_estimation_prior_net_income content money
  input agricultural_forestry_or_livestock_minimisation content money
  input agricultural_forestry_or_livestock_activity content boolean
  internal objective_estimation_computable_income content money
  output computable_income content money

declaration scope SsRetaGenericExpenseDeduction:
  # Art. 308.1.c) regla 2.ª: deducción por gastos genéricos del 7 por ciento, o del 3 por ciento
  # para los autónomos de las letras b) y e) del art. 305.2, con el requisito de noventa días en
  # alta en el régimen especial durante el período a regularizar.
  input computable_income content money
  input autonomous_worker_under_article_305_2_b_or_e content boolean
  input days_registered_in_special_regime content integer
  internal generic_expense_deduction_rate content decimal
  output deductible_generic_expenses content money
  output net_computable_income content money

declaration scope SsRetaMonthlyAverageIncome:
  # Art. 308.1.a) regla 1.ª y 308.1.c) regla 3.ª: promedio mensual de los rendimientos netos, que
  # sitúa al trabajador en un tramo de la tabla y del que se derivan las bases definitivas.
  input annual_net_computable_income content money
  input months_of_the_regularised_period content integer
  output monthly_average_net_income content money
```
