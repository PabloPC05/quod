> Using Navarre_business_income

# Tests de frontera — W2-NA-14. Actividades económicas (arts. 33 y 34)

Se prueban `$300,000.00` en `u-0.01`, `u` y `u+0.01`. La serie forestal cubre los cortes inclusivos de 15 y 70 años y el 65 % a partir de 71; el período de generación 2/3 y el divisor cero ejercitan el otro supuesto. Los importes negativos cubren `negative_money`.

```catala
#[test]
declaration scope Test_W2NA14_Cap_U_Menos_Un_Centimo:
  output result scope Navarre_business_income.NavarreBusinessIncome

scope Test_W2NA14_Cap_U_Menos_Un_Centimo:
  definition result.business_income_amount equals $299,999.99
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 3.0
  definition result.gross_income_of_irregular_income equals $299,999.99
  definition result.net_business_income_attributable_to_irregular_income equals $299,999.99
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  assertion result.business_income_before_reduction = $299,999.99
  assertion result.net_business_income = $209,999.99
```

```catala
#[test]
declaration scope Test_W2NA14_Cap_U:
  output result scope Navarre_business_income.NavarreBusinessIncome

scope Test_W2NA14_Cap_U:
  definition result.business_income_amount equals $300,000.00
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 3.0
  definition result.gross_income_of_irregular_income equals $300,000.00
  definition result.net_business_income_attributable_to_irregular_income equals $300,000.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  assertion result.business_income_before_reduction = $300,000.00
  assertion result.net_business_income = $210,000.00
```

```catala
#[test]
declaration scope Test_W2NA14_Cap_U_Mas_Un_Centimo:
  output result scope Navarre_business_income.NavarreBusinessIncome

scope Test_W2NA14_Cap_U_Mas_Un_Centimo:
  definition result.business_income_amount equals $300,000.01
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 3.0
  definition result.gross_income_of_irregular_income equals $300,000.01
  definition result.net_business_income_attributable_to_irregular_income equals $300,000.01
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  assertion result.business_income_before_reduction = $300,000.01
  assertion result.net_business_income = $210,000.01
```

```catala
#[test]
declaration scope Test_W2NA14_Generacion_Dos_Anos:
  output result scope Navarre_business_income.NavarreBusinessIncome

scope Test_W2NA14_Generacion_Dos_Anos:
  definition result.business_income_amount equals $100.00
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 2.0
  definition result.gross_income_of_irregular_income equals $100.00
  definition result.net_business_income_attributable_to_irregular_income equals $100.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  assertion result.net_business_income = $100.00
```

```catala
#[test]
declaration scope Test_W2NA14_Generacion_Tres_Anos:
  output result scope Navarre_business_income.NavarreBusinessIncome

scope Test_W2NA14_Generacion_Tres_Anos:
  definition result.business_income_amount equals $100.00
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 3.0
  definition result.gross_income_of_irregular_income equals $100.00
  definition result.net_business_income_attributable_to_irregular_income equals $100.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  assertion result.net_business_income = $70.00
```

```catala
#[test]
declaration scope Test_W2NA14_Corte_15_Anos:
  output result scope Navarre_business_income.NavarreBusinessIncome

scope Test_W2NA14_Corte_15_Anos:
  definition result.business_income_amount equals $100.00
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 15.0
  definition result.gross_income_of_irregular_income equals $100.00
  definition result.net_business_income_attributable_to_irregular_income equals $100.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 15
  definition result.is_forestry_activity equals true
  assertion result.net_business_income = $45.00
```

```catala
#[test]
declaration scope Test_W2NA14_Corte_70_Anos:
  output result scope Navarre_business_income.NavarreBusinessIncome

scope Test_W2NA14_Corte_70_Anos:
  definition result.business_income_amount equals $100.00
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 70.0
  definition result.gross_income_of_irregular_income equals $100.00
  definition result.net_business_income_attributable_to_irregular_income equals $100.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 70
  definition result.is_forestry_activity equals true
  assertion result.net_business_income = $45.00
```

```catala
#[test]
declaration scope Test_W2NA14_Corte_71_Anos:
  output result scope Navarre_business_income.NavarreBusinessIncome

scope Test_W2NA14_Corte_71_Anos:
  definition result.business_income_amount equals $100.00
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 71.0
  definition result.gross_income_of_irregular_income equals $100.00
  definition result.net_business_income_attributable_to_irregular_income equals $100.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 71
  definition result.is_forestry_activity equals true
  assertion result.net_business_income = $35.00
```

```catala
#[test]
declaration scope Test_W2NA14_Negative_Money_And_Zero_Divisor:
  output result scope Navarre_business_income.NavarreBusinessIncome

scope Test_W2NA14_Negative_Money_And_Zero_Divisor:
  definition result.business_income_amount equals -$100.00
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 0.0
  definition result.gross_income_of_irregular_income equals $0.00
  definition result.net_business_income_attributable_to_irregular_income equals $0.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  assertion result.net_business_income = -$100.00
```

```catala
#[test]
declaration scope Test_W2NA14_Cap_Base_Cero:
  output result scope Navarre_business_income.NavarreBusinessIncome

scope Test_W2NA14_Cap_Base_Cero:
  definition result.business_income_amount equals $0.00
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 3.0
  definition result.gross_income_of_irregular_income equals $0.00
  definition result.net_business_income_attributable_to_irregular_income equals $0.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  assertion result.business_income_before_reduction = $0.00
  assertion result.net_business_income = $0.00
```

```catala
#[test]
declaration scope Test_W2NA14_Reduccion_Solo_Porcion_Neta_Elegible:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_W2NA14_Reduccion_Solo_Porcion_Neta_Elegible:
  definition result.business_income_amount equals $500,000.00
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 3.0
  definition result.gross_income_of_irregular_income equals $400,000.00
  definition result.net_business_income_attributable_to_irregular_income equals $100,000.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  assertion result.business_income_before_reduction = $500,000.00
  # El 30 % afecta solo a 75.000 de la porción neta elegible de 100.000.
  assertion result.net_business_income = $477,500.00
```

```catala
#[test]
declaration scope Test_NA14_Rental_Employee_Qualification:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_NA14_Rental_Employee_Qualification:
  definition result.business_income_amount equals $1,000.00
  definition result.is_real_estate_rental_activity equals true
  definition result.rental_with_full_time_employee equals true
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 1.0
  definition result.gross_income_of_irregular_income equals $0.00
  definition result.net_business_income_attributable_to_irregular_income equals $0.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  assertion result.business_income_before_reduction = $1,000.00
```

```catala
#[test]
declaration scope Test_NA14_Rental_Employee_Relative_Disqualified:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_NA14_Rental_Employee_Relative_Disqualified:
  definition result.business_income_amount equals $1,000.00
  definition result.is_real_estate_rental_activity equals true
  definition result.rental_with_full_time_employee equals true
  definition result.employee_is_spouse_or_third_degree_relative equals true
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 1.0
  definition result.gross_income_of_irregular_income equals $0.00
  definition result.net_business_income_attributable_to_irregular_income equals $0.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  assertion result.business_income_before_reduction = $0.00
  assertion result.net_business_income = $0.00
```
