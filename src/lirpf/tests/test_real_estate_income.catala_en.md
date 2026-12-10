> Using Real_estate_income

# Tests de frontera — arts. 22, 23 y 24 LIRPF y arts. 13 a 16 RIRPF (ticket W1-04)

Cada umbral del texto legal se prueba en `u - 0.01`, `u` y `u + 0.01` sobre la magnitud que lo
activa: el 3 por ciento de la amortización, el 5 por ciento de rebaja de la renta inicial, los
tramos del 5, 10, 15 y 20 por ciento del incremento, el límite de precios de referencia y las
edades de 18 y 35 años. Los porcentajes de reducción (50, 60, 70, 80, 85, 90, 95 y 100 por
ciento) y del 15 al 40 por ciento son tipos fijados por la ley: se comprueba que la rama
correcta se activa.

## 1. `RealEstateDeductibleExpenses` — art. 23.1 LIRPF y arts. 13 y 14 RIRPF

```catala
#[test]
declaration scope Test_Expenses_Financing_With_Gross_Income_Zero:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Financing_With_Gross_Income_Zero:
  definition result.gross_real_estate_income equals $0.00
  definition result.financing_and_repair_expenses equals $1,500.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $0.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_financing_and_repair_expenses = $0.00
  assertion result.financing_and_repair_carryforward = $1,500.00
  assertion result.total_deductible_expenses = $0.00

#[test]
declaration scope Test_Expenses_Financing_Below_Gross_By_One_Cent:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Financing_Below_Gross_By_One_Cent:
  definition result.gross_real_estate_income equals $1,000.00
  definition result.financing_and_repair_expenses equals $999.99
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $0.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_financing_and_repair_expenses = $999.99
  assertion result.financing_and_repair_carryforward = $0.00

#[test]
declaration scope Test_Expenses_Financing_Equal_To_Gross_Income:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Financing_Equal_To_Gross_Income:
  definition result.gross_real_estate_income equals $1,000.00
  definition result.financing_and_repair_expenses equals $1,000.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $0.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_financing_and_repair_expenses = $1,000.00
  assertion result.financing_and_repair_carryforward = $0.00

#[test]
declaration scope Test_Expenses_Financing_Above_Gross_By_One_Cent:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Financing_Above_Gross_By_One_Cent:
  definition result.gross_real_estate_income equals $1,000.00
  definition result.financing_and_repair_expenses equals $1,000.01
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $0.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_financing_and_repair_expenses = $1,000.00
  assertion result.financing_and_repair_carryforward = $0.01

#[test]
declaration scope Test_Expenses_Building_Amortization_Below_3_Percent:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Building_Amortization_Below_3_Percent:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $2,999.99
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $100,000.00
  definition result.cadastral_value_excluding_land equals $50,000.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_amortization = $2,999.99

#[test]
declaration scope Test_Expenses_Building_Amortization_At_3_Percent:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Building_Amortization_At_3_Percent:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $3,000.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $100,000.00
  definition result.cadastral_value_excluding_land equals $50,000.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_amortization = $3,000.00

#[test]
declaration scope Test_Expenses_Building_Amortization_Above_3_Percent:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Building_Amortization_Above_3_Percent:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $3,000.01
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $100,000.00
  definition result.cadastral_value_excluding_land equals $50,000.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_amortization = $3,000.00

#[test]
declaration scope Test_Expenses_Building_Amortization_Cadastral_Value_Greater:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Building_Amortization_Cadastral_Value_Greater:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $6,000.01
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $100,000.00
  definition result.cadastral_value_excluding_land equals $200,000.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_amortization = $6,000.00

#[test]
declaration scope Test_Expenses_Building_Amortization_Both_Values_Zero:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Building_Amortization_Both_Values_Zero:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $100.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_amortization = $0.00

#[test]
declaration scope Test_Expenses_Attached_Movable_Asset_Simplified_Coefficient:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Attached_Movable_Asset_Simplified_Coefficient:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $300.00
  definition result.asset equals AttachedMovableAsset
  definition result.acquisition_cost_satisfied equals $1,000.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_amortization = $250.00

#[test]
declaration scope Test_Expenses_Use_Right_Lifelong_Three_Percent:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Use_Right_Lifelong_Three_Percent:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $400.00
  definition result.asset equals UseRight
  definition result.acquisition_cost_satisfied equals $10,000.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals true
  assertion result.deductible_amortization = $300.00

#[test]
declaration scope Test_Expenses_Use_Right_Divided_By_Years:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Use_Right_Divided_By_Years:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $1,000.00
  definition result.asset equals UseRight
  definition result.acquisition_cost_satisfied equals $10,000.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_amortization = $1,000.00

#[test]
declaration scope Test_Expenses_Use_Right_Limited_At_Gross_Income:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Use_Right_Limited_At_Gross_Income:
  definition result.gross_real_estate_income equals $500.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $1,000.00
  definition result.asset equals UseRight
  definition result.acquisition_cost_satisfied equals $10,000.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_amortization = $500.00

#[test]
declaration scope Test_Expenses_Doubtful_Balances_Justified:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Doubtful_Balances_Justified:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $700.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $0.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_doubtful_balances = $700.00

#[test]
declaration scope Test_Expenses_Doubtful_Balances_Not_Justified:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Doubtful_Balances_Not_Justified:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $700.00
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $0.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.deductible_doubtful_balances = $0.00

#[test]
declaration scope Test_Expenses_Total_Sums_Every_Deductible_Group:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Expenses_Total_Sums_Every_Deductible_Group:
  definition result.gross_real_estate_income equals $12,000.00
  definition result.financing_and_repair_expenses equals $1,000.00
  definition result.non_state_taxes_and_charges equals $200.00
  definition result.doubtful_balances equals $100.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $300.00
  definition result.other_necessary_expenses equals $50.00
  definition result.claimed_amortization equals $3,000.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $100,000.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  assertion result.total_deductible_expenses = $4,650.00
```

