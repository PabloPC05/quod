> Using Navarre_business_estimation

# Tests (Oracle) — W2-NA-15 Navarra

Oráculo ciego calculado desde el texto fijado y la spec congelada.

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T1_Below:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T1_Below:
  definition result.mutualidad_premiums equals $4,499.99
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.deductible_business_expenses = $4,499.99
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T1_At:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T1_At:
  definition result.mutualidad_premiums equals $4,500.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.deductible_business_expenses = $4,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T1_Above:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T1_Above:
  definition result.mutualidad_premiums equals $4,500.01
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.deductible_business_expenses = $4,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T2_Below:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T2_Below:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $599,999.99
  definition result.simplified_modality_eligible_activity equals true
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.reduction_rate = 0.05
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T2_At:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T2_At:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $600,000.00
  definition result.simplified_modality_eligible_activity equals true
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.reduction_rate = 0.05
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T2_Above:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T2_Above:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $600,000.01
  definition result.simplified_modality_eligible_activity equals true
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.reduction_rate = 0.0
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T3_Below:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T3_Below:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $349,999.99
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals true
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.reduction_rate = 0.35
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T3_At:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T3_At:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $350,000.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals true
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.reduction_rate = 0.35
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T3_Above:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T3_Above:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $350,000.01
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals true
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.reduction_rate = 0.0
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T4_Below:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T4_Below:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $249,999.99
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals true
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals true
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.reduction_rate = 0.45
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T4_At:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T4_At:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $250,000.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals true
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals true
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.reduction_rate = 0.45
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T4_Above:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T4_Above:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $250,000.01
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals true
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals true
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.reduction_rate = 0.0
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T5_Below:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T5_Below:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $499.99
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.deductible_business_expenses = $499.99
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T5_At:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T5_At:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $500.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.deductible_business_expenses = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T5_Above:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T5_Above:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $500.01
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Arts. 35 y 36: punto de frontera del importe legal declarado.
  assertion result.deductible_business_expenses = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T1_Zero:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T1_Zero:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Caso cero del campo umbral declarado.
  assertion result.deductible_business_expenses = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T2_Zero:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T2_Zero:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Caso cero del campo umbral declarado.
  assertion result.deductible_business_expenses = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T3_Zero:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T3_Zero:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Caso cero del campo umbral declarado.
  assertion result.deductible_business_expenses = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T4_Zero:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T4_Zero:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Caso cero del campo umbral declarado.
  assertion result.deductible_business_expenses = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_T5_Zero:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_T5_Zero:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Caso cero del campo umbral declarado.
  assertion result.deductible_business_expenses = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_NegativeMoney:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_NegativeMoney:
  definition result.mutualidad_premiums equals -$1.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals -$100.00
  definition result.positive_net_income equals -$100.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Las magnitudes monetarias negativas se conservan; no se aplica modalidad por flags falsos.
  assertion result.net_business_income = -$100.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA15_ActivityVolumeExpenseCap:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_Oracle_Navarre_W2NA15_ActivityVolumeExpenseCap:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $1,000.00
  definition result.activity_volume_of_income equals $10,000.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals false
  definition result.positive_net_income equals $2,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  # Art. 35.1.4.ª: 5 % de 10.000 limita a 500 el gasto y reduce el neto de 2.000 a 1.500.
  assertion result.deductible_business_expenses = $500.00
  assertion result.net_business_income = $1,500.00
```
