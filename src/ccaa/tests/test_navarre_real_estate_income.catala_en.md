> Module Test_Navarre_real_estate_income
> Using Navarre_real_estate_income

# Tests de frontera — W2-NA-10

```catala
#[test]
declaration scope Test_NA10_Irregular_Cap_Zero:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome

scope Test_NA10_Irregular_Cap_Zero:
  definition result.rent_amount equals $400,000.00
  definition result.amounts_paid_by_tenant equals $0
  definition result.vat_amount equals $0
  definition result.necessary_expenses equals $0
  definition result.depreciation equals $0
  definition result.excess_expenses_from_prior_years equals $0
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $400,000.00
  assertion result.net_real_estate_income = $400,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00

#[test]
declaration scope Test_NA10_Irregular_Cap_Below:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome

scope Test_NA10_Irregular_Cap_Below:
  definition result.rent_amount equals $400,000.00
  definition result.amounts_paid_by_tenant equals $0
  definition result.vat_amount equals $0
  definition result.necessary_expenses equals $0
  definition result.depreciation equals $0
  definition result.excess_expenses_from_prior_years equals $0
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $299,999.99
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $400,000.00
  assertion result.net_real_estate_income = $310,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00

#[test]
declaration scope Test_NA10_Irregular_Cap_At:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome

scope Test_NA10_Irregular_Cap_At:
  definition result.rent_amount equals $400,000.00
  definition result.amounts_paid_by_tenant equals $0
  definition result.vat_amount equals $0
  definition result.necessary_expenses equals $0
  definition result.depreciation equals $0
  definition result.excess_expenses_from_prior_years equals $0
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $300,000.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $400,000.00
  assertion result.net_real_estate_income = $310,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00

#[test]
declaration scope Test_NA10_Irregular_Cap_Above:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome

scope Test_NA10_Irregular_Cap_Above:
  definition result.rent_amount equals $400,000.00
  definition result.amounts_paid_by_tenant equals $0
  definition result.vat_amount equals $0
  definition result.necessary_expenses equals $0
  definition result.depreciation equals $0
  definition result.excess_expenses_from_prior_years equals $0
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $300,000.01
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0
  definition result.related_party_degree equals 4
  assertion result.gross_rental_income = $400,000.00
  assertion result.net_real_estate_income = $310,000.00
  assertion result.excess_expenses_to_carry_forward = $0.00

#[test]
declaration scope Test_NA10_Negative_Excess_Expense:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome

scope Test_NA10_Negative_Excess_Expense:
  definition result.rent_amount equals $400,000.00
  definition result.amounts_paid_by_tenant equals $0
  definition result.vat_amount equals $0
  definition result.necessary_expenses equals $450,000.00
  definition result.depreciation equals $0
  definition result.excess_expenses_from_prior_years equals $0
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0
  definition result.related_party_degree equals 4
  assertion result.net_real_estate_income = $0.00
  assertion result.excess_expenses_to_carry_forward = $50,000.00```

```catala
#[test]
declaration scope Test_NA10_Negative_Expense:
  output result scope Navarre_real_estate_income.NavarreRealEstateIncome

scope Test_NA10_Negative_Expense:
  # Clase negative_money: un gasto negativo no reduce el rendimiento neto.
  definition result.rent_amount equals $400,000.00
  definition result.amounts_paid_by_tenant equals $0
  definition result.vat_amount equals $0
  definition result.necessary_expenses equals -$1.00
  definition result.depreciation equals $0
  definition result.excess_expenses_from_prior_years equals $0
  definition result.housing_intermediated_by_public_company equals false
  definition result.tensioned_residential_market_zone equals false
  definition result.permanent_housing_lease equals false
  definition result.irregular_rental_income equals $0.00
  definition result.income_collected_in_installments equals false
  definition result.usufruct_value_for_inheritance_tax equals $0
  definition result.related_party_degree equals 4
  assertion result.net_real_estate_income = $400,000.00
```
