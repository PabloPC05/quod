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

```
