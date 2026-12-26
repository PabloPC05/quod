> Using Navarre_business_estimation

# Tests de frontera — W2-NA-15. Estimación directa simplificada y especial (arts. 35 y 36)

Se cubren los umbrales monetarios declarados en la spec: `$4,500.00`, `$500.00`, `$600,000.00`, `$350,000.00` y `$250,000.00`, con `u-0.01`, `u` y `u+0.01`. Los casos negativos cubren `negative_money`; se prueba el 45 % específico del transporte y la subvención integrada sin reducción.

```catala
#[test]
declaration scope Test_W2NA15_mutualidad_premiums_U_Menos:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_mutualidad_premiums_U_Menos:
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
  assertion result.deductible_business_expenses = $4,499.99
```

```catala
#[test]
declaration scope Test_W2NA15_mutualidad_premiums_U:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_mutualidad_premiums_U:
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
  assertion result.deductible_business_expenses = $4,500.00
```

```catala
#[test]
declaration scope Test_W2NA15_mutualidad_premiums_U_Mas:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_mutualidad_premiums_U_Mas:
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
  assertion result.deductible_business_expenses = $4,500.00
```

```catala
#[test]
declaration scope Test_W2NA15_health_insurance_premium_U_Menos:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_health_insurance_premium_U_Menos:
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
  assertion result.deductible_business_expenses = $499.99
```

```catala
#[test]
declaration scope Test_W2NA15_health_insurance_premium_U:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_health_insurance_premium_U:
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
  assertion result.deductible_business_expenses = $500.00
```

```catala
#[test]
declaration scope Test_W2NA15_health_insurance_premium_U_Mas:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_health_insurance_premium_U_Mas:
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
  assertion result.deductible_business_expenses = $500.00
```

```catala
#[test]
declaration scope Test_W2NA15_600000_U_Menos:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_600000_U_Menos:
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
  assertion result.reduction_rate = 0.05
```

```catala
#[test]
declaration scope Test_W2NA15_600000_U:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_600000_U:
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
  assertion result.reduction_rate = 0.05
```

```catala
#[test]
declaration scope Test_W2NA15_600000_U_Mas:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_600000_U_Mas:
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
  assertion result.reduction_rate = 0.0
```

```catala
#[test]
declaration scope Test_W2NA15_350000_U_Menos:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_350000_U_Menos:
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
  assertion result.reduction_rate = 0.35
```

```catala
#[test]
declaration scope Test_W2NA15_350000_U:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_350000_U:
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
  assertion result.reduction_rate = 0.35
```

```catala
#[test]
declaration scope Test_W2NA15_350000_U_Mas:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_350000_U_Mas:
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
  assertion result.reduction_rate = 0.0
```

```catala
#[test]
declaration scope Test_W2NA15_250000_U_Menos:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_250000_U_Menos:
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
  assertion result.reduction_rate = 0.45
```

```catala
#[test]
declaration scope Test_W2NA15_250000_U:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_250000_U:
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
  assertion result.reduction_rate = 0.45
```

```catala
#[test]
declaration scope Test_W2NA15_250000_U_Mas:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_250000_U_Mas:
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
  assertion result.reduction_rate = 0.0
```

```catala
#[test]
declaration scope Test_W2NA15_Simplificada_Y_Subvencion:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_Simplificada_Y_Subvencion:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals true
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $200.00
  assertion result.net_business_income = $960.00
```

```catala
#[test]
declaration scope Test_W2NA15_Transporte:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_Transporte:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals true
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals true
  definition result.non_exempt_subsidies equals $0.00
  assertion result.reduction_rate = 0.45
  assertion result.net_business_income = $550.00
```

```catala
#[test]
declaration scope Test_W2NA15_Negative_Money:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_Negative_Money:
  definition result.mutualidad_premiums equals -$100.00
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
  assertion result.deductible_business_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W2NA15_Zero_Mutualidad:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_Zero_Mutualidad:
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
  assertion result.deductible_business_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W2NA15_Zero_Seguro:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_Zero_Seguro:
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
  assertion result.deductible_business_expenses = $0.00
```

```catala
#[test]
declaration scope Test_W2NA15_Zero_Turnover_600000:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_Zero_Turnover_600000:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals true
  definition result.special_modality_eligible_activity equals false
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  assertion result.reduction_rate = 0.05
```

```catala
#[test]
declaration scope Test_W2NA15_Zero_Turnover_350000:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_Zero_Turnover_350000:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals true
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals false
  definition result.non_exempt_subsidies equals $0.00
  assertion result.reduction_rate = 0.35
```

```catala
#[test]
declaration scope Test_W2NA15_Zero_Turnover_250000:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome

scope Test_W2NA15_Zero_Turnover_250000:
  definition result.mutualidad_premiums equals $0.00
  definition result.hospitality_and_travel_expenses equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.insured_person_has_disability equals false
  definition result.net_turnover_previous_year equals $0.00
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals true
  definition result.activity_volume_of_income equals $1,000.00
  definition result.positive_net_income equals $1,000.00
  definition result.activity_is_transport_of_goods equals true
  definition result.non_exempt_subsidies equals $0.00
  assertion result.reduction_rate = 0.45
```

```catala
#[test]
declaration scope Test_W2NA15_Tope_Hosteleria_Volumen_Actividad:
  output result scope Navarre_business_estimation.NavarreBusinessNetIncome
scope Test_W2NA15_Tope_Hosteleria_Volumen_Actividad:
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
  # Art. 35.1.4.ª: el límite es el 5 % del volumen de ingresos (500), que reduce el rendimiento.
  assertion result.deductible_business_expenses = $500.00
  assertion result.net_business_income = $1,500.00
```
