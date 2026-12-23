> Module Test_tax_base_reductions_2025_oracle
> Using Tax_base_reductions_2025
> Using Fiscal_types
> Using Joint_filing

```catala
#[test]
declaration scope Test_TaxBaseReductions_Oracle_2025:
  output individual_cap content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output plan_zero content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output plan_below content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output plan_at content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output plan_above content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output income_zero content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output income_below content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output income_at content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output income_above content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output percent_cap content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output employer_increase content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output self_employed_increase content Tax_base_reductions_2025.PensionPlanReductionLimit2025
  output bases_floor content Tax_base_reductions_2025.TaxableBases2025

scope Test_TaxBaseReductions_Oracle_2025:
  definition individual_cap equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $10,000
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $2,000
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion individual_cap.net_income_percentage_limit = $3,000
  assertion individual_cap.prevision_social_limit = $1,500
  assertion individual_cap.prevision_social_reduction = $1,500

  definition percent_cap equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $5,000
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $2,000
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion percent_cap.net_income_percentage_limit = $1,500
  assertion percent_cap.prevision_social_limit = $1,500
  assertion percent_cap.prevision_social_reduction = $1,500

  definition plan_zero equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $10,000
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $0
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion plan_zero.prevision_social_reduction = $0
  definition plan_below equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $10,000
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $1499.99
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion plan_below.prevision_social_reduction = $1499.99
  definition plan_at equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $10,000
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $1500
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion plan_at.prevision_social_reduction = $1500
  definition plan_above equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $10,000
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $1500.01
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion plan_above.prevision_social_reduction = $1,500
  definition income_zero equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $0
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $2,000
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion income_zero.net_income_percentage_limit = $0
  definition income_below equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $4,999.96
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $2,000
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion income_below.net_income_percentage_limit = $1,499.99
  definition income_at equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $5,000
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $2,000
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion income_at.net_income_percentage_limit = $1,500
  definition income_above equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $5,000.04
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $2,000
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion income_above.net_income_percentage_limit = $1,500.01
  definition employer_increase equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $40,000
    -- business_contributions: $1,000
    -- employee_contributions_to_same_instrument: $1,375
    -- gross_employment_income_from_contributing_employer: $20,000
    -- sectoral_and_own_business_plan_contributions: $0
    -- pension_plan_contributions: $1,375
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion employer_increase.employee_contribution_cap = $1,375
  assertion employer_increase.applicable_increases = $8,500
  assertion employer_increase.prevision_social_limit = $10,000

  definition self_employed_increase equals output of Tax_base_reductions_2025.PensionPlanReductionLimit2025 with {
    -- net_employment_and_business_income: $40,000
    -- business_contributions: $0
    -- employee_contributions_to_same_instrument: $0
    -- gross_employment_income_from_contributing_employer: $0
    -- sectoral_and_own_business_plan_contributions: $4,250
    -- pension_plan_contributions: $4,250
    -- carried_forward_contributions: $0
    -- dependency_insurance_premiums: $0
    -- company_collective_dependency_premiums: $0
    -- spouse_prevision_social_contributions: $0
    -- spouse_net_employment_and_business_income: $0
    -- disability_plan_contributions_by_taxpayer: $0
    -- disability_plan_contributions_by_related_persons: $0
    -- other_declarants_disability_plan_reductions: $0
    -- protected_patrimony_contributions: $0
    -- other_declarants_protected_patrimony_reductions: $0
  }
  assertion self_employed_increase.applicable_increases = $4,250
  assertion self_employed_increase.prevision_social_limit = $5,750

  definition bases_floor equals output of Tax_base_reductions_2025.TaxableBases2025 with {
    -- general_tax_base: $10,000
    -- savings_tax_base: $500
    -- filing_mode: Individual
    -- family_unit_modality: NotInFamilyUnit
    -- lives_with_parent_of_a_member_child: false
    -- prevision_social_reduction: $0
    -- disability_plan_reduction: $0
    -- protected_patrimony_reduction: $0
    -- compensatory_pension_and_alimony_reduction: $12,000
    -- professional_athletes_mutuality_reduction: $0
  }
  assertion bases_floor.general_taxable_base = $0
  assertion bases_floor.reduction_applied_to_savings_base = $500
  assertion bases_floor.savings_taxable_base = $0
```