## 2. `ResidentialLeaseReduction` — art. 23.2 LIRPF

```catala
#[test]
declaration scope Test_Lease_Reduction_Not_A_Dwelling_Lease:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Not_A_Dwelling_Lease:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals false
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals true
  assertion result.residential_lease_reduction = $0.00
  assertion result.lease_reduction_rate = 0.0

#[test]
declaration scope Test_Lease_Reduction_Net_Income_Zero:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Net_Income_Zero:
  definition result.net_income_before_reduction equals $0.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals true
  assertion result.residential_lease_reduction = $0.00
  assertion result.net_income_after_reduction = $0.00

#[test]
declaration scope Test_Lease_Reduction_Net_Income_Negative:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Net_Income_Negative:
  definition result.net_income_before_reduction equals -$500.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals true
  assertion result.residential_lease_reduction = $0.00
  assertion result.net_income_after_reduction = -$500.00

#[test]
declaration scope Test_Lease_Reduction_Without_Prior_Self_Assessment:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Without_Prior_Self_Assessment:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals false
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $0.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Decreased_More_Than_5_Percent_70:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Decreased_More_Than_5_Percent_70:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $700.00
  assertion result.lease_reduction_rate = 0.7
  assertion result.net_income_after_reduction = $300.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Decreased_Exactly_5_Percent_50:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Decreased_Exactly_5_Percent_50:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $950.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $500.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Decreased_5_Percent_Minus_Cent_50:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Decreased_5_Percent_Minus_Cent_50:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $950.10
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $500.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Not_Above_Previous_50:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Not_Above_Previous_50:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $500.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Raised_At_5_Percent_40:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Raised_At_5_Percent_40:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,050.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $400.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Raised_5_Percent_Plus_Cent_30:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Raised_5_Percent_Plus_Cent_30:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,050.10
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $300.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Raised_At_10_Percent_30:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Raised_At_10_Percent_30:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,100.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $300.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Raised_10_Percent_Plus_Cent_25:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Raised_10_Percent_Plus_Cent_25:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,100.10
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $250.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Raised_At_15_Percent_25:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Raised_At_15_Percent_25:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,150.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $250.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Raised_15_Percent_Plus_Cent_20:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Raised_15_Percent_Plus_Cent_20:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,150.10
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $200.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Raised_At_20_Percent_20:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Raised_At_20_Percent_20:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,200.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $200.00

#[test]
declaration scope Test_Lease_Reduction_Rent_Raised_20_Percent_Plus_Cent_15:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rent_Raised_20_Percent_Plus_Cent_15:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,200.10
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $150.00

#[test]
declaration scope Test_Lease_Reduction_Same_Tenant_After_Minimum_Term_100:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Same_Tenant_After_Minimum_Term_100:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals true
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $1,000.00
  assertion result.net_income_after_reduction = $0.00

#[test]
declaration scope Test_Lease_Reduction_Other_Tenant_Below_Price_Index_100:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Other_Tenant_Below_Price_Index_100:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals true
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $1,000.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $1,000.00

#[test]
declaration scope Test_Lease_Reduction_Below_Price_Index_Limit_Without_Other_Tenant_70:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Below_Price_Index_Limit_Without_Other_Tenant_70:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $1,000.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $700.00

#[test]
declaration scope Test_Lease_Reduction_Tensioned_Market_Young_Tenant_95:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Tensioned_Market_Young_Tenant_95:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals true
  definition result.tenant_age equals 30
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $950.00

#[test]
declaration scope Test_Lease_Reduction_Tensioned_Market_90:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Tensioned_Market_90:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals true
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $900.00

#[test]
declaration scope Test_Lease_Reduction_Young_Tenant_85:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Young_Tenant_85:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 30
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $850.00

#[test]
declaration scope Test_Lease_Reduction_Young_Tenant_Share_Half:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Young_Tenant_Share_Half:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 30
  definition result.age_qualifying_tenant_share equals 0.5
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $425.00
  assertion result.lease_reduction_rate = 0.425

#[test]
declaration scope Test_Lease_Reduction_Tenant_Age_17_Not_Qualifying:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Tenant_Age_17_Not_Qualifying:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 17
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $700.00

#[test]
declaration scope Test_Lease_Reduction_Tenant_Age_18_Qualifying:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Tenant_Age_18_Qualifying:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 18
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $850.00

#[test]
declaration scope Test_Lease_Reduction_Tenant_Age_35_Qualifying:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Tenant_Age_35_Qualifying:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 35
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $850.00

#[test]
declaration scope Test_Lease_Reduction_Tenant_Age_36_Not_Qualifying:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Tenant_Age_36_Not_Qualifying:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 36
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $700.00

#[test]
declaration scope Test_Lease_Reduction_Gran_Tenedor_Excluded_From_Letter_A:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Gran_Tenedor_Excluded_From_Letter_A:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals true
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $0.00

#[test]
declaration scope Test_Lease_Reduction_First_Lease_Below_Price_Index_100:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_First_Lease_Below_Price_Index_100:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $900.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals true
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $1,000.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $1,000.00

#[test]
declaration scope Test_Lease_Reduction_First_Lease_Tensioned_Market_Young_Tenant_95:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_First_Lease_Tensioned_Market_Young_Tenant_95:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals true
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $900.00
  definition result.dwelling_in_tensioned_residential_market_zone equals true
  definition result.tenant_age equals 30
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $950.00

#[test]
declaration scope Test_Lease_Reduction_First_Lease_Tensioned_Market_90:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_First_Lease_Tensioned_Market_90:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals true
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $900.00
  definition result.dwelling_in_tensioned_residential_market_zone equals true
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $900.00

#[test]
declaration scope Test_Lease_Reduction_First_Lease_Young_Tenant_85:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_First_Lease_Young_Tenant_85:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals true
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $900.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 30
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $850.00

#[test]
declaration scope Test_Lease_Reduction_First_Lease_Rent_At_Price_Index_Limit_50:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_First_Lease_Rent_At_Price_Index_Limit_50:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals true
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $1,000.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $500.00

#[test]
declaration scope Test_Lease_Reduction_First_Lease_Rent_Above_Price_Index_Limit_50:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_First_Lease_Rent_Above_Price_Index_Limit_50:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.10
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals true
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $1,000.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $500.00

#[test]
declaration scope Test_Lease_Reduction_Public_Administration_Lessee_70:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Public_Administration_Lessee_70:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals true
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $700.00

#[test]
declaration scope Test_Lease_Reduction_Rehabilitated_Dwelling_60:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Rehabilitated_Dwelling_60:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals true
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $600.00

#[test]
declaration scope Test_Lease_Reduction_Tacit_Extension_Overrides_Higher_Reduction:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Tacit_Extension_Overrides_Higher_Reduction:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $1,000.00
  definition result.dwelling_in_tensioned_residential_market_zone equals true
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals true
  assertion result.residential_lease_reduction = $800.00

#[test]
declaration scope Test_Lease_Reduction_Tacit_Extension_80:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Tacit_Extension_80:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $1,000.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals true
  assertion result.residential_lease_reduction = $800.00

#[test]
declaration scope Test_Lease_Reduction_Tacit_Extension_Above_Price_Index_Limit:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Tacit_Extension_Above_Price_Index_Limit:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.10
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $1,000.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals true
  assertion result.residential_lease_reduction = $0.00

#[test]
declaration scope Test_Lease_Reduction_Tacit_Extension_Gran_Tenedor:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Tacit_Extension_Gran_Tenedor:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals true
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $1,000.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals true
  assertion result.residential_lease_reduction = $0.00

#[test]
declaration scope Test_Lease_Reduction_Highest_Amount_Wins:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Highest_Amount_Wins:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals true
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $600.00

#[test]
declaration scope Test_Lease_Reduction_Letter_A_Beats_Rehabilitation:
  output result scope Real_estate_income.ResidentialLeaseReduction

scope Test_Lease_Reduction_Letter_A_Beats_Rehabilitation:
  definition result.net_income_before_reduction equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $940.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals true
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals true
  definition result.tacit_extension_of_lease equals false
  assertion result.residential_lease_reduction = $700.00
```

