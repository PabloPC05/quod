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

```
