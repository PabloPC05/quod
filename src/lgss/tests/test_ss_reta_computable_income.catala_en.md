> Using Ss_reta_computable_income

# Tests de frontera — W4-SS-03 RETA: rendimiento computable, deducción por gastos genéricos y promedio mensual

`SsRetaComputableIncome` (LGSS 308.1.c) regla 1.ª con la remisión al art. 28.1 LIRPF),
`SsRetaGenericExpenseDeduction` (LGSS 308.1.c) regla 2.ª) y `SsRetaMonthlyAverageIncome` (LGSS
308.1.a) regla 1.ª y 308.1.c) regla 3.ª).

Fronteras cubiertas, con los tres literales de cada umbral y su cita:

- **`$0`** (rendimiento computable nulo o negativo, y deducción sobre rendimiento cero): se prueba
  en `$0` y en `$0.01`, más el caso negativo `-$1,234.56`. El punto inferior negativo no es una base
  liquidable y se prueba como clase de entrada `negative_money`.
- **`7 %`** (LGSS 308.1.c) regla 2.ª, párrafo primero): tipo general, con el producto
  `computable_income * 7%` redondeado una sola vez.
- **`3 %`** (LGSS 308.1.c) regla 2.ª, párrafo primero): tipo reducido de las letras b) y e) del art.
  305.2.
- **`90 días`** (LGSS 308.1.c) regla 2.ª, párrafo segundo): se prueba en `89`, `90` y `91` días, que
  es la frontera de un entero.
- **Clase de entrada `zero_divisor`**: `months_of_the_regularised_period` en `0`, blindado en el
  módulo con `Integer.max of (…, 1)` (ADR 003 §3.e.2).
- **Rendimiento imputado por una entidad en atribución de rentas** (LGSS 308.1.c) regla 1.ª,
  párrafo quinto): con la entrada en `true` el rendimiento computable no lleva el incremento de las
  cuotas, y en estimación objetiva no cambia nada (ADR 028 §2.1).

## 1. Rendimiento computable: estimación directa (LGSS 308.1.c) regla 1.ª, párrafo tercero)

