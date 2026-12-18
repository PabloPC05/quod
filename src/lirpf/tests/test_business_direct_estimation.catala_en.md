> Using Business_direct_estimation

# Tests de frontera — W1-06, actividades económicas en estimación directa

`DirectEstimationEligibility` (arts. 27, 30.1 LIRPF y 27 a 29 RIRPF), `SimplifiedDirectExpenses`
(art. 30, regla 2.ª RIRPF con el tope del art. 30.2.4.ª LIRPF) y `DirectBusinessNetIncome`
(arts. 28 y 30.2 LIRPF). Cada umbral del texto legal lleva los cuatro puntos de frontera
`0`, `u - 0,01`, `u` y `u + 0,01`: el límite del importe neto de la cifra de negocios de
600.000 € y los umbrales de 0 € y 2.000 € de la minoración de provisiones y gastos de difícil
justificación. Las fronteras se prueban sobre la magnitud que el precepto compara: el importe
neto de la cifra de negocios en la elegibilidad, el rendimiento neto previo en la minoración y
el propio rendimiento neto en el resultado de la actividad.

## 1. Límite del importe neto de la cifra de negocios: 600.000 € (art. 28.1.b) RIRPF)

Fronteras: 0 €, 599.999,99 €, 600.000,00 € y 600.000,01 €. El valor exacto sigue dentro de la
modalidad simplificada porque el precepto exige que el importe «no supere» el umbral.

```catala
#[test]
declaration scope Test_Eligibility_Turnover_Zero:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

#[test]
declaration scope Test_Eligibility_Turnover_Below_Limit_By_Cent:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

#[test]
declaration scope Test_Eligibility_Turnover_At_Limit:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

#[test]
declaration scope Test_Eligibility_Turnover_Above_Limit_By_Cent:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

#[test]
declaration scope Test_Eligibility_Leasing_Without_Employee:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

#[test]
declaration scope Test_Eligibility_Leasing_With_Employee:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

#[test]
declaration scope Test_Eligibility_Ordinary_Activity:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

#[test]
declaration scope Test_Eligibility_Objective_Estimation:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

#[test]
declaration scope Test_Eligibility_Renunciation:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

#[test]
declaration scope Test_Eligibility_Normal_Modality_Any_Activity:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

#[test]
declaration scope Test_Eligibility_All_Exclusion_Causes:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility

```

```catala
scope Test_Eligibility_Turnover_Zero:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $0
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals false
  assertion eligibility.simplified_modality_applies = true
  assertion eligibility.direct_estimation_modality = Simplified
  assertion eligibility.business_income_applies = true
  assertion eligibility.real_estate_leasing_is_economic_activity = false

scope Test_Eligibility_Turnover_Below_Limit_By_Cent:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $599,999.99
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals false
  assertion eligibility.simplified_modality_applies = true
  assertion eligibility.direct_estimation_modality = Simplified
  assertion eligibility.business_income_applies = true
  assertion eligibility.real_estate_leasing_is_economic_activity = false

scope Test_Eligibility_Turnover_At_Limit:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $600,000.00
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals false
  assertion eligibility.simplified_modality_applies = true
  assertion eligibility.direct_estimation_modality = Simplified
  assertion eligibility.business_income_applies = true
  assertion eligibility.real_estate_leasing_is_economic_activity = false

scope Test_Eligibility_Turnover_Above_Limit_By_Cent:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $600,000.01
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals false
  assertion eligibility.simplified_modality_applies = false
  assertion eligibility.direct_estimation_modality = Normal
  assertion eligibility.estimation_method = DirectNormal
  assertion eligibility.business_income_applies = true
  assertion eligibility.real_estate_leasing_is_economic_activity = false

scope Test_Eligibility_Leasing_Without_Employee:
  definition eligibility.real_estate_leasing equals true
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $10,000.00
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals false
  assertion eligibility.business_income_applies = false
  assertion eligibility.real_estate_leasing_is_economic_activity = false

scope Test_Eligibility_Leasing_With_Employee:
  definition eligibility.real_estate_leasing equals true
  definition eligibility.full_time_employee_for_leasing equals true
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $10,000.00
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals false
  assertion eligibility.business_income_applies = true
  assertion eligibility.real_estate_leasing_is_economic_activity = true

scope Test_Eligibility_Ordinary_Activity:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $10,000.00
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals false
  assertion eligibility.simplified_modality_applies = true
  assertion eligibility.direct_estimation_modality = Simplified
  assertion eligibility.estimation_method = DirectSimplified
  assertion eligibility.business_income_applies = true
  assertion eligibility.real_estate_leasing_is_economic_activity = false

scope Test_Eligibility_Objective_Estimation:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals true
  definition eligibility.net_turnover_previous_year equals $10,000.00
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals false
  assertion eligibility.simplified_modality_applies = false
  assertion eligibility.direct_estimation_modality = Normal
  # Art. 27.1 LIRPF: la estimación objetiva no es una modalidad de la directa, así que el
  # método no puede quedar en `Normal` aunque el art. 30.1 no tenga modalidad que aplicar.
  assertion eligibility.estimation_method = Objective
  assertion eligibility.business_income_applies = true
  assertion eligibility.real_estate_leasing_is_economic_activity = false

scope Test_Eligibility_Renunciation:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $10,000.00
  definition eligibility.renounces_simplified_modality equals true
  definition eligibility.normal_modality_used_for_any_activity equals false
  assertion eligibility.simplified_modality_applies = false
  assertion eligibility.direct_estimation_modality = Normal
  assertion eligibility.business_income_applies = true
  assertion eligibility.real_estate_leasing_is_economic_activity = false

scope Test_Eligibility_Normal_Modality_Any_Activity:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $10,000.00
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals true
  assertion eligibility.simplified_modality_applies = false
  assertion eligibility.direct_estimation_modality = Normal
  assertion eligibility.business_income_applies = true
  assertion eligibility.real_estate_leasing_is_economic_activity = false

scope Test_Eligibility_All_Exclusion_Causes:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals true
  definition eligibility.net_turnover_previous_year equals $600,000.01
  definition eligibility.renounces_simplified_modality equals true
  definition eligibility.normal_modality_used_for_any_activity equals true
  assertion eligibility.simplified_modality_applies = false
  assertion eligibility.direct_estimation_modality = Normal
  assertion eligibility.business_income_applies = true
  assertion eligibility.real_estate_leasing_is_economic_activity = false

```

