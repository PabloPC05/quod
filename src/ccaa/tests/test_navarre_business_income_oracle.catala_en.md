> Using Navarre_business_income

# Tests (Oracle) — W2-NA-14 Navarra

Oráculo ciego calculado desde el texto fijado y la spec congelada.

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA14_Threshold_1:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_Oracle_Navarre_W2NA14_Threshold_1:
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
  # Art. 34.6.a): 30 % sobre rendimientos íntegros admisibles, hasta 300.000 euros; el exceso no recibe reducción.
  assertion result.net_business_income = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA14_Threshold_2:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_Oracle_Navarre_W2NA14_Threshold_2:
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
  # Art. 34.6.a): 30 % sobre rendimientos íntegros admisibles, hasta 300.000 euros; el exceso no recibe reducción.
  assertion result.net_business_income = $209,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA14_Threshold_3:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_Oracle_Navarre_W2NA14_Threshold_3:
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
  # Art. 34.6.a): 30 % sobre rendimientos íntegros admisibles, hasta 300.000 euros; el exceso no recibe reducción.
  assertion result.net_business_income = $210,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA14_Threshold_4:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_Oracle_Navarre_W2NA14_Threshold_4:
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
  # Art. 34.6.a): 30 % sobre rendimientos íntegros admisibles, hasta 300.000 euros; el exceso no recibe reducción.
  assertion result.net_business_income = $210,000.01
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA14_NegativeMoney:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_Oracle_Navarre_W2NA14_NegativeMoney:
  definition result.business_income_amount equals -$100.01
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
  # Entrada de dinero negativa preservada; art. 34 neto menos gastos.
  assertion result.business_income_before_reduction = -$100.01
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA14_ZeroGenerationDivisor:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_Oracle_Navarre_W2NA14_ZeroGenerationDivisor:
  definition result.business_income_amount equals $100.00
  definition result.is_real_estate_rental_activity equals false
  definition result.rental_with_full_time_employee equals false
  definition result.employee_is_spouse_or_third_degree_relative equals false
  definition result.deductible_expenses equals $0.00
  definition result.generation_period_years equals 0.0
  definition result.gross_income_of_irregular_income equals $100.00
  definition result.net_business_income_attributable_to_irregular_income equals $100.00
  definition result.activity_regularly_obtains_irregular_income equals false
  definition result.income_collected_in_installments equals false
  definition result.forest_cutting_period_years equals 0
  definition result.is_forestry_activity equals false
  # Período cero no satisface «superior a dos años»; no hay división entre cero.
  assertion result.net_business_income = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA14_EligibleNetPortion:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_Oracle_Navarre_W2NA14_EligibleNetPortion:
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
  # Art. 34.6.a): 300.000 / 400.000 limita la porción neta elegible de 100.000; reducción 22.500.
  assertion result.net_business_income = $477,500.00
```

```catala
#[test]
declaration scope Test_NA14_Rental_Employee_Qualification_Oracle:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_NA14_Rental_Employee_Qualification_Oracle:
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
declaration scope Test_NA14_Rental_Employee_Relative_Disqualified_Oracle:
  output result scope Navarre_business_income.NavarreBusinessIncome
scope Test_NA14_Rental_Employee_Relative_Disqualified_Oracle:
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