El rendimiento computable en estimación directa es el rendimiento neto del IRPF incrementado en las
cuotas de la Seguridad Social y aportaciones a mutualidades alternativas del titular. La suma se
hace en `money` y conserva el signo: un rendimiento neto negativo sigue siendo un rendimiento
computable negativo y la ley no fija suelo para él (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_ComputableIncome_Direct_Estimation_Ordinary:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Direct_Estimation_Zero_Incomes:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Direct_Estimation_One_Cent_Of_Net_Income:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Direct_Estimation_Zero_Contributions:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Direct_Estimation_Loss:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Direct_Estimation_Income_Imputed_By_An_Entity:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Direct_Estimation_Income_Imputed_By_An_Entity_With_A_Loss:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Objective_Estimation_Ignores_The_Entity_Attribution:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

```

```catala
scope Test_ComputableIncome_Direct_Estimation_Ordinary:
  # `-- net_income`: rendimiento neto en estimación directa, art. 28.1 LIRPF.
  definition income.net_income equals $30,000.00
  definition income.social_security_and_mutual_fund_contributions equals $4,200.00
  definition income.estimation_method equals DirectEstimation
  definition income.objective_estimation_prior_net_income equals $0
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals false
  assertion income.computable_income = $34,200.00

scope Test_ComputableIncome_Direct_Estimation_Zero_Incomes:
  definition income.net_income equals $0
  definition income.social_security_and_mutual_fund_contributions equals $0
  definition income.estimation_method equals DirectEstimation
  definition income.objective_estimation_prior_net_income equals $0
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals false
  assertion income.computable_income = $0

scope Test_ComputableIncome_Direct_Estimation_One_Cent_Of_Net_Income:
  definition income.net_income equals $0.01
  definition income.social_security_and_mutual_fund_contributions equals $0
  definition income.estimation_method equals DirectEstimation
  definition income.objective_estimation_prior_net_income equals $0
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals false
  assertion income.computable_income = $0.01

scope Test_ComputableIncome_Direct_Estimation_Zero_Contributions:
  definition income.net_income equals $25,000.00
  definition income.social_security_and_mutual_fund_contributions equals $0
  definition income.estimation_method equals DirectEstimation
  definition income.objective_estimation_prior_net_income equals $0
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals false
  assertion income.computable_income = $25,000.00

scope Test_ComputableIncome_Direct_Estimation_Loss:
  # -- net_income: pérdida de la actividad; el incremento en las cuotas no la convierte en cero.
  definition income.net_income equals -$1,234.56
  definition income.social_security_and_mutual_fund_contributions equals $500.00
  definition income.estimation_method equals DirectEstimation
  definition income.objective_estimation_prior_net_income equals $0
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals false
  assertion income.computable_income = -$734.56
```

### 1.b. El rendimiento imputado por una entidad en atribución de rentas (párrafo quinto)

El párrafo quinto de la regla 1.ª quiere «el rendimiento neto» sin el incremento de las cuotas del
párrafo tercero, porque las cuotas que ese incremento suma son las del titular de la actividad y la
que se ejerce a través de la entidad no lo es (ADR 028 §2.1). Con los mismos importes que el caso
ordinario, la actividad propia da `$34,200.00` y la imputada por la entidad `$30,000.00`. En
estimación objetiva el párrafo quinto repite la regla del párrafo cuarto y la entrada no cambia nada.

```catala
scope Test_ComputableIncome_Direct_Estimation_Income_Imputed_By_An_Entity:
  # -- income_imputed_by_entity_in_income_attribution: rendimiento imputado por una entidad en
  # atribución de rentas, art. 308.1.c) regla 1.ª, párrafo quinto.
  definition income.net_income equals $30,000.00
  definition income.social_security_and_mutual_fund_contributions equals $4,200.00
  definition income.estimation_method equals DirectEstimation
  definition income.objective_estimation_prior_net_income equals $0
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals true
  # El párrafo quinto no suma las cuotas, a diferencia del ordinario (`$34,200.00`).
  assertion income.computable_income = $30,000.00

scope Test_ComputableIncome_Direct_Estimation_Income_Imputed_By_An_Entity_With_A_Loss:
  # El párrafo quinto conserva el signo del rendimiento neto: no hay suelo legal en `$0`.
  definition income.net_income equals -$1,234.56
  definition income.social_security_and_mutual_fund_contributions equals $500.00
  definition income.estimation_method equals DirectEstimation
  definition income.objective_estimation_prior_net_income equals $0
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals true
  assertion income.computable_income = -$1,234.56

scope Test_ComputableIncome_Objective_Estimation_Ignores_The_Entity_Attribution:
  # En estimación objetiva el párrafo quinto repite la regla del cuarto: 5.000,00 - 500,00.
  definition income.net_income equals $10,000.00
  definition income.social_security_and_mutual_fund_contributions equals $3,000.00
  definition income.estimation_method equals ObjectiveEstimation
  definition income.objective_estimation_prior_net_income equals $5,000.00
  definition income.agricultural_forestry_or_livestock_minimisation equals $500.00
  definition income.agricultural_forestry_or_livestock_activity equals true
  definition income.income_imputed_by_entity_in_income_attribution equals true
  assertion income.computable_income = $4,500.00
```

## 2. Rendimiento computable: estimación objetiva (LGSS 308.1.c) regla 1.ª, párrafo cuarto)

En estimación objetiva el rendimiento computable es el rendimiento neto previo minorado solo en las
actividades agrícolas, forestales y ganaderas y el rendimiento neto previo en el resto. El
incremento en las cuotas no opera en esta rama.

```catala
#[test]
declaration scope Test_ComputableIncome_Objective_Estimation_Not_Agricultural:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Objective_Estimation_Agricultural_Without_Minimisation:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Objective_Estimation_Agricultural_Minimised:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Objective_Estimation_Agricultural_Minimisation_Leaves_A_Loss:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

#[test]
declaration scope Test_ComputableIncome_Objective_Estimation_Ignores_Contributions:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome

```

```catala
scope Test_ComputableIncome_Objective_Estimation_Not_Agricultural:
  # -- objective_estimation_prior_net_income: rendimiento neto previo, Orden del método objetivo.
  definition income.net_income equals $0
  definition income.social_security_and_mutual_fund_contributions equals $0
  definition income.estimation_method equals ObjectiveEstimation
  definition income.objective_estimation_prior_net_income equals $18,000.00
  # La minoración llega informada, pero en el resto de supuestos el precepto no la aplica.
  definition income.agricultural_forestry_or_livestock_minimisation equals $2,000.00
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals false
  assertion income.computable_income = $18,000.00

scope Test_ComputableIncome_Objective_Estimation_Agricultural_Without_Minimisation:
  definition income.net_income equals $0
  definition income.social_security_and_mutual_fund_contributions equals $0
  definition income.estimation_method equals ObjectiveEstimation
  definition income.objective_estimation_prior_net_income equals $18,000.00
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals true
  definition income.income_imputed_by_entity_in_income_attribution equals false
  assertion income.computable_income = $18,000.00

scope Test_ComputableIncome_Objective_Estimation_Agricultural_Minimised:
  definition income.net_income equals $0
  definition income.social_security_and_mutual_fund_contributions equals $0
  definition income.estimation_method equals ObjectiveEstimation
  definition income.objective_estimation_prior_net_income equals $18,000.00
  definition income.agricultural_forestry_or_livestock_minimisation equals $2,000.00
  definition income.agricultural_forestry_or_livestock_activity equals true
  definition income.income_imputed_by_entity_in_income_attribution equals false
  assertion income.computable_income = $16,000.00

scope Test_ComputableIncome_Objective_Estimation_Agricultural_Minimisation_Leaves_A_Loss:
  # Una minoración mayor que el rendimiento neto previo da un rendimiento computable negativo: la
  # regla 1.ª es una resta y no acota el resultado a $0.
  definition income.net_income equals $0
  definition income.social_security_and_mutual_fund_contributions equals $0
  definition income.estimation_method equals ObjectiveEstimation
  definition income.objective_estimation_prior_net_income equals $1,000.00
  definition income.agricultural_forestry_or_livestock_minimisation equals $1,234.56
  definition income.agricultural_forestry_or_livestock_activity equals true
  definition income.income_imputed_by_entity_in_income_attribution equals false
  assertion income.computable_income = -$234.56

scope Test_ComputableIncome_Objective_Estimation_Ignores_Contributions:
  definition income.net_income equals $30,000.00
  definition income.social_security_and_mutual_fund_contributions equals $4,200.00
  definition income.estimation_method equals ObjectiveEstimation
  definition income.objective_estimation_prior_net_income equals $18,000.00
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals false
  assertion income.computable_income = $18,000.00
```

## 3. Deducción por gastos genéricos: tipo general del 7 por ciento (LGSS 308.1.c) regla 2.ª)

La deducción es un único producto `money * decimal` y se acota en `$0` porque ninguna deducción es
negativa (ADR 003 §4.1). El rendimiento neto es el computable menos la deducción.

```catala
#[test]
declaration scope Test_GenericExpense_General_Rate_Ordinary:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

#[test]
declaration scope Test_GenericExpense_General_Rate_At_Zero_Income:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

#[test]
declaration scope Test_GenericExpense_General_Rate_At_One_Cent:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

#[test]
declaration scope Test_GenericExpense_General_Rate_With_A_Negative_Income:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

#[test]
declaration scope Test_GenericExpense_General_Rate_Rounding_To_The_Cent:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

#[test]
declaration scope Test_GenericExpense_General_Rate_Below_Ninety_Days:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

```

```catala
scope Test_GenericExpense_General_Rate_Ordinary:
  # -- computable_income: rendimiento computable de la regla 1.ª, ya determinado.
  definition deduction.computable_income equals $30,000.00
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals false
  definition deduction.days_registered_in_special_regime equals 0
  assertion deduction.deductible_generic_expenses = $2,100.00
  assertion deduction.net_computable_income = $27,900.00

scope Test_GenericExpense_General_Rate_At_Zero_Income:
  # Frontera del umbral $0 en `$0`: la deducción es nula y no hay rendimiento neto.
  definition deduction.computable_income equals $0
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals false
  definition deduction.days_registered_in_special_regime equals 0
  assertion deduction.deductible_generic_expenses = $0
  assertion deduction.net_computable_income = $0

scope Test_GenericExpense_General_Rate_At_One_Cent:
  # Frontera del umbral $0 en `$0.01`: el 7 por ciento de un céntimo es 0,0007 y redondea a cero,
  # de modo que el rendimiento computable no se minora.
  definition deduction.computable_income equals $0.01
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals false
  definition deduction.days_registered_in_special_regime equals 0
  assertion deduction.deductible_generic_expenses = $0
  assertion deduction.net_computable_income = $0.01

scope Test_GenericExpense_General_Rate_With_A_Negative_Income:
  # Clase de entrada `negative_money`: el 7 por ciento de un rendimiento computable negativo es una
  # deducción negativa, que la regla de las deducciones de ADR 003 §4.1 acota en $0.
  definition deduction.computable_income equals -$1,234.56
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals false
  definition deduction.days_registered_in_special_regime equals 0
  assertion deduction.deductible_generic_expenses = $0
  assertion deduction.net_computable_income = -$1,234.56

scope Test_GenericExpense_General_Rate_Rounding_To_The_Cent:
  # 123,45 × 7 % = 8,6415: un solo producto `money * decimal` y un solo redondeo, 8,64 (ADR 003 §3.d).
  definition deduction.computable_income equals $123.45
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals false
  definition deduction.days_registered_in_special_regime equals 0
  assertion deduction.deductible_generic_expenses = $8.64
  assertion deduction.net_computable_income = $114.81

scope Test_GenericExpense_General_Rate_Below_Ninety_Days:
  # Frontera del umbral 90 días en `89`: sin alcanzar el supuesto, rige el 7 por ciento.
  definition deduction.computable_income equals $30,000.00
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals true
  definition deduction.days_registered_in_special_regime equals 89
  assertion deduction.deductible_generic_expenses = $2,100.00
  assertion deduction.net_computable_income = $27,900.00
```

## 4. Deducción por gastos genéricos: tipo reducido del 3 por ciento y los noventa días (LGSS 308.1.c) regla 2.ª)

El 3 por ciento exige el alta al amparo de las letras b) o e) del art. 305.2 y «bastará con haber
figurado noventa días en alta»: la regla es de suficiencia, de modo que con noventa días exactos ya
opera el tipo reducido.

```catala
#[test]
declaration scope Test_GenericExpense_Reduced_Rate_At_Exactly_Ninety_Days:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

#[test]
declaration scope Test_GenericExpense_Reduced_Rate_Above_Ninety_Days:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

#[test]
declaration scope Test_GenericExpense_Reduced_Rate_Rounding_To_The_Cent:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

#[test]
declaration scope Test_GenericExpense_Reduced_Rate_At_Zero_Income:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

#[test]
declaration scope Test_GenericExpense_Reduced_Rate_Not_For_Other_Article_305_2_Letters:
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction

```

```catala
scope Test_GenericExpense_Reduced_Rate_At_Exactly_Ninety_Days:
  # Frontera del umbral 90 días en `90`: el 3 por ciento ya se aplica.
  definition deduction.computable_income equals $30,000.00
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals true
  definition deduction.days_registered_in_special_regime equals 90
  assertion deduction.deductible_generic_expenses = $900.00
  assertion deduction.net_computable_income = $29,100.00

scope Test_GenericExpense_Reduced_Rate_Above_Ninety_Days:
  # Frontera del umbral 90 días en `91`.
  definition deduction.computable_income equals $30,000.00
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals true
  definition deduction.days_registered_in_special_regime equals 91
  assertion deduction.deductible_generic_expenses = $900.00
  assertion deduction.net_computable_income = $29,100.00

scope Test_GenericExpense_Reduced_Rate_Rounding_To_The_Cent:
  # 123,45 × 3 % = 3,7035: un solo producto y un solo redondeo, 3,70.
  definition deduction.computable_income equals $123.45
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals true
  definition deduction.days_registered_in_special_regime equals 90
  assertion deduction.deductible_generic_expenses = $3.70
  assertion deduction.net_computable_income = $119.75

scope Test_GenericExpense_Reduced_Rate_At_Zero_Income:
  definition deduction.computable_income equals $0
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals true
  definition deduction.days_registered_in_special_regime equals 90
  assertion deduction.deductible_generic_expenses = $0
  assertion deduction.net_computable_income = $0

scope Test_GenericExpense_Reduced_Rate_Not_For_Other_Article_305_2_Letters:
  # El tipo reducido es solo para las letras b) y e) del art. 305.2, aunque haya muchos días de alta.
  definition deduction.computable_income equals $30,000.00
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals false
  definition deduction.days_registered_in_special_regime equals 365
  assertion deduction.deductible_generic_expenses = $2,100.00
  assertion deduction.net_computable_income = $27,900.00
```

## 5. Promedio mensual de los rendimientos netos (LGSS 308.1.a) regla 1.ª y 308.1.c) regla 3.ª)

El promedio mensual es un único cociente compuesto en `decimal` y convertido a `money` una sola vez
(ADR 003 §3.c.1 y §3.d), con el divisor blindado con `Integer.max of (…, 1)` (ADR 003 §3.e.2).

```catala
#[test]
declaration scope Test_MonthlyAverage_Full_Year:
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

#[test]
declaration scope Test_MonthlyAverage_Single_Month:
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

#[test]
declaration scope Test_MonthlyAverage_Two_Months:
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

#[test]
declaration scope Test_MonthlyAverage_At_Zero_Income:
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

#[test]
declaration scope Test_MonthlyAverage_At_One_Cent:
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

#[test]
declaration scope Test_MonthlyAverage_Partial_Period:
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

#[test]
declaration scope Test_MonthlyAverage_Zero_Months:
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

#[test]
declaration scope Test_MonthlyAverage_Period_Not_Dividing_Evenly:
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

#[test]
declaration scope Test_MonthlyAverage_With_A_Negative_Annual_Income:
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

#[test]
declaration scope Test_MonthlyAverage_Negative_Annual_Income_And_Zero_Months:
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

```

```catala
scope Test_MonthlyAverage_Full_Year:
  # -- annual_net_computable_income: rendimiento neto anual de la regla 2.ª, tras la deducción.
  definition average.annual_net_computable_income equals $36,000.00
  definition average.months_of_the_regularised_period equals 12
  assertion average.monthly_average_net_income = $3,000.00

scope Test_MonthlyAverage_Single_Month:
  # Junto al cero, los divisores de un dígito que pide ADR 016 §6: con un mes el promedio coincide
  # con el rendimiento anual completo.
  definition average.annual_net_computable_income equals $36,000.00
  definition average.months_of_the_regularised_period equals 1
  assertion average.monthly_average_net_income = $36,000.00

scope Test_MonthlyAverage_Two_Months:
  definition average.annual_net_computable_income equals $36,000.00
  definition average.months_of_the_regularised_period equals 2
  assertion average.monthly_average_net_income = $18,000.00

scope Test_MonthlyAverage_At_Zero_Income:
  # Frontera del umbral $0 en `$0`.
  definition average.annual_net_computable_income equals $0
  definition average.months_of_the_regularised_period equals 12
  assertion average.monthly_average_net_income = $0

scope Test_MonthlyAverage_At_One_Cent:
  # Frontera del umbral $0 en `$0.01`: cero céntimos y ocho milésimas por mes redondean a cero.
  definition average.annual_net_computable_income equals $0.01
  definition average.months_of_the_regularised_period equals 12
  assertion average.monthly_average_net_income = $0

scope Test_MonthlyAverage_Partial_Period:
  # Sin alta durante todo el año el período a regularizar son tres meses (art. 308.1.c) regla 3.ª).
  definition average.annual_net_computable_income equals $10,000.00
  definition average.months_of_the_regularised_period equals 3
  assertion average.monthly_average_net_income = $3,333.33

scope Test_MonthlyAverage_Zero_Months:
  # Clase de entrada `zero_divisor`: `months_of_the_regularised_period` en 0. `Integer.max of (0, 1)`
  # es 1, así que el promedio es el rendimiento anual completo y no un cociente indefinido.
  definition average.annual_net_computable_income equals $10,000.00
  definition average.months_of_the_regularised_period equals 0
  assertion average.monthly_average_net_income = $10,000.00

scope Test_MonthlyAverage_Period_Not_Dividing_Evenly:
  # 1.000 ÷ 7 = 142,857142…: un único redondeo final a 142,86 y nunca dos redondeos encadenados.
  definition average.annual_net_computable_income equals $1,000.00
  definition average.months_of_the_regularised_period equals 7
  assertion average.monthly_average_net_income = $142.86

scope Test_MonthlyAverage_With_A_Negative_Annual_Income:
  # Clase de entrada `negative_money`: un rendimiento neto negativo se reparte con su signo.
  definition average.annual_net_computable_income equals -$1,234.56
  definition average.months_of_the_regularised_period equals 12
  assertion average.monthly_average_net_income = -$102.88

scope Test_MonthlyAverage_Negative_Annual_Income_And_Zero_Months:
  definition average.annual_net_computable_income equals -$1,234.56
  definition average.months_of_the_regularised_period equals 0
  assertion average.monthly_average_net_income = -$1,234.56
```

## 6. Los tres scopes encadenados

El recorrido completo del art. 308.1.c): rendimiento computable, deducción por gastos genéricos y
promedio mensual, con las dos entradas de un autónomo de las letras b) y e) del art. 305.2.

```catala
#[test]
declaration scope Test_Chain_Autonomous_Worker_Under_Article_305_2_B:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

#[test]
declaration scope Test_Chain_Ordinary_Autonomous_Worker:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome

```

```catala
scope Test_Chain_Autonomous_Worker_Under_Article_305_2_B:
  definition income.net_income equals $30,000.00
  definition income.social_security_and_mutual_fund_contributions equals $4,200.00
  definition income.estimation_method equals DirectEstimation
  definition income.objective_estimation_prior_net_income equals $0
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals false
  definition deduction.computable_income equals income.computable_income
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals true
  definition deduction.days_registered_in_special_regime equals 90
  definition average.annual_net_computable_income equals deduction.net_computable_income
  definition average.months_of_the_regularised_period equals 12
  assertion income.computable_income = $34,200.00
  # 34.200,00 × 3 % = 1.026,00.
  assertion deduction.deductible_generic_expenses = $1,026.00
  assertion deduction.net_computable_income = $33,174.00
  assertion average.monthly_average_net_income = $2,764.50

scope Test_Chain_Ordinary_Autonomous_Worker:
  definition income.net_income equals $30,000.00
  definition income.social_security_and_mutual_fund_contributions equals $4,200.00
  definition income.estimation_method equals DirectEstimation
  definition income.objective_estimation_prior_net_income equals $0
  definition income.agricultural_forestry_or_livestock_minimisation equals $0
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition income.income_imputed_by_entity_in_income_attribution equals false
  definition deduction.computable_income equals income.computable_income
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals false
  definition deduction.days_registered_in_special_regime equals 0
  definition average.annual_net_computable_income equals deduction.net_computable_income
  definition average.months_of_the_regularised_period equals 12
  assertion income.computable_income = $34,200.00
  # 34.200,00 × 7 % = 2.394,00.
  assertion deduction.deductible_generic_expenses = $2,394.00
  assertion deduction.net_computable_income = $31,806.00
  assertion average.monthly_average_net_income = $2,650.50
```