## 3. `NetRealEstateIncome` — arts. 22, 23 y 24 LIRPF

```catala
#[test]
declaration scope Test_Net_Income_Value_Added_Tax_Excluded:
  output result scope Real_estate_income.NetRealEstateIncome

scope Test_Net_Income_Value_Added_Tax_Excluded:
  definition result.financing_and_repair_expenses equals $1,000.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $0.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  definition result.amount_paid_for_all_concepts equals $12,100.00
  definition result.value_added_tax_or_igic equals $2,100.00
  definition result.lessee_is_related_party equals false
  definition result.imputed_income equals $0.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.gross_real_estate_income = $10,000.00
  assertion result.net_income_before_reduction = $9,000.00
  assertion result.net_real_estate_income = $9,000.00

#[test]
declaration scope Test_Net_Income_With_Lease_Reduction_And_Amortization:
  output result scope Real_estate_income.NetRealEstateIncome

scope Test_Net_Income_With_Lease_Reduction_And_Amortization:
  definition result.financing_and_repair_expenses equals $1,000.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $3,000.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $100,000.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  definition result.amount_paid_for_all_concepts equals $10,000.00
  definition result.value_added_tax_or_igic equals $0.00
  definition result.lessee_is_related_party equals false
  definition result.imputed_income equals $0.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals true
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $1,000.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.net_income_before_reduction = $6,000.00
  assertion result.residential_lease_reduction = $3,000.00
  assertion result.net_real_estate_income = $3,000.00

#[test]
declaration scope Test_Net_Income_Related_Party_Floor_Applies:
  output result scope Real_estate_income.NetRealEstateIncome

scope Test_Net_Income_Related_Party_Floor_Applies:
  definition result.financing_and_repair_expenses equals $1,000.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $0.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  definition result.amount_paid_for_all_concepts equals $10,000.00
  definition result.value_added_tax_or_igic equals $0.00
  definition result.lessee_is_related_party equals true
  definition result.imputed_income equals $5,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals true
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $700.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.net_income_before_reduction = $9,000.00
  assertion result.net_real_estate_income = $5,000.00

#[test]
declaration scope Test_Net_Income_Related_Party_Below_Imputed_Income:
  output result scope Real_estate_income.NetRealEstateIncome

scope Test_Net_Income_Related_Party_Below_Imputed_Income:
  definition result.financing_and_repair_expenses equals $1,000.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $0.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  definition result.amount_paid_for_all_concepts equals $10,000.00
  definition result.value_added_tax_or_igic equals $0.00
  definition result.lessee_is_related_party equals true
  definition result.imputed_income equals $1,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.net_real_estate_income = $9,000.00

#[test]
declaration scope Test_Net_Income_Not_Related_Party_No_Floor:
  output result scope Real_estate_income.NetRealEstateIncome

scope Test_Net_Income_Not_Related_Party_No_Floor:
  definition result.financing_and_repair_expenses equals $1,000.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $0.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $0.00
  definition result.cadastral_value_excluding_land equals $0.00
  definition result.simplified_amortization_coefficient equals 0.25
  definition result.use_right_term_years equals 10
  definition result.use_right_is_lifelong equals false
  definition result.amount_paid_for_all_concepts equals $10,000.00
  definition result.value_added_tax_or_igic equals $0.00
  definition result.lessee_is_related_party equals false
  definition result.imputed_income equals $5,000.00
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.initial_rent equals $1,000.00
  definition result.previous_contract_rent equals $1,000.00
  definition result.new_contract_by_same_lessor equals false
  definition result.new_contract_with_a_different_tenant equals false
  definition result.first_lease_of_the_dwelling equals false
  definition result.landlord_is_gran_tenedor equals false
  definition result.minimum_term_or_last_extension_completed_with_same_tenant equals false
  definition result.maximum_applicable_price_index_limit equals $0.00
  definition result.dwelling_in_tensioned_residential_market_zone equals false
  definition result.tenant_age equals 40
  definition result.age_qualifying_tenant_share equals 1.0
  definition result.qualifying_social_housing_arrangement equals false
  definition result.dwelling_rehabilitated_in_previous_two_years equals false
  definition result.tacit_extension_of_lease equals false
  assertion result.net_real_estate_income = $9,000.00
```