Los dos casos de arrendamiento no afirman nada sobre la modalidad: con `business_income_applies = false` la modalidad simplificada no se usa, tal como
documenta la precondición del módulo.

El último caso acumula las tres causas de exclusión del art. 28.1 RIRPF a la vez: las tres
`exception` del mismo `label` coinciden en el mismo efecto y no hay `Conflict`.

## 2. Minoración de provisiones deducibles y gastos de difícil justificación (art. 30 RIRPF)

Frontera inferior: 0 € de rendimiento neto previo, con -0,01 € y 0,01 € de resultado de la
minoración. Frontera superior: 2.000 € de minoración, que corresponde a 40.000,00 € de
rendimiento neto previo porque el 5 por ciento se aplica antes del tope.

```catala
#[test]
declaration scope Test_Expenses_Zero_Net_Income:
  output expenses scope Business_direct_estimation.SimplifiedDirectExpenses

#[test]
declaration scope Test_Expenses_Negative_Net_Income_By_Cent:
  output expenses scope Business_direct_estimation.SimplifiedDirectExpenses

#[test]
declaration scope Test_Expenses_First_Cent:
  output expenses scope Business_direct_estimation.SimplifiedDirectExpenses

#[test]
declaration scope Test_Expenses_Below_Cap_By_Cent:
  output expenses scope Business_direct_estimation.SimplifiedDirectExpenses

#[test]
declaration scope Test_Expenses_At_Cap:
  output expenses scope Business_direct_estimation.SimplifiedDirectExpenses

#[test]
declaration scope Test_Expenses_Above_Cap_By_Cent:
  output expenses scope Business_direct_estimation.SimplifiedDirectExpenses

#[test]
declaration scope Test_Expenses_Art_26_1_Option:
  output expenses scope Business_direct_estimation.SimplifiedDirectExpenses

```

```catala
scope Test_Expenses_Zero_Net_Income:
  definition expenses.net_income_before_provisions equals $0
  definition expenses.opts_for_art_26_1_reduction equals false
  assertion expenses.provisions_and_hard_to_justify_expenses = $0.00

scope Test_Expenses_Negative_Net_Income_By_Cent:
  definition expenses.net_income_before_provisions equals -$0.01
  definition expenses.opts_for_art_26_1_reduction equals false
  assertion expenses.provisions_and_hard_to_justify_expenses = $0.00

scope Test_Expenses_First_Cent:
  definition expenses.net_income_before_provisions equals $0.20
  definition expenses.opts_for_art_26_1_reduction equals false
  assertion expenses.provisions_and_hard_to_justify_expenses = $0.01

scope Test_Expenses_Below_Cap_By_Cent:
  definition expenses.net_income_before_provisions equals $39,999.80
  definition expenses.opts_for_art_26_1_reduction equals false
  assertion expenses.provisions_and_hard_to_justify_expenses = $1,999.99

scope Test_Expenses_At_Cap:
  definition expenses.net_income_before_provisions equals $40,000.00
  definition expenses.opts_for_art_26_1_reduction equals false
  assertion expenses.provisions_and_hard_to_justify_expenses = $2,000.00

scope Test_Expenses_Above_Cap_By_Cent:
  # u+0,01 del tope del art. 30.2.4.ª LIRPF: el 5 por ciento de 40.000,20 euros
  # es $2,000.01, un céntimo por encima de los 2.000 euros anuales, así que la
  # minoración se queda en el tope.
  definition expenses.net_income_before_provisions equals $40,000.20
  definition expenses.opts_for_art_26_1_reduction equals false
  assertion expenses.five_percent_of_net_income = $2,000.01
  assertion expenses.provisions_and_hard_to_justify_expenses = $2,000.00

scope Test_Expenses_Art_26_1_Option:
  definition expenses.net_income_before_provisions equals $40,000.00
  definition expenses.opts_for_art_26_1_reduction equals true
  assertion expenses.provisions_and_hard_to_justify_expenses = $0.00

```

