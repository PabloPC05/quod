> Module Test_real_estate_income_2025_oracle
> Using Real_estate_income_2025

Frontera Oracle de gastos financieros y de reparación del art. 23.1.a): `u = $100.00` de
rendimiento íntegro. Los casos existentes prueban `u - $0.01`, `u` y `u + $0.01`, además
del caso `0`; la deducción queda limitada al rendimiento íntegro.

```catala
#[test]
declaration scope Test_RealEstateOracle_2025:
  output expense_zero content Real_estate_income_2025.RealEstateDeductibleExpenses_2025
  output expense_below content Real_estate_income_2025.RealEstateDeductibleExpenses_2025
  output expense_at content Real_estate_income_2025.RealEstateDeductibleExpenses_2025
  output expense_above content Real_estate_income_2025.RealEstateDeductibleExpenses_2025
  output rent_zero content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output rent_below content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output rent_at content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output rent_above content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output rate_70 content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output rate_60 content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output rate_50 content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output transitional content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output negative_net content Real_estate_income_2025.ResidentialLeaseReduction_2025

scope Test_RealEstateOracle_2025:
  definition expense_zero equals output of Real_estate_income_2025.RealEstateDeductibleExpenses_2025 with {
    -- gross_real_estate_income: $0
    -- financing_and_repair_expenses: $1
    -- non_state_taxes_and_charges: $0
    -- doubtful_balances: $0
    -- doubtful_balances_meet_requirements: false
    -- third_party_personal_services: $0
    -- other_necessary_expenses: $0
    -- claimed_amortization: $0
    -- acquisition_cost_satisfied: $0
    -- cadastral_value_excluding_land: $0
  }
  assertion expense_zero.deductible_financing_and_repair_expenses = $0
  assertion expense_zero.financing_and_repair_carryforward = $1

  definition expense_below equals output of Real_estate_income_2025.RealEstateDeductibleExpenses_2025 with {
    -- gross_real_estate_income: $99.99
    -- financing_and_repair_expenses: $100
    -- non_state_taxes_and_charges: $0
    -- doubtful_balances: $0
    -- doubtful_balances_meet_requirements: false
    -- third_party_personal_services: $0
    -- other_necessary_expenses: $0
    -- claimed_amortization: $0
    -- acquisition_cost_satisfied: $0
    -- cadastral_value_excluding_land: $0
  }
  assertion expense_below.deductible_financing_and_repair_expenses = $99.99
  assertion expense_below.financing_and_repair_carryforward = $0.01

  definition expense_at equals output of Real_estate_income_2025.RealEstateDeductibleExpenses_2025 with {
    -- gross_real_estate_income: $100
    -- financing_and_repair_expenses: $100
    -- non_state_taxes_and_charges: $0
    -- doubtful_balances: $0
    -- doubtful_balances_meet_requirements: false
    -- third_party_personal_services: $0
    -- other_necessary_expenses: $0
    -- claimed_amortization: $0
    -- acquisition_cost_satisfied: $0
    -- cadastral_value_excluding_land: $0
  }
  assertion expense_at.deductible_financing_and_repair_expenses = $100

  definition expense_above equals output of Real_estate_income_2025.RealEstateDeductibleExpenses_2025 with {
    -- gross_real_estate_income: $100.01
    -- financing_and_repair_expenses: $100
    -- non_state_taxes_and_charges: $0
    -- doubtful_balances: $0
    -- doubtful_balances_meet_requirements: false
    -- third_party_personal_services: $0
    -- other_necessary_expenses: $0
    -- claimed_amortization: $0
    -- acquisition_cost_satisfied: $0
    -- cadastral_value_excluding_land: $0
  }
  assertion expense_above.deductible_financing_and_repair_expenses = $100

  definition rent_zero equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $1,000
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: true
    -- rent_reduction_percentage: 0%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion rent_zero.residential_lease_reduction = $500

  definition rent_below equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $1,000
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: true
    -- rent_reduction_percentage: 4.99%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion rent_below.residential_lease_reduction = $500

  definition rent_at equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $1,000
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: true
    -- rent_reduction_percentage: 5%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion rent_at.residential_lease_reduction = $500

  definition rent_above equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $1,000
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: true
    -- rent_reduction_percentage: 5.01%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion rent_above.residential_lease_reduction = $900

  definition rate_70 equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $1,000
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: false
    -- rent_reduction_percentage: 0%
    -- first_lease_in_tensioned_zone_with_young_tenant: true
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion rate_70.residential_lease_reduction = $700

  definition rate_60 equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $1,000
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: false
    -- rent_reduction_percentage: 0%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: true
  }
  assertion rate_60.residential_lease_reduction = $600

  definition rate_50 equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $1,000
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: false
    -- rent_reduction_percentage: 0%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion rate_50.residential_lease_reduction = $500

  definition transitional equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $1,000
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: true
    -- new_contract_by_same_lessor: false
    -- rent_reduction_percentage: 0%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion transitional.residential_lease_reduction = $600

  definition negative_net equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: -$100
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: false
    -- rent_reduction_percentage: 0%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion negative_net.residential_lease_reduction = $0
  assertion negative_net.net_income_after_reduction = -$100

#[test]
declaration scope RealEstateReductionBoundaryOracle_2025:
  output rate_50 content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output rate_60 content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output rate_70 content Real_estate_income_2025.ResidentialLeaseReduction_2025
  output rate_90 content Real_estate_income_2025.ResidentialLeaseReduction_2025

scope RealEstateReductionBoundaryOracle_2025:
  definition rate_50 equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $100.00
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: false
    -- rent_reduction_percentage: 0%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion rate_50.residential_lease_reduction = $50.00

  definition rate_60 equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $100.00
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: true
    -- new_contract_by_same_lessor: false
    -- rent_reduction_percentage: 0%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion rate_60.residential_lease_reduction = $60.00

  definition rate_70 equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $100.00
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: false
    -- rent_reduction_percentage: 0%
    -- first_lease_in_tensioned_zone_with_young_tenant: true
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion rate_70.residential_lease_reduction = $70.00

  definition rate_90 equals output of Real_estate_income_2025.ResidentialLeaseReduction_2025 with {
    -- net_income_before_reduction: $100.00
    -- dwelling_lease: true
    -- net_income_self_assessed_before_verification: true
    -- contract_signed_before_2023_05_26: false
    -- new_contract_by_same_lessor: true
    -- rent_reduction_percentage: 5.01%
    -- first_lease_in_tensioned_zone_with_young_tenant: false
    -- qualifying_social_housing_arrangement: false
    -- rehabilitated_in_previous_two_years: false
  }
  assertion rate_90.residential_lease_reduction = $90.00
```
