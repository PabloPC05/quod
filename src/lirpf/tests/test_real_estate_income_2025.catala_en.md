> Using Real_estate_income_2025

# Tests de frontera — `Real_estate_income_2025` (IR25-05, arts. 22–24 LIRPF)

```catala
#[test]
declaration scope Test_Rent_90_Percent_Reduction_2025:
  output result scope Real_estate_income_2025.ResidentialLeaseReduction_2025
scope Test_Rent_90_Percent_Reduction_2025:
  definition result.net_income_before_reduction equals $10,000
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.contract_signed_before_2023_05_26 equals false
  definition result.new_contract_by_same_lessor equals true
  definition result.rent_reduction_percentage equals 5.01%
  definition result.first_lease_in_tensioned_zone_with_young_tenant equals false
  definition result.qualifying_social_housing_arrangement equals false
  definition result.rehabilitated_in_previous_two_years equals false
  assertion result.residential_lease_reduction = $9,000
  assertion result.net_income_after_reduction = $1,000

#[test]
declaration scope Test_Rent_70_Percent_Reduction_2025:
  output result scope Real_estate_income_2025.ResidentialLeaseReduction_2025
scope Test_Rent_70_Percent_Reduction_2025:
  definition result.net_income_before_reduction equals $10,000
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.contract_signed_before_2023_05_26 equals false
  definition result.new_contract_by_same_lessor equals false
  definition result.rent_reduction_percentage equals 0%
  definition result.first_lease_in_tensioned_zone_with_young_tenant equals true
  definition result.qualifying_social_housing_arrangement equals false
  definition result.rehabilitated_in_previous_two_years equals false
  assertion result.residential_lease_reduction = $7,000

#[test]
declaration scope Test_Rent_60_Percent_Transitional_Reduction_2025:
  output result scope Real_estate_income_2025.ResidentialLeaseReduction_2025
scope Test_Rent_60_Percent_Transitional_Reduction_2025:
  definition result.net_income_before_reduction equals $10,000
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.contract_signed_before_2023_05_26 equals true
  definition result.new_contract_by_same_lessor equals false
  definition result.rent_reduction_percentage equals 0%
  definition result.first_lease_in_tensioned_zone_with_young_tenant equals false
  definition result.qualifying_social_housing_arrangement equals false
  definition result.rehabilitated_in_previous_two_years equals false
  assertion result.residential_lease_reduction = $6,000

#[test]
declaration scope Test_Rent_50_Percent_Default_Reduction_2025:
  output result scope Real_estate_income_2025.ResidentialLeaseReduction_2025
scope Test_Rent_50_Percent_Default_Reduction_2025:
  definition result.net_income_before_reduction equals $10,000
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.contract_signed_before_2023_05_26 equals false
  definition result.new_contract_by_same_lessor equals false
  definition result.rent_reduction_percentage equals 0%
  definition result.first_lease_in_tensioned_zone_with_young_tenant equals false
  definition result.qualifying_social_housing_arrangement equals false
  definition result.rehabilitated_in_previous_two_years equals false
  assertion result.residential_lease_reduction = $5,000

#[test]
declaration scope Test_Rent_Reduction_Requires_Positive_Self_Assessed_Income_2025:
  output result scope Real_estate_income_2025.ResidentialLeaseReduction_2025
scope Test_Rent_Reduction_Requires_Positive_Self_Assessed_Income_2025:
  definition result.net_income_before_reduction equals $0
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals false
  definition result.contract_signed_before_2023_05_26 equals false
  definition result.new_contract_by_same_lessor equals true
  definition result.rent_reduction_percentage equals 5.01%
  definition result.first_lease_in_tensioned_zone_with_young_tenant equals false
  definition result.qualifying_social_housing_arrangement equals false
  definition result.rehabilitated_in_previous_two_years equals false
  assertion result.residential_lease_reduction = $0

#[test]
declaration scope Test_Rent_Threshold_Zero_Percent_2025:
  output result scope Real_estate_income_2025.ResidentialLeaseReduction_2025
scope Test_Rent_Threshold_Zero_Percent_2025:
  definition result.net_income_before_reduction equals $10,000
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.contract_signed_before_2023_05_26 equals false
  definition result.new_contract_by_same_lessor equals true
  definition result.rent_reduction_percentage equals 0%
  definition result.first_lease_in_tensioned_zone_with_young_tenant equals false
  definition result.qualifying_social_housing_arrangement equals false
  definition result.rehabilitated_in_previous_two_years equals false
  assertion result.residential_lease_reduction = $5,000

#[test]
declaration scope Test_Rent_Threshold_Five_Percent_Minus_One_Cent_2025:
  output result scope Real_estate_income_2025.ResidentialLeaseReduction_2025
scope Test_Rent_Threshold_Five_Percent_Minus_One_Cent_2025:
  definition result.net_income_before_reduction equals $10,000
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.contract_signed_before_2023_05_26 equals false
  definition result.new_contract_by_same_lessor equals true
  definition result.rent_reduction_percentage equals 4.99%
  definition result.first_lease_in_tensioned_zone_with_young_tenant equals false
  definition result.qualifying_social_housing_arrangement equals false
  definition result.rehabilitated_in_previous_two_years equals false
  assertion result.residential_lease_reduction = $5,000

#[test]
declaration scope Test_Rent_Threshold_Five_Percent_2025:
  output result scope Real_estate_income_2025.ResidentialLeaseReduction_2025
scope Test_Rent_Threshold_Five_Percent_2025:
  definition result.net_income_before_reduction equals $10,000
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.contract_signed_before_2023_05_26 equals false
  definition result.new_contract_by_same_lessor equals true
  definition result.rent_reduction_percentage equals 5%
  definition result.first_lease_in_tensioned_zone_with_young_tenant equals false
  definition result.qualifying_social_housing_arrangement equals false
  definition result.rehabilitated_in_previous_two_years equals false
  assertion result.residential_lease_reduction = $5,000

#[test]
declaration scope Test_Rent_Threshold_Five_Percent_Plus_One_Cent_2025:
  output result scope Real_estate_income_2025.ResidentialLeaseReduction_2025
scope Test_Rent_Threshold_Five_Percent_Plus_One_Cent_2025:
  definition result.net_income_before_reduction equals $10,000
  definition result.dwelling_lease equals true
  definition result.net_income_self_assessed_before_verification equals true
  definition result.contract_signed_before_2023_05_26 equals false
  definition result.new_contract_by_same_lessor equals true
  definition result.rent_reduction_percentage equals 5.01%
  definition result.first_lease_in_tensioned_zone_with_young_tenant equals false
  definition result.qualifying_social_housing_arrangement equals false
  definition result.rehabilitated_in_previous_two_years equals false
  assertion result.residential_lease_reduction = $9,000

#[test]
declaration scope Test_Negative_Financing_And_Repair_Are_Floored_2025:
  output result scope Real_estate_income_2025.RealEstateDeductibleExpenses_2025
scope Test_Negative_Financing_And_Repair_Are_Floored_2025:
  definition result.gross_real_estate_income equals $1,000
  definition result.financing_and_repair_expenses equals -$200
  definition result.non_state_taxes_and_charges equals $75
  definition result.doubtful_balances equals $0
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $0
  definition result.other_necessary_expenses equals $0
  definition result.claimed_amortization equals $0
  definition result.acquisition_cost_satisfied equals $0
  definition result.cadastral_value_excluding_land equals $0
  assertion result.deductible_financing_and_repair_expenses = $0
  assertion result.financing_and_repair_carryforward = $0
  assertion result.total_deductible_expenses = $75

#[test]
declaration scope Test_Negative_Miscellaneous_Expenses_Are_Floored_2025:
  output result scope Real_estate_income_2025.RealEstateDeductibleExpenses_2025
scope Test_Negative_Miscellaneous_Expenses_Are_Floored_2025:
  definition result.gross_real_estate_income equals $0
  definition result.financing_and_repair_expenses equals $0
  definition result.non_state_taxes_and_charges equals -$40
  definition result.doubtful_balances equals -$50
  definition result.doubtful_balances_meet_requirements equals true
  definition result.third_party_personal_services equals $100
  definition result.other_necessary_expenses equals -$30
  definition result.claimed_amortization equals $0
  definition result.acquisition_cost_satisfied equals $0
  definition result.cadastral_value_excluding_land equals $0
  assertion result.deductible_doubtful_balances = $0
  assertion result.total_deductible_expenses = $100

#[test]
declaration scope Test_Negative_Claimed_Amortization_Is_Floored_2025:
  output result scope Real_estate_income_2025.RealEstateDeductibleExpenses_2025
scope Test_Negative_Claimed_Amortization_Is_Floored_2025:
  definition result.gross_real_estate_income equals $0
  definition result.financing_and_repair_expenses equals $0
  definition result.non_state_taxes_and_charges equals $200
  definition result.doubtful_balances equals $0
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $0
  definition result.other_necessary_expenses equals $0
  definition result.claimed_amortization equals -$500
  definition result.acquisition_cost_satisfied equals $10,000
  definition result.cadastral_value_excluding_land equals $8,000
  assertion result.deductible_amortization = $0
  assertion result.total_deductible_expenses = $200

# Amortización positiva (art. 23.1.b) LIRPF): el tope es el 3% del mayor del coste de
# adquisición satisfecho o del valor catastral sin el suelo; lo solicitado se deduce
# íntegro hasta ese tope. Esperados calculados a mano con redondeo único al céntimo
# (ADR 003 §3.d): u = 3% × mayor(coste, catastral).

#[test]
declaration scope Test_Amortization_Below_Cap_2025:
  output result scope Real_estate_income_2025.RealEstateDeductibleExpenses_2025
scope Test_Amortization_Below_Cap_2025:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $1,500.00
  definition result.acquisition_cost_satisfied equals $100,000.00
  definition result.cadastral_value_excluding_land equals $50,000.00
  assertion result.deductible_amortization = $1,500.00
  assertion result.total_deductible_expenses = $1,500.00

#[test]
declaration scope Test_Amortization_At_Cap_Minus_One_Cent_2025:
  output result scope Real_estate_income_2025.RealEstateDeductibleExpenses_2025
scope Test_Amortization_At_Cap_Minus_One_Cent_2025:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $2,999.99
  definition result.acquisition_cost_satisfied equals $100,000.00
  definition result.cadastral_value_excluding_land equals $50,000.00
  assertion result.deductible_amortization = $2,999.99

#[test]
declaration scope Test_Amortization_At_Cap_2025:
  output result scope Real_estate_income_2025.RealEstateDeductibleExpenses_2025
scope Test_Amortization_At_Cap_2025:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $3,000.00
  definition result.acquisition_cost_satisfied equals $100,000.00
  definition result.cadastral_value_excluding_land equals $50,000.00
  assertion result.deductible_amortization = $3,000.00

#[test]
declaration scope Test_Amortization_At_Cap_Plus_One_Cent_2025:
  output result scope Real_estate_income_2025.RealEstateDeductibleExpenses_2025
scope Test_Amortization_At_Cap_Plus_One_Cent_2025:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $3,000.01
  definition result.acquisition_cost_satisfied equals $100,000.00
  definition result.cadastral_value_excluding_land equals $50,000.00
  assertion result.deductible_amortization = $3,000.00

#[test]
declaration scope Test_Amortization_Cadastral_Value_Rules_2025:
  output result scope Real_estate_income_2025.RealEstateDeductibleExpenses_2025
scope Test_Amortization_Cadastral_Value_Rules_2025:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $6,000.01
  definition result.acquisition_cost_satisfied equals $50,000.00
  definition result.cadastral_value_excluding_land equals $200,000.00
  assertion result.deductible_amortization = $6,000.00

#[test]
declaration scope Test_Amortization_Acquisition_Cost_Rules_2025:
  output result scope Real_estate_income_2025.RealEstateDeductibleExpenses_2025
scope Test_Amortization_Acquisition_Cost_Rules_2025:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $6,000.01
  definition result.acquisition_cost_satisfied equals $200,000.00
  definition result.cadastral_value_excluding_land equals $50,000.00
  assertion result.deductible_amortization = $6,000.00

# Regresión del caso c04 del Manual práctico de Renta 2025 (ADR 003 §3.d): con coste
# satisfecho de 66.228,60 euros el tope es 3% × 66.228,60 = 1.986,858 → 1.986,86 euros,
# y lo solicitado (1.034,78) queda por debajo y se deduce íntegro. Con la precedencia
# anterior el « * 3%» se aplicaba al resultado del Money.min y devolvía 31,04 euros.

#[test]
declaration scope Test_Amortization_AEAT_Manual_C04_2025:
  output result scope Real_estate_income_2025.RealEstateDeductibleExpenses_2025
scope Test_Amortization_AEAT_Manual_C04_2025:
  definition result.gross_real_estate_income equals $10,000.00
  definition result.financing_and_repair_expenses equals $0.00
  definition result.non_state_taxes_and_charges equals $0.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $0.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $1,034.78
  definition result.acquisition_cost_satisfied equals $66,228.60
  definition result.cadastral_value_excluding_land equals $50,000.00
  assertion result.deductible_amortization = $1,034.78
  assertion result.total_deductible_expenses = $1,034.78

```