## 3. Rendimiento neto de la actividad (arts. 28 y 30.2 LIRPF)

`DirectBusinessNetIncome` compone `SimplifiedDirectExpenses` como subscope, así que estas
pruebas ejercitan la cadena completa del módulo.

```catala
#[test]
declaration scope Test_Net_Income_Normal_Modality:
  output net scope Business_direct_estimation.DirectBusinessNetIncome

#[test]
declaration scope Test_Net_Income_Simplified_Modality:
  output net scope Business_direct_estimation.DirectBusinessNetIncome

#[test]
declaration scope Test_Net_Income_Simplified_Capped:
  output net scope Business_direct_estimation.DirectBusinessNetIncome

#[test]
declaration scope Test_Net_Income_Zero:
  output net scope Business_direct_estimation.DirectBusinessNetIncome

#[test]
declaration scope Test_Net_Income_Negative_By_Cent:
  output net scope Business_direct_estimation.DirectBusinessNetIncome

#[test]
declaration scope Test_Net_Income_Simplified_Art_26_1_Option:
  output net scope Business_direct_estimation.DirectBusinessNetIncome

```

```catala
scope Test_Net_Income_Normal_Modality:
  definition net.gross_business_income equals $50,000.00
  definition net.deductible_business_expenses equals $20,000.00
  definition net.simplified_modality_applies equals false
  definition net.opts_for_art_26_1_reduction equals false
  assertion net.direct_business_net_income = $30,000.00

scope Test_Net_Income_Simplified_Modality:
  definition net.gross_business_income equals $50,000.00
  definition net.deductible_business_expenses equals $20,000.00
  definition net.simplified_modality_applies equals true
  definition net.opts_for_art_26_1_reduction equals false
  assertion net.direct_business_net_income = $28,500.00

scope Test_Net_Income_Simplified_Capped:
  definition net.gross_business_income equals $100,000.00
  definition net.deductible_business_expenses equals $20,000.00
  definition net.simplified_modality_applies equals true
  definition net.opts_for_art_26_1_reduction equals false
  assertion net.direct_business_net_income = $78,000.00

scope Test_Net_Income_Zero:
  definition net.gross_business_income equals $1,000.00
  definition net.deductible_business_expenses equals $1,000.00
  definition net.simplified_modality_applies equals true
  definition net.opts_for_art_26_1_reduction equals false
  assertion net.direct_business_net_income = $0.00

scope Test_Net_Income_Negative_By_Cent:
  definition net.gross_business_income equals $999.99
  definition net.deductible_business_expenses equals $1,000.00
  definition net.simplified_modality_applies equals true
  definition net.opts_for_art_26_1_reduction equals false
  assertion net.direct_business_net_income = -$0.01

scope Test_Net_Income_Simplified_Art_26_1_Option:
  definition net.gross_business_income equals $50,000.00
  definition net.deductible_business_expenses equals $20,000.00
  definition net.simplified_modality_applies equals true
  definition net.opts_for_art_26_1_reduction equals true
  assertion net.direct_business_net_income = $30,000.00

```

## 4. Cadena elegibilidad → rendimiento neto

La modalidad que decide `DirectEstimationEligibility` alimenta el cálculo del rendimiento neto:
con el importe neto de la cifra de negocios en el límite exacto la minoración se aplica; un
céntimo por encima, la modalidad es la normal y no hay minoración.

```catala
#[test]
declaration scope Test_Chain_Simplified_At_Turnover_Limit:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility
  output net scope Business_direct_estimation.DirectBusinessNetIncome

#[test]
declaration scope Test_Chain_Normal_Above_Turnover_Limit:
  output eligibility scope Business_direct_estimation.DirectEstimationEligibility
  output net scope Business_direct_estimation.DirectBusinessNetIncome

```

```catala
scope Test_Chain_Simplified_At_Turnover_Limit:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $600,000.00
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals false
  definition net.gross_business_income equals $50,000.00
  definition net.deductible_business_expenses equals $20,000.00
  definition net.simplified_modality_applies equals eligibility.simplified_modality_applies
  definition net.opts_for_art_26_1_reduction equals false
  assertion eligibility.simplified_modality_applies = true
  assertion net.direct_business_net_income = $28,500.00

scope Test_Chain_Normal_Above_Turnover_Limit:
  definition eligibility.real_estate_leasing equals false
  definition eligibility.full_time_employee_for_leasing equals false
  definition eligibility.objectively_estimated equals false
  definition eligibility.net_turnover_previous_year equals $600,000.01
  definition eligibility.renounces_simplified_modality equals false
  definition eligibility.normal_modality_used_for_any_activity equals false
  definition net.gross_business_income equals $50,000.00
  definition net.deductible_business_expenses equals $20,000.00
  definition net.simplified_modality_applies equals eligibility.simplified_modality_applies
  definition net.opts_for_art_26_1_reduction equals false
  assertion eligibility.simplified_modality_applies = false
  assertion net.direct_business_net_income = $30,000.00

```
