> Module Test_joint_filing_2025_oracle
> Using Joint_filing_2025
> Using Fiscal_types

```catala
#[test]
declaration scope Test_JointFilingOracle_2025:
  output biparental_zero content Joint_filing_2025.JointFilingReduction2025
  output biparental_below content Joint_filing_2025.JointFilingReduction2025
  output biparental_at content Joint_filing_2025.JointFilingReduction2025
  output biparental_above content Joint_filing_2025.JointFilingReduction2025
  output monoparental content Joint_filing_2025.JointFilingReduction2025
  output single_zero content Joint_filing_2025.JointFilingReduction2025
  output single_below content Joint_filing_2025.JointFilingReduction2025
  output single_at content Joint_filing_2025.JointFilingReduction2025
  output single_above content Joint_filing_2025.JointFilingReduction2025
  output cohabitation content Joint_filing_2025.JointFilingReduction2025
  output individual content Joint_filing_2025.JointFilingReduction2025

scope Test_JointFilingOracle_2025:
  definition biparental_zero equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Joint
    -- family_unit_modality: SpousesModality
    -- general_tax_base: $0
    -- savings_tax_base: $5,000
    -- lives_with_parent_of_a_member_child: false
  }
  assertion biparental_zero.joint_filing_reduction = $3,400
  assertion biparental_zero.reduction_applied_to_general_base = $0
  assertion biparental_zero.reduction_applied_to_savings_base = $3,400
  assertion biparental_zero.savings_tax_base_after_joint_filing_reduction = $1,600

  definition biparental_below equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Joint
    -- family_unit_modality: SpousesModality
    -- general_tax_base: $3,399.99
    -- savings_tax_base: $5,000
    -- lives_with_parent_of_a_member_child: false
  }
  assertion biparental_below.joint_filing_reduction = $3,400
  assertion biparental_below.reduction_applied_to_general_base = $3,399.99
  assertion biparental_below.reduction_applied_to_savings_base = $0.01
  assertion biparental_below.general_tax_base_after_joint_filing_reduction = $0
  assertion biparental_below.savings_tax_base_after_joint_filing_reduction = $4,999.99

  definition biparental_at equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Joint
    -- family_unit_modality: SpousesModality
    -- general_tax_base: $3,400
    -- savings_tax_base: $5,000
    -- lives_with_parent_of_a_member_child: false
  }
  assertion biparental_at.joint_filing_reduction = $3,400
  assertion biparental_at.reduction_applied_to_general_base = $3,400
  assertion biparental_at.reduction_applied_to_savings_base = $0
  assertion biparental_at.general_tax_base_after_joint_filing_reduction = $0

  definition biparental_above equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Joint
    -- family_unit_modality: SpousesModality
    -- general_tax_base: $3,400.01
    -- savings_tax_base: $5,000
    -- lives_with_parent_of_a_member_child: false
  }
  assertion biparental_above.joint_filing_reduction = $3,400
  assertion biparental_above.reduction_applied_to_general_base = $3,400
  assertion biparental_above.reduction_applied_to_savings_base = $0
  assertion biparental_above.general_tax_base_after_joint_filing_reduction = $0.01

  definition monoparental equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Joint
    -- family_unit_modality: ParentAndChildrenModality
    -- general_tax_base: $1,000
    -- savings_tax_base: $3,000
    -- lives_with_parent_of_a_member_child: false
  }
  assertion monoparental.joint_filing_reduction = $2,150
  assertion monoparental.reduction_applied_to_general_base = $1,000
  assertion monoparental.reduction_applied_to_savings_base = $1,150
  assertion monoparental.savings_tax_base_after_joint_filing_reduction = $1,850

  definition single_zero equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Joint
    -- family_unit_modality: ParentAndChildrenModality
    -- general_tax_base: $0
    -- savings_tax_base: $5,000
    -- lives_with_parent_of_a_member_child: false
  }
  assertion single_zero.reduction_applied_to_general_base = $0
  assertion single_zero.reduction_applied_to_savings_base = $2,150

  definition single_below equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Joint
    -- family_unit_modality: ParentAndChildrenModality
    -- general_tax_base: $2,149.99
    -- savings_tax_base: $5,000
    -- lives_with_parent_of_a_member_child: false
  }
  assertion single_below.reduction_applied_to_general_base = $2,149.99
  assertion single_below.reduction_applied_to_savings_base = $0.01

  definition single_at equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Joint
    -- family_unit_modality: ParentAndChildrenModality
    -- general_tax_base: $2,150
    -- savings_tax_base: $5,000
    -- lives_with_parent_of_a_member_child: false
  }
  assertion single_at.reduction_applied_to_general_base = $2,150
  assertion single_at.reduction_applied_to_savings_base = $0

  definition single_above equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Joint
    -- family_unit_modality: ParentAndChildrenModality
    -- general_tax_base: $2,150.01
    -- savings_tax_base: $5,000
    -- lives_with_parent_of_a_member_child: false
  }
  assertion single_above.reduction_applied_to_general_base = $2,150
  assertion single_above.reduction_applied_to_savings_base = $0

  definition cohabitation equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Joint
    -- family_unit_modality: ParentAndChildrenModality
    -- general_tax_base: $10,000
    -- savings_tax_base: $10,000
    -- lives_with_parent_of_a_member_child: true
  }
  assertion cohabitation.joint_filing_reduction = $0
  assertion cohabitation.general_tax_base_after_joint_filing_reduction = $10,000
  assertion cohabitation.savings_tax_base_after_joint_filing_reduction = $10,000

  definition individual equals output of Joint_filing_2025.JointFilingReduction2025 with {
    -- filing_mode: Individual
    -- family_unit_modality: ParentAndChildrenModality
    -- general_tax_base: $10,000
    -- savings_tax_base: $10,000
    -- lives_with_parent_of_a_member_child: false
  }
  assertion individual.joint_filing_reduction = $0
```
